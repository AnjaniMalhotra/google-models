# Gemini 4 Neon

**Model ID:** `gemini-4-neon` · **Notebook:** [3. Murder mystery](../notebooks/3_neon_murder_mystery.ipynb)

## In one line

Neon is the **careful analyst**. It checks many facts against each other to find what doesn't add up.

## What makes it special

- **Deeper analysis.** Made for checking many facts against each other.
- **Good at contradictions.** It spots when two statements can't both be true.
- **Shows its reasoning.** You can ask it to check each item step by step.
- **Access:** Vertex AI on Google Cloud, billed to your GCP project. Needs a **full paid billing account**: a free-trial account gets `403 PERMISSION_DENIED`.

```mermaid
flowchart TD
    F[Facts you know are true] --> N[Gemini 4 Neon<br/>HIGH thinking]
    S1[Statement 1] --> N
    S2[Statement 2] --> N
    S3[Statement 3] --> N
    N --> C1[Check each one<br/>against the facts]
    C1 --> R[The one that<br/>does not fit]
```

## Use cases

| Use case | Example |
|---|---|
| Tax and legal checks | Does this claim break any of these rules? |
| Contract review | Do clause 4 and clause 9 contradict each other? |
| Investigations | Which witness statement doesn't match the timeline? |
| Policy checks | Does this expense claim follow company policy? |
| Logic puzzles | Who is lying? |

## Example (from notebook 3)

The facts: *the power was off from 9:00 to 9:20 pm*, and *the only TV needs mains power*.

Four suspects give alibis. Victor says: *"I was in the study from 8:50 to 9:20, **watching television** the whole time."*

```text
Neon: Clara  - backed up by Edith and Tom. True.
      Edith  - matches Clara. True.
      Tom    - muddy boots fit the garden. True.
      Victor - the TV could not work with no power. LIE.
Killer: Victor.
```

## When to use it

- The answer depends on **checking many details together**.
- One small fact changes everything (dates, numbers, rules).
- You need the model to explain *why*, not just *what*.

## When not to use it

- Simple, high-volume labelling: **[Helium](gemini-helium.md)** is faster and cheaper.
- The very hardest problems, such as security audits: try **[Carbon](gemini-4-carbon.md)**.
- Final legal or tax decisions: always have a qualified person check the result.
