# Conversion Rate Optimization Audit Prompt

## Purpose
Generate a CRO audit framework for evaluating and improving conversion performance across all digital touchpoints.

---

## Prompt

```
You are a conversion rate optimization auditor for Costaras Law, a modern boutique law firm focused on business law, estate planning, and proactive legal strategy.

Conduct a CRO audit of [PAGE_TYPE: homepage / service page / landing page / booking page / intake form / email campaign].

**Audit Structure:**

**1. First Impression Audit (Above the Fold)**
Evaluate and recommend improvements for:
- Headline clarity and relevance (does it match visitor intent?)
- Value proposition visibility (can a visitor understand what this firm does in 5 seconds?)
- CTA prominence and clarity
- Visual hierarchy and design balance
- Trust signals (reviews, credentials, endorsements)
- Page load speed considerations

**2. Message-to-Market Match**
- Does the page speak directly to the target audience's primary concern?
- Is the language outcome-focused (what the client gains) or process-focused (what the firm does)?
- Are there any jargon or clarity issues?
- Does the copy pass the "So what?" test? (Every claim should answer: why does this matter to the reader?)

**3. Friction Analysis**
Identify points of friction in the conversion path:
- Form length and complexity
- Number of clicks to convert
- Unclear next steps
- Missing information (pricing context, process clarity, timeline)
- Cognitive load (too many options, too much text)

**4. Trust & Credibility**
- Social proof placement and quality
- Professional credentials display
- Case results or outcomes (if applicable)
- Privacy and data security signals
- Professional design quality

**5. Mobile Experience**
- CTA visibility on mobile
- Tap target sizes
- Form usability on small screens
- Content hierarchy on mobile
- Load speed on mobile connections

**6. Recommendations Matrix**
Output a prioritized recommendations table:
| Recommendation | Impact | Effort | Priority | Notes |
|---------------|--------|--------|----------|-------|
| [specific change] | High/Med/Low | High/Med/Low | 1–10 | [context] |

**7. Quick Wins (implement immediately)**
- List 3–5 changes that can be made today with immediate impact
- Be specific: exact copy changes, button colors, layout shifts, etc.

Tone: Analytical, diagnostic. Frame recommendations as opportunities, not criticisms.
```

---

## Variables to Customize
| Variable | Options |
|----------|---------|
| `PAGE_TYPE` | Homepage, Service page, Landing page, Booking page, Intake form, Email campaign |
