# Gemini 4 Carbon

**Model ID:** `gemini-4-carbon` · **Notebook:** [4. Security audit](../notebooks/4_carbon_security_audit.ipynb)

## In one line

Carbon is the **expert for the hardest problems**, like research and security audits.

## What makes it special

- **Top-level reasoning.** Built for the hardest work in the family.
- **Finds hidden problems.** It's good at bugs that look fine at first glance.
- **Explains in plain English.** It says what the risk is and how to fix it.
- **Access:** Vertex AI on Google Cloud, billed to your GCP project. Needs a **full paid billing account**: a free-trial account gets `403 PERMISSION_DENIED`.
- **Slower and costlier** than Helium, so save it for work that is worth it.

```mermaid
flowchart LR
    A[Code / research paper /<br/>complex system] --> B[Gemini 4 Carbon<br/>HIGH thinking]
    B --> C[Problem 1 + fix]
    B --> D[Problem 2 + fix]
    B --> E[Problem 3 + fix]
    C & D & E --> H[A person reviews<br/>before acting]
```

## Use cases

| Use case | Example |
|---|---|
| Security audits | Find holes in payment or login code before launch |
| Research | Compare studies and find weak points in an argument |
| Hard debugging | Why does this bug only happen sometimes? |
| System design review | Where will this design break at scale? |
| Expert second opinion | Review a plan written by a specialist |

## Example (from notebook 4)

A small shop's payment code has **3 hidden bugs**. Carbon is asked to find them:

| Function | Bug in plain English | Fix |
|---|---|---|
| `find_order` | User text goes straight into the database query (SQL injection) | Use `?` placeholders |
| `pay` | The **buyer** chooses how much to pay | Charge `order["total"]` |
| `refund` | Anyone can refund **anyone's** order | Check the order belongs to this user |

## When to use it

- Mistakes are **expensive** (money, security, safety).
- Other models gave a shallow or wrong answer.
- You need an expert-level review or research help.

## When not to use it

- Simple or high-volume tasks: **[Helium](gemini-helium.md)** costs far less.
- You need a quick answer: Carbon takes longer to think.
- As your *only* check. An AI audit helps, but a person should always review it.
