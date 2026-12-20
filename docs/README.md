# Gemini models in simple words

One page per model covered in the notebooks.

| Model | Think of it as | Page |
|---|---|---|
| Gemini Helium | Fast, cheap workhorse | [gemini-helium.md](gemini-helium.md) |
| Gemini 4 Hydrogen | Quick everyday coder | [gemini-4-hydrogen.md](gemini-4-hydrogen.md) |
| Gemini 4 Neon | Careful fact-checker | [gemini-4-neon.md](gemini-4-neon.md) |
| Gemini 4 Carbon | Expert for the hardest problems | [gemini-4-carbon.md](gemini-4-carbon.md) |
| Gemini 4 Argon | Real-world business and finance analyst | [gemini-4-argon.md](gemini-4-argon.md) |
| Gemini Decision 2 | Scorer that feeds your code | [gemini-decision-2.md](gemini-decision-2.md) |

## Which one should I pick?

```mermaid
flowchart TD
    S[What do you need?] --> A{A score or yes/no<br/>for your code?}
    A -->|Yes| D2[Decision 2]
    A -->|No, text or code| B{How hard is it?}
    B -->|Simple, lots of it| H[Helium]
    B -->|Everyday coding| HY[Hydrogen<br/>or Helium for new work]
    B -->|Check many facts| N[Neon]
    B -->|Business / finance<br/>on Google Cloud| AR[Argon]
    B -->|Hardest, high stakes| C[Carbon]
```

**Rule of thumb:** start with Helium. Move up to a bigger model only when the answer isn't good enough.
