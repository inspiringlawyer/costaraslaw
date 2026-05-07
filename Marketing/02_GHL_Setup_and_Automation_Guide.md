# GoHighLevel (GHL) Complete Setup & Automation Guide — Costaras Law

> **Purpose:** Step-by-step setup instructions for GoHighLevel as the firm's lead capture, CRM, and marketing automation platform. Includes pipeline configuration, all 6 automation workflows with exact SMS/email copy, and funnel specifications.

---

## Step 1: Account Setup

### 1.1 — Sign Up
1. Go to [gohighlevel.com](https://www.gohighlevel.com)
2. Choose the **Starter Plan ($97/month)** — includes CRM, pipeline, calendar, funnels, workflows, and email/SMS
3. Complete registration with `info@costaraslaw.com`

### 1.2 — Import Legal Snapshot
1. Go to **Settings → Snapshots → Browse Marketplace**
2. Search for "Law Firm" or "Legal" templates
3. Import a legal snapshot — this pre-loads pipeline stages, sample workflows, and page templates
4. After import, customize everything to match Costaras Law branding below

### 1.3 — Brand Configuration
1. **Settings → Business Info:**
   - Business Name: `Costaras Law`
   - Email: `info@costaraslaw.com`
   - Website: `https://costaraslaw.com`
   - Address: [Firm Address], Parma, OH
2. **Settings → Domain:**
   - Add custom subdomain: `go.costaraslaw.com` (for funnels and landing pages)
   - Follow DNS instructions to point subdomain to GHL
3. **Settings → Email Services:**
   - Set up dedicated sending domain for deliverability
   - Verify domain with DKIM/SPF records

### 1.4 — Calendar Setup
1. Go to **Calendars → Create Calendar**
2. Name: `Free 15-Minute Intro Call`
3. Duration: 15 minutes
4. Availability: Set Nicholas's available time slots
5. Buffer: 15 minutes between appointments
6. Booking link: `go.costaraslaw.com/schedule`
7. Meeting type: Choose Zoom, Google Meet, or Phone
8. Confirmation page: Redirect to thank-you page

---

## Step 2: Pipeline Configuration

### Create Pipeline: "Client Intake"

Go to **Opportunities → Pipelines → Create Pipeline**

| Stage | Name | Color | Automation Trigger |
|-------|------|-------|-------------------|
| 1 | 🔵 New Lead | Blue | Auto-add on form submission |
| 2 | 📞 Contacted | Light Blue | Manual move after first contact |
| 3 | 📋 Intake Started | Yellow | Manual move when intake form sent |
| 4 | 📅 Consultation Booked | Orange | Auto-move when calendar event created |
| 5 | ✅ Consultation Completed | Green | Manual move after call |
| 6 | 📄 Quote Sent | Purple | Manual move when flat-fee quote sent |
| 7 | ✍️ Retainer Signed | Dark Green | Manual move when signed |
| 8 | 🟢 Active Matter | Teal | Manual move |
| 9 | 🏁 Closed — Won | Green | Manual move on completion |
| 10 | ❌ Closed — Lost | Red | Manual move |

### Tagging System

Set up these tags in **Settings → Tags:**

**Source Tags:**
- `Source: Website Form`
- `Source: GHL Funnel`
- `Source: Google`
- `Source: LinkedIn`
- `Source: Referral`
- `Source: Webinar`

**Service Tags:**
- `Service: Estate Planning`
- `Service: Business Formation`
- `Service: Contract Review`
- `Service: M&A`
- `Service: Real Estate`

**Status Tags:**
- `Lead: Hot`
- `Lead: Warm`
- `Lead: Cold`
- `Lead: Nurture`
- `Missed Call`
- `No Show`

---

## Step 3: Automation Workflows

### Workflow 1: Instant Lead Response (Speed-to-Lead)

**Go to:** Automations → Create Workflow → Start from Scratch

**Trigger:** Form Submitted (any GHL funnel form)

```
STEP 1: Wait — 0 seconds

STEP 2: Send SMS
━━━━━━━━━━━━━━━━━━━━
Thanks for reaching out to Costaras Law, {{contact.first_name}}.

Your free guide is on its way to your inbox now.

Have a quick question? Reply to this message directly.

Or book a free 15-minute intro call here:
https://go.costaraslaw.com/schedule

— Costaras Law
━━━━━━━━━━━━━━━━━━━━

STEP 3: Send Email
━━━━━━━━━━━━━━━━━━━━
Subject: Your free guide from Costaras Law
From: Costaras Law <info@costaraslaw.com>

Body:
{{contact.first_name}},

Here is the guide you requested — [LEAD MAGNET NAME]:

[DOWNLOAD LINK / ATTACHMENT]

This guide covers the key considerations 
for [service area] in Ohio. If any of it raises 
a question or confirms something you've been 
thinking about, a quick conversation is the 
next step.

Book a free 15-minute intro call:
https://costaraslaw.com/schedule-consultation

No pressure, no jargon — just a clear look 
at where things stand.

Costaras Law
Greater Cleveland, Ohio
info@costaraslaw.com
━━━━━━━━━━━━━━━━━━━━

STEP 4: Wait — 5 minutes

STEP 5: Internal Notification (Email + SMS to Nicholas)
━━━━━━━━━━━━━━━━━━━━
NEW LEAD — {{contact.first_name}} {{contact.last_name}}
Phone: {{contact.phone}}
Email: {{contact.email}}
Source: {{contact.source}}
Service Interest: {{contact.tags}}
━━━━━━━━━━━━━━━━━━━━

STEP 6: Add Tag → "Source: GHL Funnel" + [Service Tag]

STEP 7: Create/Update Opportunity → Pipeline "Client Intake" → Stage "New Lead"
```

---

### Workflow 2: Missed Call Text-Back

**Trigger:** Call Status = Missed / Voicemail

```
STEP 1: Wait — 1 minute

STEP 2: Send SMS
━━━━━━━━━━━━━━━━━━━━
Sorry that call was missed — this is 
Costaras Law.

How can we help? Reply here, or pick a 
time for a quick call:
https://go.costaraslaw.com/schedule

━━━━━━━━━━━━━━━━━━━━

STEP 3: Add Tag → "Missed Call"

STEP 4: Wait — 4 hours

STEP 5: If/Else — Check if contact replied
  → IF replied: End workflow
  → IF no reply: Continue

STEP 6: Send SMS
━━━━━━━━━━━━━━━━━━━━
Just following up on the missed call 
earlier. If you have a legal question 
about a contract, business matter, or 
estate plan — a free 15-minute intro 
call is the easiest way to get clarity:

https://go.costaraslaw.com/schedule

— Costaras Law
━━━━━━━━━━━━━━━━━━━━
```

---

### Workflow 3: Appointment Reminder Sequence

**Trigger:** Appointment Created (Calendar: "Free 15-Minute Intro Call")

```
STEP 1: Send Email (Immediately)
━━━━━━━━━━━━━━━━━━━━
Subject: Your consultation with Costaras Law is confirmed

{{contact.first_name}},

Your free intro call has been scheduled for:

📅 {{appointment.date}}
🕐 {{appointment.time}}
📍 {{appointment.location}}

Here's what to expect:
• A focused conversation about your 
  specific situation
• Clear answers — no legal jargon
• Practical next steps, if there are any

No preparation is required. If you'd like 
to bring any documents for reference, 
that's helpful but not necessary.

Need to reschedule? Use this link:
{{appointment.reschedule_link}}

Looking forward to the conversation.

Costaras Law
━━━━━━━━━━━━━━━━━━━━

STEP 2: Send SMS (Immediately)
━━━━━━━━━━━━━━━━━━━━
Your intro call with Costaras Law is 
confirmed for {{appointment.date}} at 
{{appointment.time}}. 

Need to reschedule? 
{{appointment.reschedule_link}}
━━━━━━━━━━━━━━━━━━━━

STEP 3: Wait — Until 24 hours before appointment

STEP 4: Send Email
━━━━━━━━━━━━━━━━━━━━
Subject: Tomorrow: Your call with Costaras Law

{{contact.first_name}},

Quick reminder — your free intro call 
is tomorrow:

📅 {{appointment.date}}
🕐 {{appointment.time}}

A few things that may be helpful to 
have on hand (optional):
• Any contracts or agreements in question
• A list of assets for estate planning 
  discussions
• The name of your current entity (if 
  applicable)

See you tomorrow.

Costaras Law
━━━━━━━━━━━━━━━━━━━━

STEP 5: Wait — Until 1 hour before appointment

STEP 6: Send SMS
━━━━━━━━━━━━━━━━━━━━
Your call with Costaras Law is in 
1 hour. Here's your meeting link:
{{appointment.meeting_link}}

See you soon.
━━━━━━━━━━━━━━━━━━━━

STEP 7: Wait — Until 15 minutes before appointment

STEP 8: Send SMS
━━━━━━━━━━━━━━━━━━━━
Starting in 15 minutes — 
{{appointment.meeting_link}}
━━━━━━━━━━━━━━━━━━━━

STEP 9: Update Opportunity → Stage: "Consultation Booked"
```

---

### Workflow 4: No-Show Re-Engagement

**Trigger:** Appointment Status = No Show

```
STEP 1: Wait — 30 minutes

STEP 2: Send SMS
━━━━━━━━━━━━━━━━━━━━
{{contact.first_name}}, it looks like 
we missed each other today. No worries 
— things come up.

Here's a link to reschedule whenever 
it's convenient:
https://go.costaraslaw.com/schedule
━━━━━━━━━━━━━━━━━━━━

STEP 3: Add Tag → "No Show"

STEP 4: Wait — 24 hours

STEP 5: Send Email
━━━━━━━━━━━━━━━━━━━━
Subject: Your intro call — easy to reschedule

{{contact.first_name}},

Yesterday's call didn't happen, and 
that's completely fine. The calendar 
is open whenever timing works better.

Here's what one recent client said 
after their intro call:

"Attorney Costaras made the process 
simple, easy, and straightforward. 
If you need to get your estate plan 
in order, you'll love having him 
on your side." — Jan C.

Pick a new time here:
https://costaraslaw.com/schedule-consultation

Costaras Law
━━━━━━━━━━━━━━━━━━━━

STEP 6: Wait — 3 days

STEP 7: Send SMS
━━━━━━━━━━━━━━━━━━━━
{{contact.first_name}} — still thinking 
about getting this handled?

Your free intro call is still available:
https://go.costaraslaw.com/schedule

No pressure — just clarity on where 
things stand.
━━━━━━━━━━━━━━━━━━━━

STEP 8: Wait — 7 days → If no booking, end workflow
```

---

### Workflow 5: Post-Consultation Nurture (Not Yet Ready)

**Trigger:** Opportunity Stage = "Consultation Completed" AND no move to "Quote Sent" within 48 hours

```
STEP 1: Add Tag → "Lead: Warm" + "Lead: Nurture"

STEP 2: Wait — 3 days

STEP 3: Send Email #1 — Educational Value
━━━━━━━━━━━━━━━━━━━━
Subject: One thing most [business owners / families] 
overlook about [service area]

{{contact.first_name}},

After our conversation, one thing stood 
out — and it's something most 
[business owners / families] in Ohio 
don't realize until it's too late:

[Insert 3-4 sentence educational insight 
relevant to their service interest — e.g., 
"A revocable living trust does NOT protect 
your assets from a lawsuit. Many Ohio 
business owners assume it does. True 
asset protection requires a different 
legal structure entirely."]

If this raises a question, reply to 
this email directly or book a follow-up 
call:
https://costaraslaw.com/schedule-consultation

Costaras Law
━━━━━━━━━━━━━━━━━━━━

STEP 4: Wait — 7 days

STEP 5: Send Email #2 — Common Mistakes
━━━━━━━━━━━━━━━━━━━━
Subject: 3 mistakes [business owners / families] 
make with [service area] in Ohio

{{contact.first_name}},

Here are three of the most common 
mistakes seen in [service area]:

1. [Mistake 1 — 1 sentence]
2. [Mistake 2 — 1 sentence]
3. [Mistake 3 — 1 sentence]

Each one is avoidable with the right 
structure in place. If any of these 
hit close to home, a quick follow-up 
conversation is the easiest next step:

https://costaraslaw.com/schedule-consultation

Costaras Law
━━━━━━━━━━━━━━━━━━━━

STEP 6: Wait — 7 days

STEP 7: Send Email #3 — Social Proof
━━━━━━━━━━━━━━━━━━━━
Subject: What Cleveland [business owners / 
families] are saying

{{contact.first_name}},

"Mr. Costaras is a pleasure to work 
with. He is patient, highly 
knowledgeable, and an expert at 
what he does. He helped me prepare 
my documents quickly and efficiently. 
Anticipate exceptional service."
— Amanda M.

If you're still considering next steps, 
the firm is here when timing is right:

https://costaraslaw.com/schedule-consultation

Costaras Law
━━━━━━━━━━━━━━━━━━━━

STEP 8: Wait — 14 days

STEP 9: Send Email #4 — Final Soft Touch
━━━━━━━━━━━━━━━━━━━━
Subject: Still on your mind?

{{contact.first_name}},

Some legal matters sit on the back 
burner for months — then suddenly 
become urgent. If [estate planning / 
business formation / contract review] 
is still something you're thinking 
about, the conversation is always free:

https://costaraslaw.com/schedule-consultation

No rush. Just don't let it become 
an emergency.

Costaras Law
━━━━━━━━━━━━━━━━━━━━

STEP 10: Wait — 30 days → Move to long-term monthly newsletter list
```

---

### Workflow 6: Google Review Request

**Trigger:** Opportunity Stage = "Closed — Won"

```
STEP 1: Wait — 3 days

STEP 2: Send SMS
━━━━━━━━━━━━━━━━━━━━
{{contact.first_name}}, it was a 
pleasure working together.

If the experience was positive, 
a quick Google review goes a long 
way in helping others find the 
same kind of help:

[GOOGLE REVIEW LINK]

Thank you — it means a lot.
— Costaras Law
━━━━━━━━━━━━━━━━━━━━

STEP 3: Wait — 5 days

STEP 4: If/Else — Check if review left
  → IF yes: Send thank-you SMS → End
  → IF no: Continue

STEP 5: Send Email
━━━━━━━━━━━━━━━━━━━━
Subject: A quick favor — 30 seconds

{{contact.first_name}},

If the experience working with 
Costaras Law met your expectations, 
a short Google review helps other 
business owners and families in 
Cleveland find reliable legal help:

👉 [GOOGLE REVIEW LINK]

Even one sentence makes a difference. 
Thank you for trusting us with 
your [matter type].

Costaras Law
━━━━━━━━━━━━━━━━━━━━
```

---

## Step 4: Conversation AI Chatbot

### Setup Instructions:
1. Go to **Settings → Conversation AI**
2. Enable the AI chatbot
3. **Training data** — paste the following knowledge base:

```
You are the virtual assistant for Costaras Law, a modern boutique law firm in Greater Cleveland, Ohio founded by Nicholas Costaras, Esq.

SERVICES: Estate planning, wills & trusts, business formation (LLC, S-Corp, C-Corp), contract review & negotiation, mergers & acquisitions, real estate transactions, succession planning, advanced trust planning, dynasty trusts.

PRICING: All work is handled on a flat-fee basis. No hourly billing. Unlimited revisions included.

DIFFERENTIATORS: Same-day response, flat-fee pricing, tech-enabled workflows, direct attorney access, unlimited document revisions, boutique personal service.

AREAS SERVED: Greater Cleveland, Parma, Lakewood, Akron, Columbus — Cuyahoga, Lorain, Medina, Summit, Portage, Geauga, and Lake counties.

BOOKING: Free 15-minute intro call available at costaraslaw.com/schedule-consultation

RULES:
- Never provide legal advice
- Always recommend booking a free consultation for specific legal questions
- Be helpful, professional, and concise
- Use a calm, confident tone
- Focus on the visitor's needs, not the firm
```

4. **Escalation rules:**
   - If visitor mentions "ready to hire," "need a lawyer now," "emergency" → immediately notify Nicholas via SMS
   - If visitor asks about pricing → provide flat-fee positioning, recommend booking a call for a specific quote
5. **Widget placement:** Add chat widget code to all pages of costaraslaw.com
6. **Operating hours:**
   - Business hours: Human + AI hybrid
   - After hours: AI only with auto-booking capability

---

## Step 5: GHL Funnel Landing Page Copy

See the separate document: `03_Lead_Magnet_and_Funnel_Copy.md`

---

## Quick Reference: GHL Variable Tokens

| Token | Description |
|-------|-------------|
| `{{contact.first_name}}` | Contact's first name |
| `{{contact.last_name}}` | Contact's last name |
| `{{contact.email}}` | Contact's email |
| `{{contact.phone}}` | Contact's phone |
| `{{contact.tags}}` | All contact tags |
| `{{contact.source}}` | Lead source |
| `{{appointment.date}}` | Appointment date |
| `{{appointment.time}}` | Appointment time |
| `{{appointment.meeting_link}}` | Virtual meeting link |
| `{{appointment.reschedule_link}}` | Reschedule link |
| `{{appointment.location}}` | Meeting location |
