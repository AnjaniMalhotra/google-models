# Meet the New Google Models: Hands-On Notebooks

Six short notebooks for people who have never called these models before. Each one has 5 or 6 cells and solves one small problem.

**Slides:** https://google-model-garden.vercel.app

| Notebook | Model | What it does | Access |
|---|---|---|---|
| [1. Hotel reviews](notebooks/1_helium_hotel_reviews.ipynb) | Gemini Helium | Turns guest reviews into a list of what to fix first | Gemini API, free tier available |
| [2. Loan calculator](notebooks/2_hydrogen_loan_calculator.ipynb) | Gemini 4 Hydrogen | Writes a working loan calculator from a plain English request | Gemini API |
| [3. Murder mystery](notebooks/3_neon_murder_mystery.ipynb) | Gemini 4 Neon | Checks four alibis and finds the liar | Gemini API, paid tier |
| [4. Security audit](notebooks/4_carbon_security_audit.ipynb) | Gemini 4 Carbon | Finds 3 hidden bugs in a shop's payment code | Gemini API, paid tier |
| [5. Finance check](notebooks/5_argon_finance_check.ipynb) | Gemini 4 Argon | Checks a CEO's claims against the company's numbers | Vertex AI only for new users |
| [6. Job match](notebooks/6_decision_job_match.ipynb) | Gemini Decision 2 | Scores job ads against a CV: apply, maybe or skip | Gemini API, free tier available |

## How to run

1. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).
2. Open a notebook in Jupyter, VS Code or Google Colab.
3. Run the cells from top to bottom and paste in your key when asked.

**Notebook 5 is different.** It needs a Google Cloud project with billing turned on. Run `gcloud auth application-default login` in a terminal first, then enter your project ID when asked.

## Good to know

- Start with notebook 1. It is the easiest, and you can try it on the free tier.
- All the sample data is made up, so you can swap in your own. Leave out personal details.
- AI answers can be wrong and can change between runs. Compare them with the expected answers in the code comments.
- Model access was checked on 19 December 2026 and may change.
