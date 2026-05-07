# GoHighLevel — Service-Specific Pipeline Configurations

> **Purpose:** Step-by-step pipeline setup for each Costaras Law practice area. Each pipeline mirrors the actual client journey — from initial inquiry through delivery — with automation triggers, color coding, and exit stages.
>
> **Where:** GHL → Opportunities → Pipelines → Create Pipeline
>
> **Replaces:** The single generic "Client Intake" pipeline from `02_GHL_Setup_and_Automation_Guide.md`. Use these service-specific pipelines instead for more granular tracking, accurate reporting, and service-tailored automations.

---

## How to Build Each Pipeline in GHL

1. Go to **Opportunities → Pipelines**
2. Click **+ Create Pipeline**
3. Name the pipeline exactly as shown below
4. Add each stage in order — click **+ Add Stage**, enter the name and select the color
5. After all stages are created, configure automations per the trigger notes

---

## Pipeline 1: Estate Planning

**Pipeline Name:** `Estate Planning`

| # | Stage Name | Color | Description | Automation / Notes |
|---|-----------|-------|-------------|-------------------|
| 1 | 📞 Intro Call | Blue | Lead booked or completed a free 15-min intro call | **Auto-create** opportunity when calendar event is booked (Calendar: "Free 15-Minute Intro Call" + Tag: `Service: Estate Planning`) |
| 2 | 🔁 Follow-Ups | Light Blue | Post-intro nurture — answering questions, building trust | Manual move. Trigger follow-up email/SMS sequence (Workflow 5 from main guide) |
| 3 | 📅 Consultation with Nicholas | Orange | Full paid or extended consultation with Nicholas Costaras | Manual move. Send calendar invite for 30–60 min deep-dive call |
| 4 | 📋 Intake Form Sent | Yellow | Client intake questionnaire sent for estate planning | Manual move. **Trigger:** Auto-send intake form link via email + SMS |
| 5 | ✅ Completed Intake Form | Light Green | Client returned the completed intake form | **Auto-move** when form is submitted (use GHL form submission trigger) |
| 6 | 📄 Proposal Sent | Purple | Estate plan proposal / scope of work sent to client | Manual move. Log proposal details in opportunity notes |
| 7 | 💰 Invoice Sent | Magenta | Flat-fee invoice sent for the engagement | Manual move. **Trigger:** Auto-send invoice email with payment link |
| 8 | ✅ Payment Received | Dark Green | Client paid — engagement officially begins | **Auto-move** when payment is received (GHL Payments integration) |
| 9 | ⚙️ Working | Teal | Documents being drafted — wills, trusts, POA, healthcare directives | Manual move. Internal stage for active work tracking |
| 10 | 📦 Delivered | Navy | Final signed documents delivered to client | Manual move. **Trigger:** Send delivery confirmation email + review request (Workflow 6) |
| 11 | 🏆 Won | Green | Engagement complete — matter closed successfully | Manual move from Delivered. **Trigger:** Google Review Request workflow |
| 12 | 🔀 Referred Out | Gray | Client referred to another attorney or specialist | Manual move. Log referral details in notes (who, why, date). **Trigger:** Send referral confirmation email to client |
| 13 | ❌ Lost / Disqualified | Red | Client did not proceed — unresponsive, not a fit, or declined | Manual move. **Trigger:** Add to long-term nurture drip (monthly newsletter) |

### Stage-Specific Notes — Estate Planning

- **Intake Form** should collect: full legal names, DOB, marital status, number of children/dependents, real estate owned, financial accounts, life insurance policies, existing estate documents, executor/trustee preferences, healthcare directive wishes, guardianship preferences
- **Proposal** should outline: recommended documents (will, revocable trust, irrevocable trust, POA, healthcare directive), flat-fee quote, estimated timeline
- **Delivered** milestone: schedule a signing ceremony appointment, then file/deliver original documents

---

## Pipeline 2: Business Contract

**Pipeline Name:** `Business Contract`

