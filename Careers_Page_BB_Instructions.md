# Costaras Law — Careers / Open Positions Page
## Beaver Builder Implementation Guide

---

## Overview

This guide walks you through building the new Careers page in **Beaver Builder** using two files:

| File | Purpose |
|---|---|
| `careers_page_css.css` | Append to WordPress Customizer — careers-specific styling |
| `careers_page.html` | Copy section HTML into BB HTML modules |

The page has **5 sections** (no header/footer — your theme handles those):

1. Hero ("Now Hiring" banner with pills)
2. Why Work Here (perks grid)
3. Open Positions (2 job cards with expandable details)
4. Application CTA (email + process steps)
5. Scroll Animation Script

---

## SEO Settings (Yoast / RankMath)

Before building the page, configure these SEO settings:

| Setting | Value |
|---|---|
| **Page Title** | Careers |
| **Slug** | `careers` |
| **Focus Keyword** | `legal careers Ohio` |
| **SEO Title** | `Careers — Open Positions at Costaras Law | Independence, OH` |
| **Meta Description** | `Join Costaras Law — a modern boutique law firm in Independence, Ohio. Now hiring an Associate Attorney and Senior Paralegal. Competitive pay, profit sharing, and flexible schedule.` |

---

## Step 1: Add the CSS

> Append this below your existing homepage + services CSS — do NOT replace it.

1. Go to **WordPress Admin → Appearance → Customize**
2. Click **Additional CSS** (bottom of the left sidebar)
3. Scroll to the **bottom** of the existing CSS
4. Add a blank line, then **paste** the entire contents of `careers_page_css.css`
5. Click **Publish** (top right)

✅ Done — the careers page styles are now active alongside your other page styles.

---

## Step 2: Create the Page in Beaver Builder

1. Go to **Pages → Add New**
2. Set the **Page Title** to `Careers`
3. Set the **Slug** to `careers`
4. Click **Launch Beaver Builder**
5. You should have a blank canvas

---

## Step 3: Build Each Section

For **each section below**, follow this process:

1. Click the **+ (Add Content)** button in the top left
2. Go to **Modules → HTML** (under "Basic Modules")
3. Drag the **HTML module** onto the page
4. In the HTML editor, **paste the code** for that section
5. Click **Save**
6. Repeat for the next section

---

### Section 1 — Hero

Copy everything between the `SECTION 1` comments from `careers_page.html`.

This includes:
- Google Fonts import links (required for icons and typography)
- "Now Hiring" label
- Hero headline: "Build Your Career at Costaras Law"
- Subtitle
- Three info pills (Location, Full-Time, Growth-Stage)

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides
- Row → Background: **None**

---

### Section 2 — Why Work Here

Copy everything between the `SECTION 2` comments from `careers_page.html`.

This section contains:
- Left side: headline + firm description
- Right side: 4 perks with icons (Pay, Schedule, Development, Tech)

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 3 — Open Positions

Copy everything between the `SECTION 3` comments from `careers_page.html`.

This section contains:
- Section header with eyebrow label
- 2 job listing cards side by side:
  - **Associate Attorney** — Business Law & Estate Planning ($80K–$110K)
  - **Senior Estate & Business Paralegal Assistant** ($55K–$70K)
- Each card has: type badge, title, meta (location/pay/type), summary, highlights, expandable full description, and "Apply on Indeed" button

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 4 — Application CTA

Copy everything between the `SECTION 4` comments from `careers_page.html`.

This section contains:
- Headline: "Ready to Make a Real Impact?"
- Direct email contact (nicholas@costaraslaw.com)
- 3-step application process
- Equal opportunity employer statement

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 5 — Scroll Animation Script

Copy the `SECTION 5` script from `careers_page.html`. Add this as the **last** HTML module on the page.

This adds:
- The expandable/collapsible job description accordion
- Subtle fade-up scroll animation on cards and sections

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

## Step 4: Add to Navigation

After publishing the page, add it to the site navigation:

1. Go to **Appearance → Menus**
2. Find the menu for your primary navigation
3. Under **Pages**, check **Careers** and click **Add to Menu**
4. Drag it to the desired position (suggested: in the footer navigation, or under an "About" dropdown)
5. Click **Save Menu**

---

## Step 5: Publish & Test

1. Click **Done → Publish** in the top right of Beaver Builder
2. Test on desktop — verify all 5 sections render correctly:
   - Hero with navy background and gold accents
   - Perks grid with icons
   - Both job cards with expandable descriptions
   - Application CTA with email link
3. Test on mobile — confirm:
   - Hero text and pills stack vertically
   - Perks stack to single column
   - Job cards stack to single column
   - CTA section is centered
4. Test the expandable descriptions — click "View Full Description" on both cards
5. Verify "Apply on Indeed" buttons link to the correct Indeed listings

---

## Quick Reference — BB Row Settings

Every row should use these settings:

| Setting | Value |
|---|---|
| Content Width | Full Width |
| Top/Bottom Padding | 0 |
| Left/Right Padding | 0 |
| Row Background | None |

The CSS handles all spacing, colors, and responsive behavior — don't add background colors or padding in BB or it will conflict.

---

## Troubleshooting

| Issue | Fix |
|---|---|
| Icons show as text (e.g., "location_on") | Confirm the Google Material Symbols font link is in Section 1 HTML. Clear any cache plugin. |
| Job cards not side-by-side | Confirm `careers_page_css.css` is appended in Additional CSS. |
| Accordion not expanding | Ensure Section 5 (the script) is the last HTML module on the page. |
| Styles conflict with other pages | Careers CSS uses `.cl-careers-` prefix — should not conflict. |
| Mobile layout not stacking | Confirm the `@media (max-width: 960px)` and `@media (max-width: 600px)` blocks from the CSS are included. |
| Indeed links broken | Check that the full Indeed URLs in the `href` attributes are correct and the listings are still active. |

---

## Future Updates

When positions are filled or new ones added:

- **To remove a position**: Delete the entire `<div class="cl-careers-card">...</div>` block for that job
- **To add a position**: Duplicate an existing card block and update the title, meta, description, highlights, and Indeed link
- **To change from 2-column to 1-column**: In the CSS, change `.cl-careers-listing-grid { grid-template-columns: 1fr 1fr; }` to `grid-template-columns: 1fr;`

---

## Files Included

| File | Location |
|---|---|
| `careers_page_css.css` | Append to WordPress Customizer → Additional CSS |
| `careers_page.html` | Full HTML reference (all sections combined) |
| `careers_preview.html` | Local preview file (open in browser to see design) |
| `Careers_Page_BB_Instructions.md` | This file — your build guide |
