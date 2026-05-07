# Costaras Law — Homepage Redesign
## Beaver Builder Implementation Guide

---

## Overview

This guide walks you through building the new homepage in **Beaver Builder** using the code from two files:

| File | Purpose |
|---|---|
| `homepage_css_snippets.css` | Paste into WordPress Customizer — handles all styling |
| `homepage_redesign.html` | Copy section HTML into BB HTML modules |

The homepage has **9 sections** (no header/footer — your theme handles those):

1. Hero
2. Trust Bar (scrolling marquee)
3. Services (3 cards)
4. Why Costaras Law (differentiators)
5. Video (YouTube embed)
6. Meet Your Attorney
7. Testimonials (3 cards)
8. Booking CTA
9. Locations

---

## Step 1: Add the CSS

> This only needs to be done once. It styles everything.

1. Go to **WordPress Admin → Appearance → Customize**
2. Click **Additional CSS** (bottom of the left sidebar)
3. Open the file `homepage_css_snippets.css` in a text editor
4. **Select All** → **Copy** the entire contents
5. **Paste** it into the Additional CSS box
6. Click **Publish** (top right)

✅ Done — all the styling is now live globally.

---

## Step 2: Upload the Hero Image

1. Go to **WordPress Admin → Media → Add New**
2. Upload the file `hero_image.jpg` (the Costaras Law book + scales photo)
3. After upload, click on the image and **copy the File URL** (e.g., `https://costaraslaw.com/wp-content/uploads/2026/04/hero_image.jpg`)
4. Save this URL — you'll need it in Step 4

---

## Step 3: Set Up the Page in Beaver Builder

1. Go to **Pages → Home** (or whichever page is set as your homepage)
2. Click **Launch Beaver Builder**
3. **Delete all existing content rows** on the page (hover each row → click the ✕)
   - ⚠️ Take a backup first if you want to preserve the old layout
4. You should now have a blank canvas

---

## Step 4: Build Each Section

For **each section below**, follow this process:

1. Click the **+ (Add Content)** button in the top left
2. Go to **Modules → HTML** (under the "Basic Modules" group)
3. Drag the **HTML module** onto the page
4. In the HTML editor, **paste the code** for that section (provided below)
5. Click **Save**
6. Repeat for the next section

---

### Section 1 — Hero

Paste the following into an HTML module. **Replace `hero_image.jpg`** with the full WordPress URL you copied in Step 2:

```html
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Fraunces:ital,wght@1,400;1,600&family=Inter:wght@300;400;500;600&family=DM+Sans:wght@400;500;600&display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,300,0,0" rel="stylesheet"/>

<div class="cl-wrap">
<section class="cl-hero">
  <div class="cl-container">
    <div class="cl-hero-grid">
      <div class="cl-hero-content">
        <div class="cl-hero-tag">
          <span class="material-symbols-outlined">verified</span>
          Northern Ohio's Boutique Law Firm
        </div>
        <h1 class="cl-hero-h1">Your Business.<br>Your Family.<br><span class="cl-gold">Your Legacy —</span><br>Protected.</h1>
        <p class="cl-hero-sub" style="font-size:20px;">Legal strategy built for Northern Ohio business owners, entrepreneurs, and families who want more than paperwork — they want a plan that works.</p>
        <div class="cl-hero-actions">
          <a href="/schedule-consultation" class="cl-btn-gold">
            Schedule Your Free Consultation
            <span class="material-symbols-outlined" style="font-size:18px">arrow_forward</span>
          </a>
          <a href="/services-we-offer/" class="cl-btn-outline-white" style="color:#fff;">Explore Services</a>
        </div>
        <div class="cl-hero-trust">
          <div class="cl-trust-pill">
            <span class="material-symbols-outlined">star</span>
            <span>5.0 Google Rating</span>
          </div>
          <div class="cl-trust-pill">
            <span class="material-symbols-outlined">gavel</span>
            <span>Ohio Licensed</span>
          </div>
          <div class="cl-trust-pill">
            <span class="material-symbols-outlined">calendar_month</span>
            <span>Same-Week Available</span>
          </div>
        </div>
      </div>
      <div class="cl-hero-visual">
        <div class="cl-hero-photo-wrap">
          <img src="hero_image.jpg" alt="Costaras Law — Ohio's #1 Legacy Law Firm" class="cl-hero-photo-img"/>
          <div class="cl-hero-photo-overlay"></div>
        </div>
        <div class="cl-hero-badge-wrap">
          <div class="cl-hero-badge">
            <span class="material-symbols-outlined">workspace_premium</span>
            <div class="cl-hero-badge-text">
              <strong>Flat-Fee Pricing</strong>
              <span>No surprise bills</span>
            </div>
          </div>
          <div class="cl-hero-badge">
            <span class="material-symbols-outlined">location_on</span>
            <div class="cl-hero-badge-text">
              <strong>Serving All of Ohio</strong>
              <span>Cleveland · Akron · Columbus</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
</div>
```