| # | Stage Name | Color | Description | Automation / Notes |
|---|-----------|-------|-------------|-------------------|
| 1 | 📞 Intro Call | Blue | Lead booked or completed a free 15-min intro call | **Auto-create** opportunity when calendar event is booked + Tag: `Service: Contract Review` |
| 2 | 🔁 Follow-Ups | Light Blue | Post-intro follow-up to understand contract needs | Manual move. Trigger service-specific follow-up sequence |
| 3 | 📅 Consultation with Nicholas | Orange | Deep-dive review call to discuss contract scope and terms | Manual move. Send calendar invite for consultation |
| 4 | 📋 Intake Form Sent | Yellow | Contract intake form + document upload request sent | Manual move. **Trigger:** Auto-send intake form link |
| 5 | ✅ Completed Intake Form | Light Green | Client returned intake form + uploaded contracts for review | **Auto-move** on form submission |
| 6 | 🔍 Contract Under Review | Cyan | Nicholas reviewing contract — redlines and recommendations in progress | Manual move. Internal tracking stage |
| 7 | 📄 Proposal Sent | Purple | Scope of work + flat-fee quote sent (review, drafting, or negotiation) | Manual move |
| 8 | 💰 Invoice Sent | Magenta | Flat-fee invoice sent | Manual move. **Trigger:** Auto-send invoice email |
| 9 | ✅ Payment Received | Dark Green | Payment confirmed — work officially begins | **Auto-move** on payment received |
| 10 | ⚙️ Working | Teal | Drafting, redlining, or negotiating contract terms | Manual move |
| 11 | 📦 Delivered | Navy | Final executed contract delivered to client | Manual move. **Trigger:** Delivery confirmation email |
| 12 | 🏆 Won | Green | Engagement complete | Manual move. **Trigger:** Google Review Request |
| 13 | 🔀 Referred Out | Gray | Referred to specialist (litigation, IP, employment law, etc.) | Manual move. Log referral details |
| 14 | ❌ Lost / Disqualified | Red | Did not proceed | Manual move. Add to nurture drip |

### Stage-Specific Notes — Business Contract

- **Intake Form** should collect: type of contract (vendor, partnership, employment, NDA, licensing, SaaS, lease), parties involved, key terms, deadline, existing contract (upload), specific concerns
- **Contract Under Review** is unique to this pipeline — allows Nicholas to track review progress before sending a formal proposal
- Common contract types to tag: `Contract: Vendor Agreement`, `Contract: Partnership`, `Contract: NDA`, `Contract: Employment`, `Contract: Operating Agreement`

---

## Pipeline 3: Mergers & Acquisitions (M&A)

**Pipeline Name:** `Mergers & Acquisitions`

| # | Stage Name | Color | Description | Automation / Notes |
|---|-----------|-------|-------------|-------------------|
| 1 | 📞 Intro Call | Blue | Initial discovery call — buying, selling, or merging | **Auto-create** opportunity + Tag: `Service: M&A` |
| 2 | 🔁 Follow-Ups | Light Blue | Post-call nurture and trust-building | Manual move. Trigger M&A-specific nurture emails |
| 3 | 📅 Consultation with Nicholas | Orange | Strategic consultation — valuation, structure, deal terms | Manual move |
| 4 | 📋 Intake Form Sent | Yellow | M&A intake questionnaire sent (business details, financials, deal structure) | Manual move. **Trigger:** Auto-send intake form |
| 5 | ✅ Completed Intake Form | Light Green | Client returned full intake + supporting documents | **Auto-move** on form submission |
| 6 | 🔎 Due Diligence | Cyan | Reviewing financials, contracts, liabilities, IP, employee agreements | Manual move. Long-stage — may take weeks |
| 7 | 📄 Proposal Sent | Purple | Engagement letter + flat-fee or phased-fee quote sent | Manual move |
| 8 | 💰 Invoice Sent | Magenta | Invoice for initial phase or full engagement | Manual move |
| 9 | ✅ Payment Received | Dark Green | Payment confirmed | **Auto-move** on payment |
| 10 | ⚙️ Working — LOI / Term Sheet | Teal | Drafting or reviewing Letter of Intent / Term Sheet | Manual move |
| 11 | ⚙️ Working — Purchase Agreement | Dark Teal | Drafting or negotiating the definitive Purchase Agreement | Manual move |
| 12 | 📋 Closing Preparation | Brown | Pre-closing checklist — board resolutions, stock transfers, escrow, regulatory | Manual move |
| 13 | 📦 Closed — Deal Complete | Navy | Transaction closed — all documents executed and delivered | Manual move. **Trigger:** Delivery confirmation + review request |
| 14 | 🏆 Won | Green | Matter fully complete, final billing settled | Manual move. **Trigger:** Google Review Request |
| 15 | 🔀 Referred Out | Gray | Referred to M&A specialist, investment banker, CPA, or litigation counsel | Manual move. Log referral details |
| 16 | ❌ Lost / Disqualified | Red | Deal fell through, client not a fit, or did not proceed | Manual move. Add to nurture drip |

