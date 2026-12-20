# Gemini Helium

**Model ID:** `gemini-helium` · **Notebook:** [1. Hotel reviews](../notebooks/1_helium_hotel_reviews.ipynb)

## In one line

Helium is the **fast, low-cost workhorse**. It handles lots of simple jobs quickly and cheaply.

## What makes it special

- **Fast and cheap.** Built for simple work at high volume.
- **Google's pick for new projects.** Google now recommends Helium over the older Hydrogen.
- **Access:** Vertex AI on Google Cloud, billed to your GCP project. Needs a **full paid billing account**: a free-trial account gets `403 PERMISSION_DENIED`.
- **Adjustable thinking.** Set `thinking_level` to `LOW` for speed or `HIGH` when the task needs more care.
- **Structured output.** It can return clean data (JSON or a Python class) instead of free text.

```mermaid
flowchart LR
    A[Lots of small inputs<br/>reviews, emails, tickets] --> B[Gemini Helium<br/>LOW thinking]
    B --> C[Clean labels / JSON]
    C --> D[Your code counts,<br/>sorts, charts]
```

## Use cases

| Use case | Example |
|---|---|
| Sorting feedback | Tag 10,000 hotel reviews as wifi, noise, breakfast and so on |
| Pulling out data | Read invoices and return the date, total and supplier |
| Quick summaries | Summarise each support ticket in one line |
| Simple classification | Spam or not spam, urgent or not urgent |
| Chatbots for simple FAQs | Answer "What time is check-out?" |

## Example (from notebook 1)

A hotel has more reviews than anyone can read. Helium labels each one:

```text
Review: "Wifi dropped every ten minutes. I missed a work call."
Helium: topic = wifi, is_complaint = true, suggested_fix = "Upgrade the router"
```

Then plain Python counts the complaints: **wifi 3, noise 2, breakfast 1, cleanliness 1**. Fix wifi first.

```python
reply = client.models.generate_content(
    model="gemini-helium",
    contents="Label each review ...",
    config={"thinking_config": {"thinking_level": "LOW"},
            "response_mime_type": "application/json",
            "response_schema": list[Review]},
)
```

## When to use it

- You have **many** small, similar tasks.
- Speed and cost matter more than deep reasoning.
- You want a safe default to start any new project.

## When not to use it

- The problem needs careful step-by-step logic (a puzzle, a legal or tax check). Use **[Neon](gemini-4-neon.md)**.
- The work is high-stakes and very hard (security audits, research). Use **[Carbon](gemini-4-carbon.md)**.
- You only need a score or yes/no to feed your code. Use **[Decision 2](gemini-decision-2.md)**.