> ⚠️ **Important**: Replace `hero_image.jpg` in the `<img src="">` with your full WordPress media URL from Step 2.

**BB Row Settings for this section:**
- Row → Content Width: **Full Width**
- Row → Row Background: **None** (the CSS handles it)
- Row → Padding: **0** on all sides

---

### Section 2 — Trust Bar (Scrolling Marquee)

```html
<div class="cl-wrap">
<div class="cl-trust-bar">
  <div class="cl-marquee-track">
    <div class="cl-marquee-item"><span class="material-symbols-outlined">star</span><span>5-Star Google Reviews</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">gavel</span><span>Ohio Licensed Attorneys</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">receipt_long</span><span>Flat-Fee Pricing — No Surprises</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">groups</span><span>Serving Business Owners Since 2005</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">location_on</span><span>Cleveland · Akron · Columbus · Lakewood · Parma</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">calendar_month</span><span>Same-Week Consultations Available</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">shield</span><span>Estate Planning · Business Law · Contracts</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">star</span><span>5-Star Google Reviews</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">gavel</span><span>Ohio Licensed Attorneys</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">receipt_long</span><span>Flat-Fee Pricing — No Surprises</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">groups</span><span>Serving Business Owners Since 2005</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">location_on</span><span>Cleveland · Akron · Columbus · Lakewood · Parma</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">calendar_month</span><span>Same-Week Consultations Available</span></div>
    <div class="cl-marquee-item"><span class="material-symbols-outlined">shield</span><span>Estate Planning · Business Law · Contracts</span></div>
  </div>
</div>
</div>
```

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 3 — Services

```html
<div class="cl-wrap">
<section class="cl-services">
  <div class="cl-container">
    <div class="cl-section-head">
      <span class="cl-section-label">What We Do</span>
      <h2>What Brings Most Clients Here</h2>
      <p>Three areas where having the right legal strategy changes everything.</p>
    </div>
    <div class="cl-services-grid">
      <div class="cl-service-card">
        <div class="cl-icon-circle">
          <span class="material-symbols-outlined">shield</span>
        </div>
        <h3>Estate Planning</h3>
        <p>Wills, trusts, powers of attorney — structured to protect your family and preserve your legacy without the paperwork overwhelm. Get a clear plan, not just documents.</p>
        <a href="/estateplanning/" class="cl-service-link">
          Explore Estate Planning
          <span class="material-symbols-outlined">arrow_forward</span>
        </a>
      </div>
      <div class="cl-service-card">
        <div class="cl-icon-circle">
          <span class="material-symbols-outlined">business_center</span>
        </div>
        <h3>Business Law</h3>
        <p>From LLC formation to contract negotiation and business acquisitions — counsel that moves at the speed of your business. Build it right from day one.</p>
        <a href="/business-formation/" class="cl-service-link">
          Explore Business Law
          <span class="material-symbols-outlined">arrow_forward</span>
        </a>
      </div>
      <div class="cl-service-card">
        <div class="cl-icon-circle">
          <span class="material-symbols-outlined">description</span>
        </div>
        <h3>Contract Review</h3>
        <p>Before you sign anything, know exactly what you're agreeing to. Fast, practical contract review that protects your position — typically delivered within 48 hours.</p>
        <a href="/business-contracts/" class="cl-service-link">
          Get a Contract Reviewed
          <span class="material-symbols-outlined">arrow_forward</span>
        </a>
      </div>
    </div>
  </div>
</section>
</div>
```

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 4 — Why Costaras Law