### Stage-Specific Notes — M&A

- **Intake Form** should collect: buyer or seller, business type, industry, revenue/EBITDA, number of employees, reason for sale/acquisition, timeline, existing LOI (upload), financing details, known liabilities
- **Due Diligence** is a heavyweight stage — consider adding internal task checklists or linking to a due diligence tracker spreadsheet
- **Two "Working" stages** reflect the natural M&A progression: LOI first, then Purchase Agreement
- **Closing Preparation** covers: stock/asset transfer docs, board resolutions, third-party consents, escrow instructions, regulatory filings
- Tag sub-types: `M&A: Buy-Side`, `M&A: Sell-Side`, `M&A: Merger`, `M&A: Stock Transfer`

---

## Pipeline 4: Business Formation

**Pipeline Name:** `Business Formation`

| # | Stage Name | Color | Description | Automation / Notes |
|---|-----------|-------|-------------|-------------------|
| 1 | 📞 Intro Call | Blue | Free intro call — entity type, goals, and structure discussion | **Auto-create** opportunity + Tag: `Service: Business Formation` |
| 2 | 🔁 Follow-Ups | Light Blue | Follow-up to clarify entity needs, ownership, and timeline | Manual move |
| 3 | 📅 Consultation with Nicholas | Orange | Strategy session — LLC vs. S-Corp vs. C-Corp vs. LP, tax implications, operating agreements | Manual move |
| 4 | 📋 Intake Form Sent | Yellow | Formation intake form sent — entity details, members/owners, registered agent | Manual move. **Trigger:** Auto-send intake form |
| 5 | ✅ Completed Intake Form | Light Green | Client returned completed formation questionnaire | **Auto-move** on form submission |
| 6 | 📄 Proposal Sent | Purple | Flat-fee quote for formation package (filing + operating agreement + EIN) | Manual move |
| 7 | 💰 Invoice Sent | Magenta | Invoice sent for formation fee | Manual move. **Trigger:** Auto-send invoice email |
| 8 | ✅ Payment Received | Dark Green | Payment confirmed — formation process begins | **Auto-move** on payment |
| 9 | ⚙️ Working — Entity Filing | Teal | Articles of Organization / Incorporation filed with Ohio SOS | Manual move |
| 10 | ⚙️ Working — Governing Docs | Dark Teal | Drafting Operating Agreement, Bylaws, Member/Shareholder Agreement | Manual move |
| 11 | 📦 Delivered | Navy | Entity formed — all documents delivered (Articles, OA, EIN confirmation, compliance calendar) | Manual move. **Trigger:** Delivery confirmation email |
| 12 | 🏆 Won | Green | Formation complete — matter closed | Manual move. **Trigger:** Google Review Request |
| 13 | 🔀 Referred Out | Gray | Referred to CPA (tax elections), insurance agent, or compliance specialist | Manual move. Log referral details |
| 14 | ❌ Lost / Disqualified | Red | Did not proceed | Manual move. Add to nurture drip |

### Stage-Specific Notes — Business Formation

- **Intake Form** should collect: proposed business name (3 options), entity type preference, members/shareholders (names, addresses, ownership %), registered agent preference, business purpose, initial capital contributions, fiscal year
- **Two "Working" stages** separate the filing from the governing documents — entity may be approved by SOS before the Operating Agreement is finalized
- **Delivered** package should include: filed Articles of Organization/Incorporation, Operating Agreement or Bylaws, EIN confirmation letter, annual compliance calendar, registered agent confirmation
- Tag sub-types: `Formation: LLC`, `Formation: S-Corp`, `Formation: C-Corp`, `Formation: LP`, `Formation: Nonprofit`

---

## Pipeline 5: Real Estate

**Pipeline Name:** `Real Estate`

