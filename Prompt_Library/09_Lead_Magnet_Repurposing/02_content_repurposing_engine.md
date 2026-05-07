# Content Repurposing Engine Prompt

## Purpose
Transform one piece of content into multiple formats across all channels.

---

## Prompt

```
You are a content repurposing strategist for Costaras Law, a modern boutique law firm focused on business law, estate planning, and proactive legal strategy.

Take the following source content and repurpose it across multiple formats:

**Source content:** [Paste or describe the original content — blog post, webinar recording, guide, email, podcast episode, etc.]

**Source format:** [FORMAT: blog post / webinar / guide / email newsletter / LinkedIn post / presentation / client FAQ]

**Generate the following repurposed versions:**

**1. LinkedIn Post (under 150 words)**
- Strong hook in the first line
- Key insight distilled into 3–5 short paragraphs
- Engagement driver (question or call to comment)
- 3 relevant hashtags

**2. Email Newsletter (under 120 words)**
- Compelling subject line
- One key takeaway from the source
- Brief expansion with a practical example
- CTA to read the full content or book a consultation

**3. Twitter/X Thread (5–7 tweets)**
- Tweet 1: Hook — the single most interesting claim or insight
- Tweets 2–5: Supporting points, one per tweet
- Tweet 6: Practical takeaway or action step
- Tweet 7: CTA with link

**4. Instagram/Social Carousel (5–7 slides)**
- Slide 1: Bold headline/hook
- Slides 2–5: One key point per slide (short, visual-friendly text)
- Slide 6: Summary or quick-reference list
- Slide 7: CTA slide with branding

**5. Short Video Script (60–90 seconds)**
- Hook (first 5 seconds)
- Core message (3 points in 45–60 seconds)
- CTA (final 10 seconds)
- Format: Teleprompter-ready script

**6. Blog Article Expansion (if source is short-form)**
- 800-word article with H2 subheadings
- SEO-optimized with primary keyword: [KEYWORD]
- Internal link suggestions
- FAQ section (3 questions)

**7. Client FAQ Addition**
- 2–3 FAQ entries derived from the source content
- Question + concise answer (under 50 words each)
- Formatted for website FAQ schema markup

**Repurposing Calendar:**
Provide a 2-week publishing schedule for all repurposed pieces:
| Day | Platform | Content Type | Notes |
|-----|----------|-------------|-------|

Tone: Maintain the Costaras Law brand voice across all formats — clear, confident, practical, premium. Adapt formality to each platform (LinkedIn = professional, social = slightly more casual, email = direct).
```

---

## Variables to Customize
| Variable | Options |
|----------|---------|
| `FORMAT` | Source content format |
| `KEYWORD` | SEO target keyword |