```html
<div class="cl-wrap">
<section class="cl-why">
  <div class="cl-container">
    <div class="cl-why-grid">
      <div class="cl-why-left">
        <span class="cl-section-label">Why Costaras Law</span>
        <h2>A <span class="cl-script">Different</span> Kind<br>of Law Firm</h2>
        <p>Most firms hand you documents and send you on your way. The goal here is different — practical strategy, clear communication, and counsel that actually moves things forward.</p>
        <a href="/about/" class="cl-btn-outline">Learn About the Firm</a>
      </div>
      <div class="cl-why-items">
        <div class="cl-why-item">
          <div class="cl-why-num">01</div>
          <div class="cl-why-item-body">
            <h4>Proactive, Not Reactive</h4>
            <p>Most attorneys show up when things go wrong. The goal here is to make sure they never do — with planning that anticipates problems before they cost you.</p>
          </div>
        </div>
        <div class="cl-why-item">
          <div class="cl-why-num">02</div>
          <div class="cl-why-item-body">
            <h4>Flat-Fee, No Surprises</h4>
            <p>No billable hour guessing games. Transparent, flat-fee pricing and direct access to your attorney from start to finish.</p>
          </div>
        </div>
        <div class="cl-why-item">
          <div class="cl-why-num">03</div>
          <div class="cl-why-item-body">
            <h4>Business-Minded Counsel</h4>
            <p>Legal advice that speaks your language — focused on outcomes, leverage, and decisions that move your business and family forward.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
</div>
```

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 5 — Video

```html
<div class="cl-wrap">
<section class="cl-video">
  <div class="cl-container">
    <div class="cl-section-head">
      <span class="cl-section-label">See How We Work</span>
      <h2>What Working With Costaras Law <span class="cl-script" style="color:var(--cl-gold)">Looks Like</span></h2>
      <p>A quick overview of our approach to protecting your business, family, and legacy.</p>
    </div>
    <div class="cl-video-wrap">
      <div class="cl-video-embed">
        <iframe width="560" height="315" src="https://www.youtube.com/embed/4lt0f-8zGVI?si=1TAINfbIm8LWfDY0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
      </div>
    </div>
  </div>
</section>
</div>
```

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 6 — Meet Your Attorney

```html
<div class="cl-wrap">
<section class="cl-attorney">
  <div class="cl-container">
    <div class="cl-attorney-grid">
      <div class="cl-attorney-photo" style="position:relative;">
        <img src="https://virteomcdn.blob.core.windows.net/wordpress-costaraslaw/2026/01/Nicholas-Costaras-Attorney-1-1.png" alt="Nicholas Costaras, Esq. — Founder & Managing Attorney at Costaras Law" class="cl-attorney-photo-img"/>
        <div class="cl-attorney-tag-wrap">
          <div class="cl-attorney-tag-card">
            <strong>Nicholas Costaras, Esq.</strong>
            <span>Founder &amp; Managing Attorney</span>
          </div>
        </div>
      </div>
      <div class="cl-attorney-content">
        <span class="cl-section-label">Meet Your Attorney</span>
        <h2>Built for Clients Who Take Their Future <span class="cl-script">Seriously</span></h2>
        <p class="cl-subtitle">Licensed Ohio Attorney · Estate Planning · Business Law · Contracts</p>
        <p>Nicholas Costaras, Esq. founded Costaras Law with one purpose: to give business owners and families in Northern Ohio access to strategic legal counsel — not just paperwork.</p>
        <p>A direct, practical attorney who cuts through legal complexity and delivers clear guidance. Whether structuring a business, protecting an estate, or reviewing a contract before signing, the focus is always on what matters most: getting it done right.</p>
        <div class="cl-attorney-quote">
          <p>"Clients don't come here to get buried in documents. They come here to get things done — correctly, completely, and with confidence."</p>
        </div>
        <a href="/schedule-consultation" class="cl-btn-gold">Book a Call with Nicholas <span class="material-symbols-outlined" style="font-size:18px">arrow_forward</span></a>
      </div>
    </div>
  </div>
</section>
</div>
```

