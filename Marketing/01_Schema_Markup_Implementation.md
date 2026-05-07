# Schema Markup Implementation Guide — Costaras Law

> **Purpose:** Copy-paste these JSON-LD code blocks into WordPress to make Costaras Law visible to AI search engines (Google AI Overviews, ChatGPT, Perplexity, Gemini).
>
> **Where to add:** Install **Rank Math SEO** plugin (free) → go to each page → scroll to "Schema" tab → choose "Custom Schema" → paste the relevant block.
>
> **Alternative:** Go to WordPress → Appearance → Customize → Additional Scripts → paste into `<head>` section wrapped in `<script type="application/ld+json">` tags.

---

## 1. Homepage — Organization + LegalService

**Page:** `costaraslaw.com/` (Homepage)

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LegalService",
  "name": "Costaras Law",
  "url": "https://costaraslaw.com",
  "logo": "https://assets.cdn.filesafe.space/7ddkjb0m1qKwq9PPcv33/media/68c4ce722ed9a51872aa9465.png",
  "image": "https://assets.cdn.filesafe.space/7ddkjb0m1qKwq9PPcv33/media/68c4ce722ed9a51872aa9465.png",
  "description": "Costaras Law is a modern boutique law firm in Greater Cleveland, Ohio providing flat-fee estate planning, business formation, contract review, real estate transactions, and M&A counsel for business owners, entrepreneurs, and families across Northeast Ohio.",
  "slogan": "Build, Protect & Grow Your Legacy",
  "foundingDate": "2011",
  "founder": {
    "@type": "Person",
    "name": "Nicholas Costaras",
    "jobTitle": "Founder & Managing Partner",
    "url": "https://costaraslaw.com/who-is-nicholas-costaras/"
  },
  "areaServed": [
    {"@type": "City", "name": "Cleveland", "containedInPlace": {"@type": "State", "name": "Ohio"}},
    {"@type": "City", "name": "Parma", "containedInPlace": {"@type": "State", "name": "Ohio"}},
    {"@type": "City", "name": "Lakewood", "containedInPlace": {"@type": "State", "name": "Ohio"}},
    {"@type": "City", "name": "Akron", "containedInPlace": {"@type": "State", "name": "Ohio"}},
    {"@type": "City", "name": "Columbus", "containedInPlace": {"@type": "State", "name": "Ohio"}},
    {"@type": "AdministrativeArea", "name": "Cuyahoga County"},
    {"@type": "AdministrativeArea", "name": "Lorain County"},
    {"@type": "AdministrativeArea", "name": "Medina County"},
    {"@type": "AdministrativeArea", "name": "Summit County"},
    {"@type": "AdministrativeArea", "name": "Portage County"},
    {"@type": "AdministrativeArea", "name": "Geauga County"},
    {"@type": "AdministrativeArea", "name": "Lake County"}
  ],
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Parma",
    "addressRegion": "OH",
    "addressCountry": "US"
  },
  "email": "info@costaraslaw.com",
  "url": "https://costaraslaw.com",
  "priceRange": "Flat-Fee",
  "paymentAccepted": "Flat-Fee",
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "5.0",
    "bestRating": "5",
    "worstRating": "1",
    "ratingCount": "25"
  },
  "sameAs": [
    "https://www.linkedin.com/company/costaraslaw",
    "https://www.facebook.com/costaraslaw",
    "https://www.youtube.com/@costaraslaw"
  ],
  "hasOfferCatalog": {
    "@type": "OfferCatalog",
    "name": "Legal Services",
    "itemListElement": [
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Estate Planning", "url": "https://costaraslaw.com/estateplanning/"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Business Formation", "url": "https://costaraslaw.com/business-formation/"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Contract Review & Negotiation", "url": "https://costaraslaw.com/business-contracts/"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Mergers & Acquisitions", "url": "https://costaraslaw.com/mergers-and-acquisitions/"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Real Estate Transactions"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Wills & Trusts", "url": "https://costaraslaw.com/wills/"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Advanced Trust Planning", "url": "https://costaraslaw.com/advanced-trust-planning/"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Succession Planning"}}
    ]
  }
}
</script>
```

> **Note:** Update `ratingCount` with the actual number of Google reviews.

---

## 2. Attorney Bio Page — Person + Attorney

**Page:** `costaraslaw.com/who-is-nicholas-costaras/`

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Attorney",
  "name": "Nicholas Costaras",
  "givenName": "Nicholas",
  "familyName": "Costaras",
  "honorificSuffix": "Esq.",
  "jobTitle": "Founder & Managing Partner",
  "url": "https://costaraslaw.com/who-is-nicholas-costaras/",
  "worksFor": {
    "@type": "LegalService",
    "name": "Costaras Law",
    "url": "https://costaraslaw.com"
  },
  "memberOf": [
    {"@type": "Organization", "name": "National Association of Estate Planners & Councils"},
    {"@type": "Organization", "name": "Estate Planning Council of Cleveland"},
    {"@type": "Organization", "name": "Supreme Court of Ohio"},
    {"@type": "Organization", "name": "Westshore Bar Association"},
    {"@type": "Organization", "name": "Business Network International"},
    {"@type": "Organization", "name": "Council of Smaller Enterprises (COSE)"}
  ],
  "knowsAbout": [
    "Estate Planning",
    "Business Formation",
    "Contract Review",
    "Mergers and Acquisitions",
    "Real Estate Transactions",
    "Wills and Trusts",
    "Succession Planning",
    "Asset Protection",
    "Ohio Business Law"
  ],
  "sameAs": [
    "https://www.linkedin.com/company/costaraslaw"
  ]
}
</script>
```

