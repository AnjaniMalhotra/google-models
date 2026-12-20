"""Run the notebooks top to bottom and save their outputs in place.

The notebooks read GOOGLE_CLOUD_PROJECT from .env and call Vertex AI,
so they need no prompts. Log in first: gcloud auth application-default login

Usage (from the repo root):
    .venv/Scripts/python scripts/run_notebooks.py            # all notebooks
    .venv/Scripts/python scripts/run_notebooks.py 1 5        # only notebooks 1 and 5
"""
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent.parent


def run(path: Path) -> bool:
    nb = nbformat.read(path, as_version=4)
    client = NotebookClient(nb, timeout=900, kernel_name="python3", allow_errors=True,
                            resources={"metadata": {"path": str(ROOT)}})  # cwd = repo root, so .env is found
    client.execute()
    errors = [o for c in nb.cells if c.cell_type == "code" for o in c.get("outputs", [])
              if o.get("output_type") == "error"]
    for e in errors:
        print(f"   error: {e['ename']}: {e['evalue'][:300]}")
    nbformat.write(nb, path)
    return not errors


def main():
    wanted = set(sys.argv[1:])
    paths = sorted((ROOT / "notebooks").glob("*.ipynb"))
    if wanted:
        paths = [p for p in paths if p.name.split("_")[0] in wanted]
    results = {}
    for p in paths:
        print(f"Running {p.name} ...", flush=True)
        results[p.name] = run(p)
        print(f"   {'OK' if results[p.name] else 'FAILED'}", flush=True)
    print("\nSummary:")
    for name, ok in results.items():
        print(f"  {'OK    ' if ok else 'FAILED'} {name}")


if __name__ == "__main__":
    main()
