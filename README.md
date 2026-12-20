# Meet the New Google Models: Hands-On Notebooks

Six short notebooks for people who have never called these models before. Each one has 5 or 6 cells and solves one small problem.

**Slides:** https://google-model-garden.vercel.app

| Notebook | Model | What it does | Access |
|---|---|---|---|
| [1. Hotel reviews](notebooks/1_helium_hotel_reviews.ipynb) | Gemini Helium | Turns guest reviews into a list of what to fix first | Vertex AI |
| [2. Loan calculator](notebooks/2_hydrogen_loan_calculator.ipynb) | Gemini 4 Hydrogen | Writes a working loan calculator from a plain English request | Vertex AI |
| [3. Murder mystery](notebooks/3_neon_murder_mystery.ipynb) | Gemini 4 Neon | Checks four alibis and finds the liar | Vertex AI |
| [4. Security audit](notebooks/4_carbon_security_audit.ipynb) | Gemini 4 Carbon | Finds 3 hidden bugs in a shop's payment code | Vertex AI |
| [5. Finance check](notebooks/5_argon_finance_check.ipynb) | Gemini 4 Argon | Checks a CEO's claims against the company's numbers | Vertex AI |
| [6. Job match](notebooks/6_decision_job_match.ipynb) | Gemini Decision 2 | Scores job ads against a CV: apply, maybe or skip | Vertex AI |

**Docs:** plain-English guides to each model are in [docs/](docs/README.md). **Commands:** every gcloud/uv command is in [commands.md](commands.md).

## How to run

All notebooks use **Vertex AI** on a Google Cloud project with billing turned on. No API key needed.

1. Set up once (details in [commands.md](commands.md)):
   ```bash
   gcloud auth application-default login
   gcloud services enable aiplatform.googleapis.com
   uv venv .venv && uv pip install --python .venv -r requirements.txt
   cp .env.example .env   # then set GOOGLE_CLOUD_PROJECT
   ```
2. Open a notebook in Jupyter or VS Code, pick the `.venv` kernel, and run the cells from top to bottom.
3. Or run them all and save the outputs: `.venv/Scripts/python scripts/run_notebooks.py`

## Good to know

- Start with notebook 1. It is the easiest and the cheapest model.
- All the sample data is made up, so you can swap in your own. Leave out personal details.
- AI answers can be wrong and can change between runs. Compare them with the expected answers in the code comments.
- Model access was checked on 19 December 2026 and may change.
