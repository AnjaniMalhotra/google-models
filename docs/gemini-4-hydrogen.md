# Gemini 4 Hydrogen

**Model ID:** `gemini-4-hydrogen` · **Notebook:** [2. Loan calculator](../notebooks/2_hydrogen_loan_calculator.ipynb)

## In one line

Hydrogen is a **fast model that is good at everyday coding**. Describe what you want in plain English and it writes the code.

## What makes it special

- **Strong at everyday code.** Small functions, scripts and edits.
- **Fast.** You get quick answers while you work.
- **Iterates well.** Ask for a change in one sentence and it updates the code.
- **Note:** for *new* projects Google now recommends **[Helium](gemini-helium.md)**. Hydrogen still works and is good to know.

```mermaid
flowchart LR
    A["Plain English request<br/>'Write a loan calculator'"] --> B[Gemini 4 Hydrogen]
    B --> C[Python code]
    C --> D{You read it}
    D -->|Looks right| E[Run and test]
    D -->|Change needed| F["One-line change<br/>'Add early repayments'"] --> B
```

## Use cases

| Use case | Example |
|---|---|
| Small tools | A loan, tip or budget calculator |
| Scripts | "Rename all photos in this folder by date" |
| Adding features | "Add an extra monthly payment option" |
| Explaining code | "What does this function do?" |
| Converting code | Turn a spreadsheet formula into Python |

## Example (from notebook 2)

You ask:

```text
Write a Python function loan_calculator(amount, yearly_rate, years).
Return monthly_payment, total_interest and months.
```

Hydrogen writes the function. You run it and check it:

| Loan | Rate | Years | Monthly payment |
|---|---|---|---|
| 20,000 | 6% | 5 | **386.66** |
| 20,000 | 9% | 5 | **415.17** |
| 12,000 | 0% | 2 | **500.00** |

Then one sentence, *"Add extra_per_month to pay the loan off early"*, and paying 100 more a month cuts the loan from **60 months to 47**.

## When to use it

- Quick coding help on everyday tasks.
- You want to turn an idea into working code fast.
- Existing projects already built on Hydrogen.

## When not to use it

- Starting something new: use **[Helium](gemini-helium.md)** (Google's current recommendation).
- Checking code for security holes: use **[Carbon](gemini-4-carbon.md)**.
- Never run AI-written code you have not read, especially code that touches money, files or passwords.
