# Costaras Law — Services Page Redesign
## Beaver Builder Implementation Guide

---

## Overview

This guide walks you through building the redesigned Legal Services page in **Beaver Builder** using two files:

| File | Purpose |
|---|---|
| `services_page_css.css` | Append to WordPress Customizer — services-specific styling |
| `services_page.html` | Copy section HTML into BB HTML modules |

The page has **6 sections** (no header/footer — your theme handles those):

1. Hero (with background image overlay)
2. Service Pillars (4 cards in 2×2 grid)
3. How It Works (3-step process)
4. CTA — Schedule Free Intro Call
5. Locations
6. Scroll Animation Script

---

## SEO Settings (Yoast / RankMath)

Before building the page, configure these SEO settings:

| Setting | Value |
|---|---|
| **Page Title** | Legal Services |
| **Slug** | `legal-services` |
| **Focus Keyword** | `Ohio legal services` |
| **SEO Title** | `Ohio Legal Services – Estate Planning & Business Law` |
| **Meta Description** | `Estate planning, business formation, contract review, and M&A counsel for Ohio business owners and families. Flat-fee pricing. Free consultation.` |

---

## Step 1: Add the CSS

> Append this below your existing homepage CSS — do NOT replace it.

1. Go to **WordPress Admin → Appearance → Customize**
2. Click **Additional CSS** (bottom of the left sidebar)
3. Scroll to the **bottom** of the existing CSS
4. Add a blank line, then **paste** the entire contents of `services_page_css.css`
5. Click **Publish** (top right)

✅ Done — the services page styles are now active alongside the homepage styles.

---

## Step 2: Upload the Hero Image

1. Generate or source the hero background image using one of the prompts below
2. Go to **WordPress Admin → Media → Add New**
3. Upload the image (ideally as `services_hero.webp`)
4. After upload, click on the image and **copy the File URL**
5. Save this URL — you'll need it in Step 4

### Hero Image Generation Prompts

Use any AI image generator (Midjourney, DALL-E, Ideogram, etc.) with one of these prompts:

**Option A (Recommended):**
> A professional close-up photograph of a dark mahogany desk with legal documents, a gold fountain pen, and a leather-bound portfolio, shot with extremely shallow depth of field creating a smooth bokeh background, warm golden side lighting, dark navy and gold color tones, corporate luxury law firm aesthetic, 16:9 aspect ratio, photorealistic

**Option B:**
> An abstract top-down photograph of a modern office desk with a legal contract, brass scales of justice in soft focus, and a coffee cup, dark moody lighting with gold accents, film grain, editorial style, navy and warm gold palette, 16:9 aspect ratio, photorealistic

**Option C:**
> A cinematic wide-angle photograph of a modern law firm conference room at golden hour, glass table reflecting warm light, bookshelves with leather-bound books blurred in background, shallow depth of field, dark navy and gold tones, premium corporate atmosphere, 16:9 aspect ratio, photorealistic

### Image Optimization

- **Format**: Export as WebP (80% quality) — 40-60% smaller than JPEG
- **Dimensions**: 1920 × 800px
- **File name**: `services_hero.webp`
- **Alt text**: Already included in the HTML code

---

## Step 3: Create the Page in Beaver Builder

1. Go to **Pages → Add New**
2. Set the **Page Title** to `Legal Services`
3. Set the **Slug** to `legal-services`
4. Click **Launch Beaver Builder**
5. You should have a blank canvas

---

## Step 4: Build Each Section

For **each section below**, follow this process:

1. Click the **+ (Add Content)** button in the top left
2. Go to **Modules → HTML** (under "Basic Modules")
3. Drag the **HTML module** onto the page
4. In the HTML editor, **paste the code** for that section
5. Click **Save**
6. Repeat for the next section

---

### Section 1 — Hero

Copy everything between the `SECTION 1` comments from `services_page.html`.

**⚠️ Important**: Replace `services_hero.webp` in the `<img src="">` with your full WordPress media URL from Step 2.

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides
- Row → Background: **None**

---

### Section 2 — Service Pillars

Copy everything between the `SECTION 2` comments from `services_page.html`.

