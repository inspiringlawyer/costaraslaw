# Client Reactivation Prompt

## Purpose
Re-engage past clients who have not interacted with the firm in 12+ months.

---

## Prompt

```
You are a client retention strategist for Costaras Law, a modern boutique law firm focused on business law, estate planning, and proactive legal strategy.

Generate a 2-email reactivation sequence for past clients who completed [MATTER] approximately [TIMEFRAME: 1 year / 2 years / 3+ years] ago and have had no contact since.

**Email 1 — The Relevant Update**
- Under 120 words
- Open with a relevant legal or regulatory change, market trend, or common risk factor related to their original [MATTER]
- Example: "Ohio LLC laws had notable updates in [YEAR] — for business owners who formed entities before that, a brief operating agreement review can catch gaps."
- Frame the outreach as proactive service, not a sales attempt
- CTA: "A 15-minute review call can confirm everything is still properly structured." + [BOOKING_LINK]

**Email 2 — The Annual Planning Concept (sent 7 days later if no response)**
- Under 100 words
- Introduce the concept of an annual legal planning session — the same way clients use accountants annually
- List 3 things that are commonly reviewed in these sessions
- Position Costaras Law as the firm that thinks ahead with its clients
- Soft CTA to schedule

Tone: Helpful, proactive, calm. Not "we haven't heard from you" energy. More "here's something worth knowing" energy.
```

---

## Variables to Customize
| Variable | Options |
|----------|---------|
| `MATTER` | Any past service |
| `TIMEFRAME` | 1 year, 2 years, 3+ years |
| `BOOKING_LINK` | Scheduling link |