> ✅ **Attorney Photo**: The professional headshot is already included using the CDN-hosted image.

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 7 — Testimonials

```html
<div class="cl-wrap">
<section class="cl-testimonials">
  <div class="cl-container">
    <div class="cl-section-head">
      <span class="cl-section-label">Client Reviews</span>
      <h2>What Clients <span class="cl-script" style="color:var(--cl-gold)">Are Saying</span></h2>
      <p>Hear directly from clients across Northeast Ohio.</p>
    </div>
    <div class="cl-testi-grid">
      <div class="cl-testi-card">
        <div class="cl-testi-stars">
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
        </div>
        <blockquote>"Nicholas has been incredibly helpful to me as I launch a small business. He's helped me build my LLC and accompanying paperwork on solid legal footing and has stepped in several times as needed to assist with additional steps to help me minimize my risk and keep my assets safe. I would highly recommend making this investment early on when starting a new business!"</blockquote>
        <cite>Laura Babka — LLC &amp; Small Business Client</cite>
      </div>
      <div class="cl-testi-card">
        <div class="cl-testi-stars">
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
        </div>
        <blockquote>"Reliable, motivated, knowledgeable, and passionate are just a few words to describe Nicholas and his work with his clients. If you need business legal services, Costaras Law is the one to call. Nicholas recently helped with a governmental contract and he was able to complete it with ease and professionalism. I would highly recommend him for any of your business needs."</blockquote>
        <cite>Joe Farago — Business Law Client</cite>
      </div>
      <div class="cl-testi-card">
        <div class="cl-testi-stars">
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
          <span class="material-symbols-outlined">star</span>
        </div>
        <blockquote>"Nick is exactly what you want in an attorney. He is always professional and gives clients all the time they need to understand the situation. His flat fee model worked great for me. Highly recommend."</blockquote>
        <cite>Natalie Thomas — Flat-Fee Client</cite>
      </div>
    </div>
    <div style="text-align:center;margin-top:32px;">
      <a href="https://share.google/1T7PRGwL6kEpRI8gz" target="_blank" rel="noopener" class="cl-btn-gold" style="display:inline-flex;align-items:center;gap:8px;">
        Read All 5-Star Reviews on Google
        <span class="material-symbols-outlined" style="font-size:18px">open_in_new</span>
      </a>
    </div>
  </div>
</section>
</div>
```

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 8 — Booking CTA

```html
<div class="cl-wrap">
<section class="cl-cta">
  <div class="cl-container">
    <div class="cl-cta-inner">
      <span class="cl-section-label">Free Consultation</span>
      <h2>Ready to Build a Legal Strategy That <span class="cl-script" style="color:var(--cl-gold)">Works?</span></h2>
      <p>A free consultation isn't a sales call — it's 20 minutes to understand your situation and find the clearest next step. No pressure. No jargon. Just a straightforward conversation.</p>
      <div class="cl-cta-trust-row">
        <div class="cl-cta-trust-item">
          <span class="material-symbols-outlined">check_circle</span>
          Free and no obligation
        </div>
        <div class="cl-cta-trust-item">
          <span class="material-symbols-outlined">check_circle</span>
          Available same week
        </div>
        <div class="cl-cta-trust-item">
          <span class="material-symbols-outlined">check_circle</span>
          Flat-fee quote upfront
        </div>
      </div>
      <div class="cl-cta-actions">
        <a href="/schedule-consultation" class="cl-btn-gold" style="font-size:1rem;padding:16px 36px;">
          Schedule My Free Consultation
          <span class="material-symbols-outlined" style="font-size:20px">calendar_month</span>
        </a>
        <a href="tel:4406556200" class="cl-btn-outline-white" style="color:var(--cl-gold);border-color:var(--cl-gold);">
          <span class="material-symbols-outlined" style="font-size:18px">phone</span>
          (440) 655-6200
        </a>
      </div>
      <p class="cl-cta-note">No obligation. No pressure. Just a conversation about what comes next.</p>
    </div>
  </div>
</section>
</div>
```

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

### Section 9 — Locations