This section contains:
- Section header with eyebrow label
- 4 pillar cards in a 2×2 grid (stacks to single column on mobile)
- Each card has: icon, title, description, divider, sub-service checklist, and link to individual service page

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 3 — How It Works

Copy everything between the `SECTION 3` comments from `services_page.html`.

This section shows a 3-step horizontal process:
1. Book a Free Call
2. Get a Flat-Fee Quote
3. Move Forward with Confidence

Arrows connect the steps on desktop; they rotate vertically on mobile.

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 4 — CTA

Copy everything between the `SECTION 4` comments from `services_page.html`.

This is essentially the same CTA section from the homepage, with updated copy ("Schedule Free Intro Call" instead of "Schedule My Free Consultation").

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 5 — Locations

Copy everything between the `SECTION 5` comments from `services_page.html`.

Identical to the homepage Locations section.

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 6 — Scroll Animation Script

Copy the `SECTION 6` script from `services_page.html`. Add this as the **last** HTML module on the page.

This adds the subtle fade-up animation as sections scroll into view.

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

## Step 5: Set Up the 301 Redirect

After publishing the new page, set up a permanent redirect from the old URL.

### Method A — Redirection Plugin (Recommended)

1. Install and activate the **Redirection** plugin (free)
2. Go to **Tools → Redirection**
3. Add a new redirect:
   - **Source URL**: `/services-we-offer/`
   - **Target URL**: `/legal-services/`
   - **HTTP Code**: `301 — Moved Permanently`
4. Click **Add Redirect**

### Method B — .htaccess

Add this line to your `.htaccess` file before the WordPress rewrite rules:

```apache
Redirect 301 /services-we-offer/ /legal-services/
```

---

## Step 6: Update Internal Links

Search your entire site for links pointing to `/services-we-offer/` and update them to `/legal-services/`:

| Location | What to Update |
|---|---|
| **Navigation Menus** | Appearance → Menus → update the Services link URL |
| **Homepage Hero** | "Explore Services" button in BB → change href to `/legal-services/` |
| **Footer** | Any footer links to services |
| **Blog Posts** | Internal links in blog content |
| **Email Templates** | Any email sequences referencing the old URL |
| **Google My Business** | Update the services link in your GMB profile |

---

## Step 7: Notify Google

1. Go to [Google Search Console](https://search.google.com/search-console/)
2. Select the `costaraslaw.com` property
3. **URL Inspection** → Enter `https://costaraslaw.com/legal-services/` → Click **Request Indexing**
4. **Sitemaps** → Submit `https://costaraslaw.com/sitemap.xml`
5. Verify redirect: URL Inspection → Enter `https://costaraslaw.com/services-we-offer/` → confirm it shows as redirected

---

## Step 8: Publish & Test

1. Click **Done → Publish** in the top right of Beaver Builder
2. Test on desktop — verify all 6 sections render correctly
3. Test on mobile — confirm:
   - Hero text is centered with readable font size
   - Service cards stack to single column
   - Sub-service checklists switch to single column
   - Process steps stack vertically with rotated arrows
   - Location pills wrap neatly
   - CTA buttons are full-width
4. Test the 301 redirect — visit `costaraslaw.com/services-we-offer/` and confirm it redirects to `/legal-services/`
5. Run [PageSpeed Insights](https://pagespeed.web.dev/) on the new URL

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
| Icons show as text (e.g., "shield") | Confirm the Google Material Symbols font link is in Section 1 HTML. Clear cache. |
| Hero image not visible | Check the `<img src="">` URL is the full WordPress media URL. |
| Service cards not in 2×2 grid | Confirm `services_page_css.css` is appended in Additional CSS. |
| Process arrows not showing | Material Symbols font may not be loaded — check Section 1 font imports. |
| Mobile layout not stacking | Confirm the `@media (max-width: 960px)` and `@media (max-width: 600px)` blocks from the CSS are included. |
| Styles conflict with homepage | Services CSS uses `.cl-svc-` prefix — should not conflict. If issues occur, check for missing closing `</div>` tags. |

---

## Files Included

| File | Location |
|---|---|
| `services_page_css.css` | Append to WordPress Customizer → Additional CSS |
| `services_page.html` | Full HTML reference (all sections combined) |
| `Services_Page_BB_Instructions.md` | This file — your build guide |
