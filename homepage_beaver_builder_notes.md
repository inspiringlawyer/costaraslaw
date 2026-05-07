# Costaras Law — Homepage Beaver Builder Build Guide

> **Design Reference:** Open `homepage_redesign.html` in a browser to see the full visual mockup before building.
> **CSS:** Paste `homepage_css_snippets.css` into: WordPress Admin → Appearance → Customize → Additional CSS

---

## Step 0 — Pre-Build Setup

1. **Install Google Fonts** — Add to `functions.php` or use a plugin like "Google Fonts for WordPress":
   - `Playfair Display` (400, 600, 700 + italic)
   - `Fraunces` (italic 400, 600)
   - `Inter` (300, 400, 500, 600)
   - `DM Sans` (400, 500, 600)

2. **Install Material Symbols** — Add to `functions.php`:
   ```php
   function costaras_enqueue_material_symbols() {
       wp_enqueue_style('material-symbols', 'https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght@300');
   }
   add_action('wp_enqueue_scripts', 'costaras_enqueue_material_symbols');
   ```

3. **Paste CSS** — Appearance → Customize → Additional CSS → paste `homepage_css_snippets.css`

4. **Set Page Template** — Edit homepage → Page Attributes → Template: `Beaver Builder`

---

## Section 1 — Sticky Navigation

**Method:** Use existing Astra/GeneratePress/BB Theme Builder header.

**Customizer Settings:**
- Header background: `#0F172A`
- Logo max-height: `44px`
- Nav link color: `rgba(255,255,255,0.9)`
- Nav link hover: `#C9A84C`
- Primary button: Background `#C9A84C`, Text `#0F172A`, border-radius `50px`
- Button text: `Schedule Free Consult`
- Button link: `/schedule-consultation`

---

## Section 2 — Hero

**BB Row Settings:**
- Row ID: `hero`
- Background: Custom CSS class `cl-hero-row`
- Min height: `100vh`
- Content width: `1180px`
- Top padding: `120px`, Bottom: `80px`

**Layout:** 2 columns (50% / 50%)

### Left Column Modules (top to bottom):

1. **HTML Module** — Hero tag badge:
   ```html
   <div class="cl-trust-pill" style="margin-bottom:24px;">
     <span class="material-symbols-outlined" style="color:#C9A84C;font-size:16px;">verified</span>
     <span style="font-size:.82rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#C9A84C;">Northern Ohio's Boutique Law Firm</span>
   </div>
   ```

2. **Heading Module** — H1:
   - Text: `Your Business. Your Family. Your Legacy — Protected.`
   - Font: Playfair Display, 700, 56px desktop / 36px mobile
   - Color: `#FFFFFF`
   - *(Wrap "Your Legacy —" in `<span style="color:#C9A84C">` using HTML module instead)*

3. **Text Module** — Subheadline:
   - Text: `Legal strategy built for Northern Ohio business owners, entrepreneurs, and families who want more than paperwork — they want a plan that works.`
   - Font: Inter, 300, 18px, color `rgba(255,255,255,0.75)`

4. **Button Module** — Primary CTA:
   - CSS class: `cl-btn-gold`
   - Text: `Schedule Your Free Consultation →`
   - Link: `/schedule-consultation`

5. **Button Module** — Secondary CTA:
   - CSS class: `cl-btn-outline-white`
   - Text: `Explore Services`
   - Link: `/services-we-offer/`

6. **HTML Module** — Trust pills:
   ```html
   <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:8px;">
     <div class="cl-trust-pill"><span class="material-symbols-outlined" style="font-size:18px;color:#C9A84C;">star</span><span>5.0 Google Rating</span></div>
     <div class="cl-trust-pill"><span class="material-symbols-outlined" style="font-size:18px;color:#C9A84C;">gavel</span><span>Ohio Licensed</span></div>
     <div class="cl-trust-pill"><span class="material-symbols-outlined" style="font-size:18px;color:#C9A84C;">calendar_month</span><span>Same-Week Available</span></div>
   </div>
   ```

### Right Column:
- **Photo Module** — Nicholas Costaras professional photo
  - Border radius: `24px`
  - Box shadow: `0 32px 80px rgba(0,0,0,.5)`

---

## Section 3 — Trust Bar (Scrolling Marquee)

**BB Row Settings:**
- Background: `#0F172A`
- Top/Bottom padding: `18px`
- Row CSS class: `cl-trust-bar`
- Full width: ✅

