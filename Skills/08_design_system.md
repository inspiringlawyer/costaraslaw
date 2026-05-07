---
name: Costaras Law — Visual Design System
description: Complete design system for Costaras Law including color palette, typography, design principles, and UI component guidelines. Use this skill when building web pages, email templates, presentations, graphics, or any visual asset for the firm.
---

# Costaras Law — Visual Design System

## Color Palette

| Token | Hex | Usage |
|-------|-----|-------|
| Navy (primary) | `#0B1D3A` | Backgrounds, headings, primary buttons |
| Navy Light | `#132C54` | Hover states, secondary backgrounds |
| Navy Mid | `#0F2444` | Subtle dark variations |
| Navy Dark | `#06101F` | Footer, deep backgrounds |
| Gold (accent) | `#C9A84C` | CTAs, highlights, labels, icons |
| Gold Light | `#D4BA6A` | Hover states on gold elements |
| Gold Pale | `#F5EDD6` | Light accent backgrounds |
| White | `#FFFFFF` | Primary background |
| Off-White | `#F8F7F4` | Alternating section backgrounds |
| Light Gray | `#EFEFEF` | Borders, dividers |
| Medium Gray | `#8899AA` | Secondary text elements |
| Text Body | `#3A4A5C` | Primary body text |
| Text Light | `#6B7D8D` | Subtle / secondary text |

---

## Typography

| Role | Font | Weight | Fallback |
|------|------|--------|----------|
| Headings | Playfair Display | 600–800 | Georgia, serif |
| Body | Inter | 400–700 | Helvetica Neue, sans-serif |

**Font Import (Google Fonts):**
```css
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Inter:wght@300;400;500;600;700&display=swap');
```

---

## Type Scale

| Element | Size | Weight | Font |
|---------|------|--------|------|
| H1 | 56–72px | 700–800 | Playfair Display |
| H2 | 40–48px | 700 | Playfair Display |
| H3 | 28–32px | 600 | Playfair Display |
| H4 | 20–24px | 600 | Inter |
| Body Large | 18–20px | 400 | Inter |
| Body | 16px | 400 | Inter |
| Small / Caption | 13–14px | 400–500 | Inter |
| Label / Tag | 11–12px | 600 | Inter (uppercase, tracked) |

---

## Design Principles

- **Premium and uncluttered** — white space is intentional and generous
- **Strong visual hierarchy** — clear distinction between headings, subheadings, and body
- **Clean sections with deliberate spacing** — 80–120px section padding
- **Modern professional feel** — nothing dated or overly traditional
- **Clear calls to action** — one primary CTA per section; gold buttons on navy or white
- **Subtle micro-animations** — fade-in on scroll, hover state transitions
- **Glassmorphism for overlays** — `backdrop-filter: blur()` with semi-transparent navy
- **Gold accent borders and corner frames** — used for cards, testimonial blocks, featured content

---

## Button Styles

### Primary Button (Gold on Navy background)
```css
background: #C9A84C;
color: #0B1D3A;
padding: 14px 32px;
border-radius: 4px;
font-family: Inter, sans-serif;
font-weight: 600;
font-size: 15px;
letter-spacing: 0.5px;
transition: background 0.2s ease;
```

### Secondary Button (Outline)
```css
background: transparent;
border: 2px solid #C9A84C;
color: #C9A84C;
padding: 12px 30px;
border-radius: 4px;
font-weight: 600;
```

---

## Component Patterns

### Section Layout
- Full-width sections with max-width container (1200px, centered)
- Alternating white (`#FFFFFF`) and off-white (`#F8F7F4`) backgrounds
- Navy (`#0B1D3A`) dark sections for hero, CTA, footer

### Cards
- White background, subtle box-shadow
- Gold top border (3–4px) for featured cards
- 24–32px padding

### Testimonial Blocks
- Gold quotation mark or left border accent
- Italic body text in `#3A4A5C`
- Reviewer name in navy, bold
- Reviewer descriptor in `#8899AA`

### Hero Sections
- Navy or dark gradient background
- Playfair Display headline (white or gold)
- Inter subheadline (white or off-white)
- Gold primary CTA button
- Optional: background image with overlay

---

## Logo

- **Logo URL:** https://assets.cdn.filesafe.space/7ddkjb0m1qKwq9PPcv33/media/68c4ce722ed9a51872aa9465.png
- **Website Logo (transparent):** https://virteomcdn.blob.core.windows.net/wordpress-costaraslaw/2026/01/Costaras-Law-Edited-New-Font-Transparent-e1715090278638-768x164.png
- Always use on navy, white, or off-white backgrounds
- Maintain clear space equal to the logo height on all sides
- Never distort, recolor, or add drop shadows

---

## What to Avoid Visually

- Generic stock photos (smiling generic lawyers, gavels, scales of justice)
- Overcrowded layouts with too many competing elements
- Overly bright or neon colors
- Comic Sans, Times New Roman, or any decorative display fonts outside the brand system
- Low-contrast text combinations
- Centered body text blocks over 2 lines
