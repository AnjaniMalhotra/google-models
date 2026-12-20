"""Check which notebook models this project can reach on Vertex AI.

Uses gcloud Application Default Credentials and GOOGLE_CLOUD_PROJECT from .env.
Usage: .venv/Scripts/python scripts/check_models.py
"""
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

TEXT_MODELS = ["gemini-helium", "gemini-4-hydrogen", "gemini-4-neon", "gemini-4-carbon", "gemini-4-argon"]
DECISION_MODEL = "gemini-decision-2"
QUESTION = {"ok": {"type": "noul", "instructions": "Is the sky blue on a clear day?"}}


def short(e):
    return f"{type(e).__name__}: {str(e).splitlines()[0][:150]}"


client = genai.Client(enterprise=True, project=os.environ["GOOGLE_CLOUD_PROJECT"],
                      location=os.environ.get("GOOGLE_CLOUD_LOCATION", "global"))

print(f"Vertex AI, project {os.environ['GOOGLE_CLOUD_PROJECT']}")
for m in TEXT_MODELS:
    try:
        r = client.models.generate_content(model=m, contents="Reply with the word OK.")
        print(f"  {m:20} OK   {(r.text or '').strip()[:20]}")
    except Exception as e:
        print(f"  {m:20} NO   {short(e)}")
try:
    client.decisions.create(model=DECISION_MODEL, input="Sky check.", questions=QUESTION)
    print(f"  {DECISION_MODEL:20} OK")
except Exception as e:
    print(f"  {DECISION_MODEL:20} NO   {short(e)}")