**1 Column → HTML Module:**
```html
<div class="cl-marquee-track">
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">star</span><span>5-Star Google Reviews</span></div>
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">gavel</span><span>Ohio Licensed Attorneys</span></div>
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">receipt_long</span><span>Flat-Fee Pricing — No Surprises</span></div>
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">groups</span><span>Serving Business Owners Since 2005</span></div>
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">location_on</span><span>Cleveland · Akron · Columbus · Lakewood · Parma</span></div>
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">calendar_month</span><span>Same-Week Consultations Available</span></div>
  <!-- Duplicate items below for seamless loop -->
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">star</span><span>5-Star Google Reviews</span></div>
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">gavel</span><span>Ohio Licensed Attorneys</span></div>
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">receipt_long</span><span>Flat-Fee Pricing — No Surprises</span></div>
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">groups</span><span>Serving Business Owners Since 2005</span></div>
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">location_on</span><span>Cleveland · Akron · Columbus · Lakewood · Parma</span></div>
  <div class="cl-marquee-item"><span class="material-symbols-outlined" style="color:#C9A84C;font-size:18px;">calendar_month</span><span>Same-Week Consultations Available</span></div>
</div>
```

---

## Section 4 — Services Cards

**BB Row Settings:**
- Background: `#F8FAFC`
- Top/Bottom padding: `100px`
- Content width: `1180px`

**Layout:** 1 column (full-width heading) + 3-column grid

### Heading Row (1 col):
1. **HTML Module** — `<span class="cl-section-label">What We Do</span>`
2. **Heading Module** — `What Brings Most Clients Here` — Playfair Display, 700, 44px, navy
3. **Text Module** — `Three areas where having the right legal strategy changes everything.` — Inter, muted

### Cards Row (3 equal columns):

**Each column contains an HTML Module:**
```html
<div class="cl-service-card">
  <div class="cl-icon-circle">
    <span class="material-symbols-outlined" style="color:#C9A84C;font-size:24px;">shield</span>
  </div>
  <h3 style="font-family:'Playfair Display',serif;font-size:1.3rem;margin-bottom:12px;color:#0F172A;">Estate Planning</h3>
  <p style="font-size:.92rem;color:#64748B;margin-bottom:24px;line-height:1.65;">Wills, trusts, powers of attorney — structured to protect your family and preserve your legacy without the paperwork overwhelm.</p>
  <a href="/estateplanning/" class="cl-service-link">Explore Estate Planning <span class="material-symbols-outlined" style="font-size:18px;">arrow_forward</span></a>
</div>
```
*(Repeat for Business Law with `business_center` icon → `/business-formation/`, and Contract Review with `description` icon → `/business-contracts/`)*

---

## Section 5 — Why Costaras Law

**BB Row Settings:**
- Background: `#FFFFFF`
- Top/Bottom padding: `100px`

**Layout:** 2 columns (40% left / 60% right)

### Left Column:
1. **HTML Module** — `<span class="cl-section-label">Why Costaras Law</span>`
2. **Heading Module** — `A Different Kind of Law Firm`
   - *(Italicize "Different" in gold using HTML module with Fraunces font)*
3. **Text Module** — differentiator intro paragraph
4. **Button Module** — CSS class: `cl-btn-outline`, text: `Learn About the Firm`, link: `/about/`

### Right Column (3 numbered items — HTML Modules):
```html
<div style="display:flex;gap:20px;align-items:flex-start;margin-bottom:32px;">
  <div class="cl-why-num">01</div>
  <div>
    <h4 style="font-family:'Playfair Display',serif;font-size:1.05rem;margin-bottom:6px;color:#0F172A;">Proactive, Not Reactive</h4>
    <p style="font-size:.9rem;color:#64748B;line-height:1.6;">Most attorneys show up when things go wrong. The goal here is to make sure they never do — with planning that anticipates problems before they cost you.</p>
  </div>
</div>
```
*(Repeat for 02 and 03)*

---

## Section 6 — Meet Nicholas Costaras

**BB Row Settings:**
- Background: `#F8FAFC`
- Top/Bottom padding: `100px`

**Layout:** 2 columns (42% left / 58% right)

### Left Column:
- **Photo Module** — Nicholas Costaras photo, border-radius `20px`
- Below photo: **HTML Module** with name/title card:
  ```html
  <div style="background:#fff;border-radius:12px;padding:16px 20px;box-shadow:0 8px 32px rgba(0,0,0,.1);text-align:center;margin-top:-30px;margin-left:12px;margin-right:12px;position:relative;z-index:1;">
    <strong style="display:block;font-family:'Playfair Display',serif;font-size:.95rem;color:#0F172A;">Nicholas Costaras, Esq.</strong>
    <span style="font-size:.8rem;color:#64748B;">Founder &amp; Managing Attorney</span>
  </div>
  ```

### Right Column:
1. **HTML Module** — `<span class="cl-section-label">Meet Your Attorney</span>`
2. **Heading Module** — `Built for Clients Who Take Their Future Seriously`
3. **Text Module** — subtitle: `Licensed Ohio Attorney · Estate Planning · Business Law · Contracts`
4. **Text Editor** — 2 bio paragraphs
5. **HTML Module** — quote block:
   ```html
   <div class="cl-quote-block">
     <p>"Clients don't come here to get buried in documents. They come here to get things done — correctly, completely, and with confidence."</p>
   </div>
   ```