---

## 3. Estate Planning Service Page — FAQPage

**Page:** `costaraslaw.com/estateplanning/`

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is included in an estate plan in Ohio?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A comprehensive estate plan in Ohio typically includes a last will and testament, a revocable living trust (if appropriate), financial and healthcare powers of attorney, a living will or advance directive, and beneficiary designation reviews. Costaras Law creates each plan on a flat-fee basis with unlimited revisions, tailored to protect families and business owners in Greater Cleveland and across Northeast Ohio."
      }
    },
    {
      "@type": "Question",
      "name": "How much does estate planning cost in Ohio?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Estate planning costs in Ohio vary based on complexity. A basic will typically costs between $500 and $1,500. A comprehensive estate plan including a revocable living trust, powers of attorney, and healthcare directives typically ranges from $2,000 to $5,000. Costaras Law handles all estate planning on a flat-fee basis — no hourly billing, no surprise charges, and unlimited revisions are included."
      }
    },
    {
      "@type": "Question",
      "name": "What is the difference between a will and a trust in Ohio?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A will is a legal document that directs how assets are distributed after death and must go through Ohio probate court. A revocable living trust holds assets during life and transfers them after death without probate, providing privacy and faster distribution. Trusts are often preferred by Ohio business owners and families with real estate in multiple counties or higher-value estates."
      }
    },
    {
      "@type": "Question",
      "name": "Do I need a living trust if I live in Ohio?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A living trust is not legally required in Ohio, but it offers significant advantages. Ohio probate can take 6 to 12 months and becomes public record. A revocable living trust avoids probate entirely, keeps asset details private, and allows for faster distribution to beneficiaries. It is especially valuable for Ohio residents who own real estate, run a business, or want to protect minor children's inheritances."
      }
    },
    {
      "@type": "Question",
      "name": "What happens if you die without a will in Ohio?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "If someone dies without a will in Ohio (intestate), state law determines how assets are distributed. Under Ohio Revised Code Chapter 2105, a surviving spouse typically receives the entire estate if there are no children, or a share if there are descendants. Without a spouse, assets pass to children, parents, or more distant relatives. The probate court appoints an administrator, and the process can be lengthy and expensive."
      }
    },
    {
      "@type": "Question",
      "name": "How often should an estate plan be updated?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "An estate plan should be reviewed every 3 to 5 years and updated after major life events including marriage, divorce, the birth of a child, significant asset changes, a move to another state, or changes in Ohio tax law. Business owners should also review their estate plan whenever business ownership structure changes."
      }
    }
  ]
}
</script>
```

---

## 4. Business Formation Service Page — FAQPage

**Page:** `costaraslaw.com/business-formation/`

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How do I form an LLC in Ohio?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "To form an LLC in Ohio, file Articles of Organization with the Ohio Secretary of State, choose a statutory agent, obtain an EIN from the IRS, and draft an operating agreement. Filing costs $99 online. Costaras Law handles the entire formation process on a flat-fee basis, including the operating agreement, EIN application, and entity strategy consultation."
      }
    },
    {
      "@type": "Question",
      "name": "What is the difference between an LLC and an S-Corp in Ohio?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "An LLC provides liability protection with pass-through taxation and flexible management. An S-Corp also provides liability protection but requires a formal corporate structure with officers and directors, and can reduce self-employment taxes for owners who pay themselves a reasonable salary. The right choice depends on revenue level, number of owners, and long-term goals. Most Ohio small businesses start as LLCs."
      }
    },
    {
      "@type": "Question",
      "name": "Do I need an operating agreement for my Ohio LLC?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "While Ohio does not legally require an operating agreement for single-member LLCs, having one is strongly recommended. An operating agreement defines ownership percentages, profit distribution, decision-making authority, dispute resolution, and exit procedures. Without one, Ohio default rules apply — which may not align with your intentions. Banks, investors, and partners often require a written operating agreement."
      }
    },
    {
      "@type": "Question",
      "name": "How much does it cost to start a business in Ohio?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The Ohio Secretary of State filing fee for an LLC is $99 (online). Additional costs include statutory agent service ($50-$300 per year), EIN registration (free from IRS), and legal fees for drafting an operating agreement. Costaras Law offers flat-fee business formation packages that include formation filing, operating agreement, EIN application, and initial legal strategy consultation."
      }
    }
  ]
}
</script>
```