```html
<div class="cl-wrap">
<section class="cl-locations">
  <div class="cl-container">
    <div class="cl-locations-head">
      <span class="cl-section-label">Where We Serve</span>
      <h2>Serving All of Northern Ohio</h2>
      <p>Headquartered in Greater Cleveland — advising clients across Cuyahoga, Lorain, Medina, Summit, Portage, Geauga, and Lake counties.</p>
    </div>
    <div class="cl-location-pills">
      <a href="/estate-planning-business-legal-services-akron/" class="cl-location-pill"><span class="material-symbols-outlined">location_on</span> Akron</a>
      <a href="/estateplanning/" class="cl-location-pill"><span class="material-symbols-outlined">location_on</span> Cleveland</a>
      <a href="/estate-planning-attorney-columbus-oh/" class="cl-location-pill"><span class="material-symbols-outlined">location_on</span> Columbus</a>
      <a href="/estate-planning-business-legal-services-lakewood/" class="cl-location-pill"><span class="material-symbols-outlined">location_on</span> Lakewood</a>
      <a href="/estate-planning-business-legal-services-parma/" class="cl-location-pill"><span class="material-symbols-outlined">location_on</span> Parma</a>
      <span class="cl-location-pill"><span class="material-symbols-outlined">location_on</span> Cuyahoga County</span>
      <span class="cl-location-pill"><span class="material-symbols-outlined">location_on</span> Summit County</span>
      <span class="cl-location-pill"><span class="material-symbols-outlined">location_on</span> Lorain County</span>
      <span class="cl-location-pill"><span class="material-symbols-outlined">location_on</span> Medina County</span>
      <span class="cl-location-pill"><span class="material-symbols-outlined">location_on</span> Lake County</span>
    </div>
  </div>
</section>
</div>
```

**BB Row Settings:**
- Row → Content Width: **Full Width**
- Row → Padding: **0** on all sides

---

## Step 5: Add the Scroll Animation Script

After all 8 sections are added, add **one final HTML module** at the very bottom of the page:

```html
<script>
(function(){
  var items=document.querySelectorAll('.cl-service-card,.cl-why-item,.cl-testi-card,.cl-attorney-grid,.cl-hero-visual');
  if(!items.length) return;
  var obs=new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if(e.isIntersecting){e.target.style.opacity='1';e.target.style.transform='translateY(0)';}
    });
  },{threshold:0.1});
  items.forEach(function(el){
    el.style.opacity='0';
    el.style.transform='translateY(24px)';
    el.style.transition='opacity .5s ease,transform .5s ease';
    obs.observe(el);
  });
})();
</script>
```

This adds the subtle fade-up animation as sections scroll into view.

---

## Step 6: Publish & Test

1. Click **Done → Publish** in the top right of Beaver Builder
2. View the page on desktop — check all 8 sections render correctly
3. Open your phone and visit the site — confirm:
   - Hero stacks (text on top, image below)
   - Buttons are full-width
   - Service cards are single column
   - Trust bar scrolls smoothly
   - Location pills wrap neatly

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
| Icons show as text (e.g., "star") | Make sure the Google Material Symbols font import is in your Additional CSS. Clear any cache plugin. |
| Hero text is invisible/dark | Confirm `homepage_css_snippets.css` is pasted into Additional CSS. The `.cl-hero .cl-hero-h1` rule sets it to white. |
| Sections have extra spacing | Check that the BB row padding is set to 0 on all sides |
| Buttons look different | Your theme may be overriding button styles. Add `!important` to the `.cl-btn-gold` rules if needed. |
| Marquee doesn't scroll | Check that the trust bar HTML has the duplicate items (there should be 14 items, 7 repeated twice). |
| Mobile layout not stacking | Make sure the CSS includes the `@media (max-width: 960px)` and `@media (max-width: 600px)` blocks. |

---

## Files Included

| File | Location |
|---|---|
| `homepage_css_snippets.css` | Paste into WordPress Customizer → Additional CSS |
| `homepage_redesign.html` | Full HTML reference (all sections combined) |
| `hero_image.jpg` | Upload to WordPress Media Library |
| `Homepage_BB_Instructions.md` | This file — your build guide |
