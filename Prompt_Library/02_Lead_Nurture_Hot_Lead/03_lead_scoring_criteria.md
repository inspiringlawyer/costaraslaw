# Lead Scoring Criteria Prompt

## Purpose
Generate a lead scoring framework to prioritize follow-up based on engagement signals.

---

## Prompt

```
You are a CRM and marketing automation strategist for Costaras Law, a boutique law firm specializing in business law, estate planning, and proactive legal strategy.

Design a lead scoring model to be implemented in GoHighLevel (or similar CRM). The model should assign point values to engagement actions and demographic attributes.

**Engagement Actions (assign points 1–20 per action):**
- Downloaded a lead magnet (guide, checklist)
- Attended a webinar
- Opened an email
- Clicked an email link
- Visited the booking page
- Visited a service page (estate planning, business formation, etc.)
- Replied to an email or SMS
- Booked a consultation
- Referred another contact
- Engaged with a LinkedIn post or DM

**Demographic/Firmographic Attributes (assign multipliers):**
- Business owner vs. individual
- Revenue tier or net worth bracket (if known)
- Industry (real estate investor, professional services, family business)
- Location (Northern Ohio = priority)
- Existing legal structure in place (LLC, trust, will)

**Output Format:**
1. A scoring table with action/attribute, point value, and rationale
2. Threshold definitions:
   - Cold (0–X points)
   - Warm (X–Y points)
   - Hot (Y+ points)
3. Recommended automation triggers for each threshold:
   - Cold → enters nurture sequence
   - Warm → receives hot lead follow-up
   - Hot → immediate personal outreach + priority booking
4. Re-engagement rules: what happens when a lead goes dormant for 30/60/90 days

Make this actionable for a small firm with one marketing person. Keep it simple enough to implement but sophisticated enough to prioritize effectively.
```

---

## Deployment
- GoHighLevel pipeline/workflow automation
- CRM scoring fields
- Internal lead prioritization dashboard
