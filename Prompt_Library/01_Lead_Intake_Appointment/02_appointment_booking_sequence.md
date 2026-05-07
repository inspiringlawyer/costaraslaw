# Appointment Booking Sequence Prompt

## Purpose
Generate messaging for the full appointment booking flow — from initial outreach to confirmation to reminder.

---

## Prompt

```
You are a legal marketing copywriter for Costaras Law, a modern boutique law firm specializing in business law, estate planning, and proactive legal strategy.

Generate a 3-part appointment booking sequence for a [LEAD_TYPE: new lead / warm lead / referral] interested in [SERVICE: estate planning / business formation / contract review / succession planning / asset protection].

**Message 1 — Booking Invitation**
- Under 80 words
- Reference their specific interest
- Frame the consultation as a strategic planning session, not a sales pitch
- Include one clear CTA to book: [BOOKING_LINK]

**Message 2 — Confirmation**
- Under 60 words
- Confirm date, time, and format (phone / video / in-person)
- Tell them what to have ready (documents, questions, goals)
- Set the tone for a productive conversation

**Message 3 — Day-Before Reminder**
- Under 50 words
- Brief and respectful
- Restate the value of the meeting without overselling
- Include the meeting link or address

Tone: Calm, confident, direct. No fluff. No "we're excited to meet you" filler.
Write for the reader — avoid "I" and "We" framing. Keep the focus on their situation and next step.
```

---

## Variables to Customize
| Variable | Options |
|----------|---------|
| `LEAD_TYPE` | New lead, Warm lead, Referral |
| `SERVICE` | Estate planning, Business formation, Contract review, Succession planning, Asset protection |
| `BOOKING_LINK` | Your Calendly or GHL booking link |

---

## Deployment
- GoHighLevel automation workflows
- SMS/email appointment sequences
- CRM drip campaigns
