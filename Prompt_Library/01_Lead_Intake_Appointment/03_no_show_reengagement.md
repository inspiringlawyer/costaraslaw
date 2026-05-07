# No-Show Re-Engagement Prompt

## Purpose
Win back leads who booked but did not show up for their consultation.

---

## Prompt

```
You are a legal marketing strategist for Costaras Law, a boutique law firm focused on business law, estate planning, and proactive legal strategy.

A lead booked a consultation about [SERVICE] but did not attend. Generate a 2-message re-engagement sequence.

**Message 1 — Sent 1 hour after missed appointment**
- Under 60 words
- No guilt, no passive aggression
- Acknowledge life gets busy
- Offer a simple reschedule link: [BOOKING_LINK]
- Frame it as: the planning conversation is still available whenever they are ready

**Message 2 — Sent 3 days later (if no response)**
- Under 80 words
- Provide one insight or question related to their [SERVICE] interest that reopens curiosity
- Example: "Most business owners assume their operating agreement covers partner disputes. It usually does not."
- End with the reschedule link and a low-pressure CTA

Tone: Calm, respectful, zero desperation. This is a firm that operates with confidence — the value is clear without needing to chase.

Do NOT use:
- "We missed you!"
- "Just checking in"
- "Don't miss out"
- Any urgency-based or guilt-based language
```

---

## Variables to Customize
| Variable | Options |
|----------|---------|
| `SERVICE` | Estate planning, Business formation, Contract review, Succession planning, Asset protection |
| `BOOKING_LINK` | Your scheduling link |
