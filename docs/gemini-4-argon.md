# Gemini 4 Argon

**Model ID:** `gemini-4-argon` · **Notebook:** [5. Finance check](../notebooks/5_argon_finance_check.ipynb)

## In one line

Argon is the **real-world business analyst**. It handles complex work like finance and checks claims against the numbers.

## What makes it special

- **Built for complex, real-world work**, such as finance.
- **Works with numbers and words together.** It reads a table and a letter and compares them.
- **Shows the figures.** It gives the evidence for each answer, not just true or false.
- **Access:** Vertex AI on Google Cloud, billed to your GCP project (your GCP credits apply).

```mermaid
flowchart LR
    A[Company accounts<br/>table of numbers] --> C[Gemini 4 Argon<br/>on Vertex AI]
    B[CEO's claims<br/>in words] --> C
    C --> D["Claim 1: TRUE<br/>40.0 to 46.0 = +15%"]
    C --> E["Claim 2: FALSE<br/>margin fell 60% to 56%"]
```

## Use cases

| Use case | Example |
|---|---|
| Fact-checking reports | Do the CEO's claims match the accounts? |
| Financial analysis | Compare this year with last year and explain the changes |
| Due diligence | Check a company's pitch deck against its filings |
| Business reporting | Turn a spreadsheet into a short, accurate summary |
| Audit support | Flag numbers that don't add up |

## Example (from notebook 5)

| Measure | 2025 | 2026 |
|---|---|---|
| Revenue ($m) | 40.0 | 46.0 |
| Gross margin (%) | 60 | 56 |
| Operating profit ($m) | 6.0 | 4.6 |
| Debt ($m) | 5.0 | 9.0 |
| Customers | 1000 | 1040 |

| CEO claim | Argon's verdict |
|---|---|
| Revenue grew 15% | ✅ True (40 → 46) |
| Gross margin improved | ❌ False (60% → 56%) |
| Cost control lifted operating profit | ❌ False (6.0 → 4.6) |
| 40 more customers | ✅ True (1000 → 1040) |
| We reduced our debt | ❌ False (5 → 9) |

```python
client = genai.Client(enterprise=True, project="tactile-ripsaw-518020-c6", location="global")
client.models.generate_content(model="gemini-4-argon", contents=prompt)
```

## When to use it

- Business or finance work where numbers and text must agree.
- You are already on Google Cloud / Vertex AI.
- You need the evidence behind every answer.

## When not to use it

- Pure research or code audits with no business numbers: **[Carbon](gemini-4-carbon.md)** is the better fit.
- Simple data extraction: **[Helium](gemini-helium.md)** is cheaper.
- Final investment or accounting decisions: a qualified person must sign off.
