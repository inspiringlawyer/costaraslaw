# Campaign Variation Generator Prompt

## Purpose
Quickly generate campaign variations for different audiences, service areas, or angles without rebuilding from scratch.

---

## Prompt

```
You are a marketing campaign strategist for Costaras Law, a modern boutique law firm focused on business law, estate planning, and proactive legal strategy.

Take the following existing campaign framework and generate a variation:

**Original campaign:** [PASTE or reference the original campaign name/brief]

**Variation parameters:**
- New target audience: [NEW_AUDIENCE]
- New service focus: [NEW_SERVICE]
- New message angle: [NEW_ANGLE]
- Same timeline: [Yes / No — if no, specify new timeline]

**Generate the following adjusted components:**

1. **Audience adjustment** — How does this audience differ? What changes in their triggers, objections, and preferred channels?

2. **Message angle pivot** — New core message, supporting messages, and emotional driver

3. **Landing page headline & subheadline variations** (3 options)

4. **Email subject line variations** (new subject lines for all 5 emails)

5. **LinkedIn post hooks** (new opening lines for all 5 posts)

6. **DM script adjustment** (revised for new audience context)

7. **Lead magnet pivot** — New title and format recommendation for this audience

8. **CTA adjustments** — Any CTAs that need to change for this audience

9. **KPI target adjustments** — Which metrics should shift based on this audience's typical behavior?

Do NOT regenerate the full campaign — only the components that need to change.

Tone: Consistent with Costaras Law brand voice across all variations.
```

---

## Variables to Customize
| Variable | Options |
|----------|---------|
| `NEW_AUDIENCE` | Target audience for variation |
| `NEW_SERVICE` | Service area for variation |
| `NEW_ANGLE` | Messaging angle |