| # | Stage Name | Color | Description | Automation / Notes |
|---|-----------|-------|-------------|-------------------|
| 1 | 📞 Intro Call | Blue | Free intro call — purchase, sale, or lease discussion | **Auto-create** opportunity + Tag: `Service: Real Estate` |
| 2 | 🔁 Follow-Ups | Light Blue | Post-intro follow-up — gather property details and timeline | Manual move |
| 3 | 📅 Consultation with Nicholas | Orange | Full consultation — review terms, title concerns, due diligence needs | Manual move |
| 4 | 📋 Intake Form Sent | Yellow | Real estate intake form + document upload request sent | Manual move. **Trigger:** Auto-send intake form |
| 5 | ✅ Completed Intake Form | Light Green | Client returned intake form + uploaded purchase agreement or listing docs | **Auto-move** on form submission |
| 6 | 🔍 Document Review | Cyan | Reviewing purchase agreement, lease, title report, survey, or HOA docs | Manual move |
| 7 | 📄 Proposal Sent | Purple | Flat-fee quote sent for transaction support | Manual move |
| 8 | 💰 Invoice Sent | Magenta | Invoice sent | Manual move. **Trigger:** Auto-send invoice email |
| 9 | ✅ Payment Received | Dark Green | Payment confirmed — legal representation begins | **Auto-move** on payment |
| 10 | ⚙️ Working — Negotiations | Teal | Negotiating terms, contingencies, repairs, credits | Manual move |
| 11 | ⚙️ Working — Closing Prep | Dark Teal | Title review, lien search, closing document prep, escrow coordination | Manual move |
| 12 | 📦 Closing Complete | Navy | Transaction closed — deed recorded, funds disbursed | Manual move. **Trigger:** Delivery confirmation email |
| 13 | 🏆 Won | Green | Matter complete — all deliverables confirmed | Manual move. **Trigger:** Google Review Request |
| 14 | 🔀 Referred Out | Gray | Referred to title company, real estate agent, mortgage broker, or commercial RE attorney | Manual move. Log referral details |
| 15 | ❌ Lost / Disqualified | Red | Deal fell through or client did not proceed | Manual move. Add to nurture drip |

### Stage-Specific Notes — Real Estate

- **Intake Form** should collect: transaction type (purchase, sale, lease, refinance), property address, purchase price, financing type (cash, conventional, FHA, VA), closing date, agent name/contact, title company, existing liens or encumbrances, HOA (Y/N)
- **Document Review** covers: purchase agreement, title commitment, survey, HOA rules, lease terms, environmental reports
- **Two "Working" stages** reflect the natural RE transaction flow: negotiations first, then closing preparation
- Tag sub-types: `RE: Residential Purchase`, `RE: Residential Sale`, `RE: Commercial Purchase`, `RE: Commercial Sale`, `RE: Lease`, `RE: Refinance`

---

## Universal Exit Stages — Applied to All Pipelines

Every pipeline includes these two exit stages. Here's how to use them consistently:

### 🔀 Referred Out
- **When:** Client needs a service outside Costaras Law's scope (litigation, immigration, criminal, family law, tax controversy, etc.)
- **Required notes:** Who they were referred to, why, and the date
- **Automation trigger:** Send the client a referral confirmation email:

```
Subject: Your referral from Costaras Law

{{contact.first_name}},

Based on your specific situation, the best path forward 
is working with an attorney who specializes in [area].

The recommended contact:

[Referral Attorney Name]
[Firm Name]
[Phone] | [Email]

They've been briefed on the general nature of your 
inquiry. Mention that Costaras Law referred you.

If anything changes or another legal need comes up, 
the door is always open:
https://costaraslaw.com/schedule-consultation

Costaras Law
```

- **Tag:** Add `Referred Out` + `Referred To: [Attorney/Firm Name]`

### ❌ Lost / Disqualified
- **When:** Client is unresponsive after follow-ups, not a fit (conflict of interest, out of jurisdiction, wrong practice area), or declined to proceed
- **Required notes:** Reason for loss (dropdown or free text)
- **Automation trigger:** Add to long-term monthly newsletter / nurture list
- **Tag:** Add `Lost` + reason tag (`Lost: Unresponsive`, `Lost: Budget`, `Lost: Not a Fit`, `Lost: Went Elsewhere`)

---

## Automation Triggers Summary — All Pipelines

These automations should be configured in **Automations → Workflows** and linked to the corresponding pipeline stages:

| Trigger | Automation | Pipeline(s) |
|---------|-----------|-------------|
| Calendar booked + service tag | Auto-create opportunity at "Intro Call" stage | All 5 |
| Intake form submitted | Auto-move from "Intake Form Sent" → "Completed Intake Form" | All 5 |
| Payment received (GHL Payments) | Auto-move from "Invoice Sent" → "Payment Received" | All 5 |
| Moved to "Delivered" or "Closing Complete" | Trigger delivery confirmation email | All 5 |
| Moved to "Won" | Trigger Google Review Request (Workflow 6) | All 5 |
| Moved to "Referred Out" | Send referral confirmation email | All 5 |
| Moved to "Lost / Disqualified" | Add to monthly newsletter list | All 5 |
| Stale in "Follow-Ups" > 7 days | Internal alert to Nicholas | All 5 |
| Stale in any "Working" stage > 14 days | Internal reminder notification | All 5 |

---

## Tagging System — Updated for Service Pipelines

Add these tags in **Settings → Tags** to supplement the tags from `02_GHL_Setup_and_Automation_Guide.md`:

### Pipeline Stage Tags (Auto-Applied by Workflow)
- `Stage: Intro Call`
- `Stage: Follow-Up`
- `Stage: Consultation`
- `Stage: Intake Pending`
- `Stage: Intake Complete`
- `Stage: Proposal Sent`
- `Stage: Invoice Sent`
- `Stage: Payment Received`
- `Stage: In Progress`
- `Stage: Delivered`
- `Stage: Won`
- `Stage: Referred Out`
- `Stage: Lost`

### Service Sub-Type Tags
- `Estate: Will Only`
- `Estate: Trust Package`
- `Estate: Advanced Trust`
- `Estate: Trust Amendment`
- `Contract: Vendor Agreement`
- `Contract: Partnership`
- `Contract: NDA`
- `Contract: Employment`
- `Contract: Operating Agreement`
- `M&A: Buy-Side`
- `M&A: Sell-Side`
- `M&A: Merger`
- `M&A: Stock Transfer`
- `Formation: LLC`
- `Formation: S-Corp`
- `Formation: C-Corp`
- `Formation: LP`
- `Formation: Nonprofit`
- `RE: Residential Purchase`
- `RE: Residential Sale`
- `RE: Commercial Purchase`
- `RE: Commercial Sale`
- `RE: Lease`
- `RE: Refinance`

### Referral Tags
- `Referred Out`
- `Referred To: [Name]` (create as needed)
- `Referral Source: [Name]` (for inbound referrals)

### Loss Reason Tags
- `Lost: Unresponsive`
- `Lost: Budget`
- `Lost: Not a Fit`
- `Lost: Went Elsewhere`
- `Lost: Timing`
- `Lost: Conflict of Interest`

---

## GHL Dashboard Views — Recommended

Set up these saved views in **Opportunities** for quick pipeline monitoring:

| View Name | Filter |
|-----------|--------|
| All Active Matters | All pipelines → Exclude "Won," "Lost," "Referred Out" |
| Awaiting Payment | All pipelines → Stage = "Invoice Sent" |
| Stale Leads | All pipelines → Stage = "Follow-Ups" + last activity > 7 days |
| This Week's Deliveries | All pipelines → Stage = "Delivered" or "Closing Complete" + date = this week |
| Referred Out — Log | All pipelines → Stage = "Referred Out" |
| Revenue Pipeline | All pipelines → Stages "Proposal Sent" through "Payment Received" |

---

## Implementation Checklist

- [ ] Create Pipeline 1: **Estate Planning** (13 stages)
- [ ] Create Pipeline 2: **Business Contract** (14 stages)
- [ ] Create Pipeline 3: **Mergers & Acquisitions** (16 stages)
- [ ] Create Pipeline 4: **Business Formation** (14 stages)
- [ ] Create Pipeline 5: **Real Estate** (15 stages)
- [ ] Add all service sub-type tags in Settings → Tags
- [ ] Add all loss reason tags in Settings → Tags
- [ ] Add referral tags in Settings → Tags
- [ ] Configure auto-create opportunity workflows (5 — one per calendar + service tag combo)
- [ ] Configure intake form auto-move workflows (5)
- [ ] Configure payment auto-move workflows (5)
- [ ] Configure "Won" → Google Review trigger for all pipelines
- [ ] Configure "Referred Out" → referral confirmation email
- [ ] Configure stale-lead alerts (7-day Follow-Up, 14-day Working)
- [ ] Create referral confirmation email template
- [ ] Set up Dashboard saved views
- [ ] Test end-to-end: create a test contact, move through each pipeline, verify automations fire

> **Estimated setup time:** 2–3 hours for all 5 pipelines + automations. Start with Estate Planning (the most common service), verify it works end-to-end, then replicate the pattern for the remaining four.