6. **Button Module** — CSS class: `cl-btn-gold`, text: `Book a Call with Nicholas →`, link: `/schedule-consultation`

---

## Section 7 — Testimonials

**BB Row Settings:**
- Background: `#0F172A`
- Top/Bottom padding: `100px`

**Layout:** 1 heading column + 3-column testimonial grid

### Heading Row:
1. **HTML Module** — `<span class="cl-section-label">Client Reviews</span>`
2. **Heading Module** — `What Clients Are Saying` — color: `#FFFFFF`
3. **Text Module** — color: `rgba(255,255,255,0.6)`

### Testimonial Cards Row (3 equal columns):

Each column — **HTML Module:**
```html
<div class="cl-testi-card">
  <div style="display:flex;gap:4px;margin-bottom:20px;">
    <span class="material-symbols-outlined" style="font-size:18px;color:#C9A84C;font-variation-settings:'FILL' 1;">star</span>
    <!-- × 5 stars -->
  </div>
  <blockquote>"[testimonial text]"</blockquote>
  <cite>Google Review — [Client Type]</cite>
</div>
```

---

## Section 8 — Booking CTA (Primary Conversion)

**BB Row Settings:**
- CSS class: `cl-cta-row`
- Top/Bottom padding: `100px`
- Content alignment: center

**Layout:** 1 centered column (max-width 700px via CSS)

Modules (all centered):
1. **HTML Module** — `<span class="cl-section-label">Free Consultation</span>`
2. **Heading Module** — `Ready to Build a Legal Strategy That Works?` — color `#FFFFFF`, font Playfair Display
3. **Text Module** — body copy — color `rgba(255,255,255,0.7)`
4. **HTML Module** — trust row:
   ```html
   <div style="display:flex;justify-content:center;flex-wrap:wrap;gap:24px;margin-bottom:32px;">
     <div class="cl-cta-trust-item"><span class="material-symbols-outlined" style="font-size:18px;color:#C9A84C;font-variation-settings:'FILL' 1;">check_circle</span> Free and no obligation</div>
     <div class="cl-cta-trust-item"><span class="material-symbols-outlined" style="font-size:18px;color:#C9A84C;font-variation-settings:'FILL' 1;">check_circle</span> Available same week</div>
     <div class="cl-cta-trust-item"><span class="material-symbols-outlined" style="font-size:18px;color:#C9A84C;font-variation-settings:'FILL' 1;">check_circle</span> Flat-fee quote upfront</div>
   </div>
   ```
5. **Button Module** — CSS class: `cl-btn-gold`, large size, text: `Schedule My Free Consultation`, link: `/schedule-consultation`
6. **Button Module** — CSS class: `cl-btn-outline-white`, text: `(440) 655-6200`, link: `tel:4406556200`
7. **Text Module** — `No obligation. No pressure. Just a conversation about what comes next.` — small, muted

---

## Section 9 — Locations

**BB Row Settings:**
- Background: `#F8FAFC`
- Top/Bottom padding: `80px`

**Layout:** 1 centered column

Modules:
1. **HTML Module** — `<span class="cl-section-label">Where We Serve</span>`
2. **Heading Module** — `Serving All of Northern Ohio`
3. **Text Module** — counties description
4. **HTML Module** — location pills:
   ```html
   <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin-top:32px;">
     <a href="/estate-planning-business-legal-services-akron/" class="cl-location-pill">
       <span class="material-symbols-outlined" style="font-size:16px;color:#C9A84C;">location_on</span> Akron
     </a>
     <!-- repeat for each location -->
   </div>
   ```

---

## Section 10 — Footer

**Use BB Theme Builder > Footer template**

**Layout:** 4-column grid

| Column | Content |
|---|---|
| Col 1 (2fr) | Logo + tagline + phone + email links |
| Col 2 (1fr) | Services links list |
| Col 3 (1fr) | Company links list |
| Col 4 (1.5fr) | "Schedule Free Consult" gold button + social icons |

**Footer Row Settings:**
- Background: `#0F172A`
- Text color: `rgba(255,255,255,0.6)`
- Link color: `rgba(255,255,255,0.6)` → hover `#FFFFFF`

**Bottom Bar:**
- Border-top: `1px solid rgba(255,255,255,0.08)`
- Left: `© 2026 Costaras Law. All rights reserved. Attorney Advertising.`
- Right: Privacy Policy · Terms of Use

---

## Notes for Your Developer

- **Replace all photo placeholders** with actual photos of Nicholas Costaras
- **Material Symbols** requires a Google Fonts stylesheet link — add to header
- **The hero background** uses a CSS gradient — no image needed
- **Testimonials** — verify client approval before publishing with Google Review attribution
- **Phone number** `(440) 655-6200` — confirm this is the correct display number
- **Schedule consultation URL** — confirm final booking page URL before go-live
- **BB Module Character Limit** — if pasting HTML modules into BB and hitting the 65k character limit, split large HTML modules into 2 smaller ones per column
