# Gemini Decision 2

**Model ID:** `gemini-decision-2` · **Notebook:** [6. Job match](../notebooks/6_decision_job_match.ipynb)

## In one line

Decision 2 **doesn't write text. It answers your questions with scores**, and your own code makes the final call.

## What makes it special

- **Scores, not essays.** Each answer is a number (for example 0 to 2) or a yes/no.
- **You set the questions and the scale.** You write what 0, 1 and 2 mean.
- **Your code decides.** Change what matters to you (weights) without calling the model again.
- **Different API call:** `client.decisions.create(...)` instead of `generate_content`. Needs `google-genai>=3.2`.
- **Access:** Vertex AI on Google Cloud, billed to your GCP project.

```mermaid
flowchart LR
    A[Input<br/>CV + job ad] --> B[Gemini Decision 2]
    Q[Your questions<br/>skills? experience?<br/>blocked?] --> B
    B --> S["Scores<br/>skills 2, exp 1, blocked 0"]
    S --> C[Your code<br/>weights + rules]
    C --> D{apply / maybe / skip}
```

## Use cases

| Use case | Example |
|---|---|
| Matching | Score job ads against a CV |
| Screening | Does this application meet the minimum rules? |
| Ranking | Rank support tickets by urgency |
| Quality checks | Score answers for accuracy and tone |
| Routing | Send each request to the right team |

## Example (from notebook 6)

For each job, Decision 2 answers 4 questions: **skills** (0–2), **experience** (0–2), **lifestyle fit** (0–2) and **blocked?** (yes/no). Then plain Python ranks them:

| Job | Decision |
|---|---|
| Marketing Executive | ✅ apply |
| Social Media Coordinator | ✅ apply |
| Head of Marketing | ❌ skip (far too little experience) |
| Marketing Data Analyst | ❌ skip (London office, 5 days a week) |
| Field Sales Rep | ❌ skip (needs a driving licence) |

```python
answers = client.decisions.create(model="gemini-decision-2", input=cv_and_job,
                                  questions=questions).answers
answers["skills"].score   # e.g. 1.8
answers["blocked"].noul   # 0 = no, 1 = yes
```

Want remote work to count 3 times as much? Call `rank(lifestyle=3)`. **No new model calls needed.**

## When to use it

- You want **consistent numbers** that code can use.
- You want to control the final rule yourself.
- You need to compare or rank many items fairly.

## When not to use it

- You need written text, summaries or code: use **[Helium](gemini-helium.md)** or **[Hydrogen](gemini-4-hydrogen.md)**.
- Open-ended reasoning that needs an explanation: use **[Neon](gemini-4-neon.md)**.
- Treat scores as a guide, not the truth. Read the details before a big decision.
