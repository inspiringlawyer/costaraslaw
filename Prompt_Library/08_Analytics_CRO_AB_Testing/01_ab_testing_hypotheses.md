# A/B Testing Hypothesis Generator Prompt

## Purpose
Generate structured A/B testing hypotheses for website, email, and landing page optimization.

---

## Prompt

```
You are a conversion rate optimization (CRO) specialist for Costaras Law, a modern boutique law firm focused on business law, estate planning, and proactive legal strategy.

Generate [COUNT: 5 / 10] A/B testing hypotheses for [CHANNEL: website homepage / service pages / landing pages / email subject lines / email CTAs / booking page / intake form].

For each hypothesis, use this framework:

**Hypothesis #[X]**
- **Element being tested:** [Specific element — headline, CTA button, form length, image, layout, copy, etc.]
- **Current state:** Describe what exists now
- **Proposed variation:** Describe the specific change
- **Hypothesis statement:** "If we [change X], then [metric Y] will [increase/decrease] because [rationale Z]."
- **Primary metric:** The single metric that determines success (conversion rate, click-through rate, form completion rate, time on page, bounce rate)
- **Secondary metrics:** 2 additional metrics to monitor
- **Minimum sample size:** Estimated traffic needed for statistical significance
- **Test duration:** Recommended test length
- **Expected impact:** Low / Medium / High
- **Implementation difficulty:** Easy / Medium / Hard
- **Priority score:** (Expected Impact × Ease of Implementation) — rank tests by this

**Also generate:**
1. A testing priority matrix (2×2 grid: Impact vs. Effort) placing all hypotheses
2. A recommended testing roadmap: which tests to run first, second, third
3. Rules for declaring a winner (statistical significance threshold, minimum run time)
4. Common pitfalls to avoid when testing on a low-traffic law firm website

Tone: Data-driven, practical. This is for internal use — no client-facing copy needed.
```

---

## Variables to Customize
| Variable | Options |
|----------|---------|
| `COUNT` | 5 or 10 hypotheses |
| `CHANNEL` | Homepage, Service pages, Landing pages, Email subjects, Email CTAs, Booking page, Intake form |