---

## 5. Business Contracts Service Page — FAQPage

**Page:** `costaraslaw.com/business-contracts/`

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Do I need a lawyer to review a business contract?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A lawyer review is strongly recommended before signing any business contract. An attorney can identify hidden risks including unfavorable auto-renewal clauses, overbroad indemnification, non-compete restrictions, and liability exposure that may not be obvious to non-lawyers. Costaras Law offers flat-fee contract reviews with fast turnaround, so the cost is predictable and the review is thorough."
      }
    },
    {
      "@type": "Question",
      "name": "What types of business contracts should be reviewed by an attorney?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Any contract that creates a financial obligation or legal liability should be reviewed. This includes vendor agreements, service contracts, partnership agreements, commercial leases, independent contractor agreements, non-disclosure agreements, non-compete agreements, and purchase agreements. A legal review is especially important for contracts involving long-term commitments, significant dollar amounts, or intellectual property."
      }
    },
    {
      "@type": "Question",
      "name": "How long does a contract review take?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "At Costaras Law, most contract reviews are completed within 2 to 5 business days depending on complexity. Urgent reviews can often be accommodated. Every review includes a plain-English summary of key terms, identified risks, and recommended changes — delivered on a flat-fee basis with no hourly charges."
      }
    }
  ]
}
</script>
```

---

## 6. Location Pages — LocalBusiness Schema

**Use this template for each location page.** Change the city name and URL for each.

**Pages:** Parma, Akron, Columbus, Lakewood, and the new Cleveland page

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LegalService",
  "name": "Costaras Law — [CITY NAME]",
  "url": "https://costaraslaw.com/[LOCATION-SLUG]/",
  "description": "Costaras Law provides flat-fee estate planning, business formation, contract review, and M&A counsel for business owners and families in [CITY NAME], Ohio.",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "[CITY NAME]",
    "addressRegion": "OH",
    "addressCountry": "US"
  },
  "parentOrganization": {
    "@type": "LegalService",
    "name": "Costaras Law",
    "url": "https://costaraslaw.com"
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "5.0",
    "bestRating": "5",
    "ratingCount": "25"
  },
  "priceRange": "Flat-Fee"
}
</script>
```

---

## 7. Blog Posts — Article Schema (Template)

**Add to every blog post** — update the fields for each post:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "[POST TITLE]",
  "author": {
    "@type": "Person",
    "name": "Nicholas Costaras",
    "url": "https://costaraslaw.com/who-is-nicholas-costaras/"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Costaras Law",
    "logo": {
      "@type": "ImageObject",
      "url": "https://assets.cdn.filesafe.space/7ddkjb0m1qKwq9PPcv33/media/68c4ce722ed9a51872aa9465.png"
    }
  },
  "datePublished": "[YYYY-MM-DD]",
  "dateModified": "[YYYY-MM-DD]",
  "mainEntityOfPage": "https://costaraslaw.com/[POST-SLUG]/",
  "description": "[META DESCRIPTION]"
}
</script>
```

---

## Installation Checklist

- [ ] Install Rank Math SEO plugin (or Schema Pro) on WordPress
- [ ] Add Homepage schema (Section 1)
- [ ] Add Attorney schema to `/who-is-nicholas-costaras/` (Section 2)
- [ ] Add FAQ schema to `/estateplanning/` (Section 3)
- [ ] Add FAQ schema to `/business-formation/` (Section 4)
- [ ] Add FAQ schema to `/business-contracts/` (Section 5)
- [ ] Add LocalBusiness schema to all 5 location pages (Section 6)
- [ ] Add Article schema to blog posts (Section 7 — can be automated with Rank Math)
- [ ] Validate all schema at https://validator.schema.org/ or Google's Rich Results Test
- [ ] Add FAQ schemas for remaining service pages (M&A, Wills, Transactions, Contract Negotiation, Asset Purchase, Advanced Trust, Dynasty Trusts)
