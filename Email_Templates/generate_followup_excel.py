#!/usr/bin/env python3
"""Generate a formatted Excel workbook of consultation follow-up templates for GHL."""

import subprocess, sys

# Ensure openpyxl is available
try:
    import openpyxl
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "openpyxl"])
    import openpyxl

from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

wb = Workbook()

# ── Color palette ──
NAVY = "0D1F3C"
GOLD = "C9A84C"
WHITE = "FFFFFF"
LIGHT_BG = "F8F7F4"
BORDER_CLR = "DEDAD0"

# ── Reusable styles ──
header_font = Font(name="Arial", bold=True, size=11, color=WHITE)
header_fill = PatternFill(start_color=NAVY, end_color=NAVY, fill_type="solid")
gold_font = Font(name="Arial", bold=True, size=11, color=NAVY)
gold_fill = PatternFill(start_color=GOLD, end_color=GOLD, fill_type="solid")
body_font = Font(name="Arial", size=10, color="3A3A52")
bold_font = Font(name="Arial", size=10, color=NAVY, bold=True)
wrap = Alignment(wrap_text=True, vertical="top")
thin_border = Border(
    left=Side(style="thin", color=BORDER_CLR),
    right=Side(style="thin", color=BORDER_CLR),
    top=Side(style="thin", color=BORDER_CLR),
    bottom=Side(style="thin", color=BORDER_CLR),
)
alt_fill = PatternFill(start_color=LIGHT_BG, end_color=LIGHT_BG, fill_type="solid")

# ── Template data ──
# Each tuple: (service, subject, body, next_step_for_client, ghl_custom_field_value)
templates = [
    (
        "Business Contract Review",
        "Following Up — Business Contract Review / Costaras Law",
        (
            "Good afternoon {{contact.first_name}},\n\n"
            "Thank you for your time today; it was a pleasure speaking with you!\n\n"
            "Following up on our conversation, you're seeking legal assistance with reviewing a business contract related to {{custom_values.contract_type}}.\n\n"
            "You're welcome to send the agreement at your convenience, and our attorney Nicholas Costaras will complete an initial review and provide a flat-fee quote for the services.\n\n"
            "If there are any specific concerns or provisions you'd like us to focus on, feel free to note those when you send the document.\n\n"
            "We look forward to continuing the conversation with hopes to assist you with your business needs.\n\n"
            "Kindly,\n\n"
            "TyRhonda\nCostaras Law"
        ),
        "Send the agreement for initial review",
        "contract_review",
    ),
    (
        "LLC Formation",
        "Following Up — LLC Formation / Costaras Law",
        (
            "Good afternoon {{contact.first_name}},\n\n"
            "Thank you for your time today; it was a pleasure speaking with you!\n\n"
            "Following up on our conversation, you're seeking legal assistance with forming a new LLC to ensure your business is properly structured for liability protection from the start.\n\n"
            "Our attorney Nicholas Costaras will need a few details to get started — including your proposed business name, member/ownership structure, and the nature of the business. Feel free to send that information at your convenience, and he will provide a flat-fee quote for the formation services.\n\n"
            "If you have any questions about entity selection or whether an LLC is the right fit for your situation, we're happy to walk through that as well.\n\n"
            "We look forward to continuing the conversation with hopes to assist you with your business needs.\n\n"
            "Kindly,\n\n"
            "TyRhonda\nCostaras Law"
        ),
        "Send business name, structure, and nature of business",
        "llc_formation",
    ),
    (
        "Estate Planning",
        "Following Up — Estate Planning / Costaras Law",
        (
            "Good afternoon {{contact.first_name}},\n\n"
            "Thank you for your time today; it was a pleasure speaking with you!\n\n"
            "Following up on our conversation, you're seeking legal assistance with putting an estate plan in place to protect your family and ensure your wishes are clearly documented.\n\n"
            "Our attorney Nicholas Costaras will review your goals and family situation to recommend the right combination of documents — whether that includes a will, powers of attorney, healthcare directives, or other planning tools. He'll provide a flat-fee quote once he has a clearer picture of what your plan should include.\n\n"
            "If you have any existing documents you'd like us to review, feel free to send those at your convenience.\n\n"
            "We look forward to continuing the conversation with hopes to assist you with your estate planning needs.\n\n"
            "Kindly,\n\n"
            "TyRhonda\nCostaras Law"
        ),
        "Share goals and any existing documents",
        "estate_planning",
    ),
    (
        "Living Trust",
        "Following Up — Living Trust / Costaras Law",
        (
            "Good afternoon {{contact.first_name}},\n\n"
            "Thank you for your time today; it was a pleasure speaking with you!\n\n"
            "Following up on our conversation, you're seeking legal assistance with establishing a living trust to protect your assets, maintain privacy, and ensure a smoother transition for your beneficiaries.\n\n"
            "Our attorney Nicholas Costaras will review your assets and family structure to design a trust that fits your specific situation. He'll provide a flat-fee quote for the services once he has a clearer picture of what the trust should cover.\n\n"
            "If you have any existing estate planning documents — such as a current will or prior trust — feel free to send those at your convenience so we can factor them into the plan.\n\n"
            "We look forward to continuing the conversation with hopes to assist you with your trust planning needs.\n\n"
            "Kindly,\n\n"
            "TyRhonda\nCostaras Law"
        ),
        "Share asset/family details and any existing estate docs",
        "living_trust",
    ),
    (
        "Real Estate Transaction",
        "Following Up — Real Estate Transaction / Costaras Law",
        (
            "Good afternoon {{contact.first_name}},\n\n"
            "Thank you for your time today; it was a pleasure speaking with you!\n\n"
            "Following up on our conversation, you're seeking legal assistance with a real estate transaction related to {{custom_values.transaction_type}}.\n\n"
            "You're welcome to send the relevant documents — such as the purchase agreement, contract, or listing details — at your convenience, and our attorney Nicholas Costaras will complete an initial review and provide a flat-fee quote for the services.\n\n"
            "If there are any specific concerns related to the transaction — such as title issues, contingencies, or closing timelines — feel free to note those when you send the documents.\n\n"
            "We look forward to continuing the conversation with hopes to assist you with your real estate needs.\n\n"
            "Kindly,\n\n"
            "TyRhonda\nCostaras Law"
        ),
        "Send purchase agreement or relevant documents",
        "real_estate",
    ),
    (
        "Operating Agreement",
        "Following Up — Operating Agreement / Costaras Law",
        (
            "Good afternoon {{contact.first_name}},\n\n"
            "Thank you for your time today; it was a pleasure speaking with you!\n\n"
            "Following up on our conversation, you're seeking legal assistance with {{custom_values.oa_action}} an operating agreement for your LLC to clarify ownership structure, roles, decision-making, and exit provisions.\n\n"
            "If you have a current operating agreement or any notes on ownership percentages and member roles, feel free to send those at your convenience. Our attorney Nicholas Costaras will review the details and provide a flat-fee quote for the services.\n\n"
            "If there are any specific areas you'd like the agreement to address — such as profit distribution, dispute resolution, or member buyout terms — feel free to note those as well.\n\n"
            "We look forward to continuing the conversation with hopes to assist you with your business needs.\n\n"
            "Kindly,\n\n"
            "TyRhonda\nCostaras Law"
        ),
        "Send current OA or ownership/role details",
        "operating_agreement",
    ),
    (
        "Business Sale / Acquisition",
        "Following Up — Business Sale & Acquisition / Costaras Law",
        (
            "Good afternoon {{contact.first_name}},\n\n"
            "Thank you for your time today; it was a pleasure speaking with you!\n\n"
            "Following up on our conversation, you're seeking legal assistance with {{custom_values.deal_type}} a business and ensuring the transaction is properly structured and documented.\n\n"
            "You're welcome to send any relevant documents — such as the letter of intent, purchase agreement, or business financials — at your convenience, and our attorney Nicholas Costaras will complete an initial review and provide a flat-fee quote for the services.\n\n"
            "If there are specific areas of the deal you'd like us to focus on — such as asset allocation, liability allocation, non-compete terms, or closing conditions — feel free to note those when you send the documents.\n\n"
            "We look forward to continuing the conversation with hopes to assist you with your business needs.\n\n"
            "Kindly,\n\n"
            "TyRhonda\nCostaras Law"
        ),
        "Send LOI, purchase agreement, or financials",
        "business_sale_acquisition",
    ),
    (
        "Succession Planning",
        "Following Up — Succession Planning / Costaras Law",
        (
            "Good afternoon {{contact.first_name}},\n\n"
            "Thank you for your time today; it was a pleasure speaking with you!\n\n"
            "Following up on our conversation, you're seeking legal assistance with creating a succession plan to ensure a smooth transition of your business — whether to family members, partners, or a future buyer.\n\n"
            "Our attorney Nicholas Costaras will review your current business structure and ownership setup to recommend the right approach. He'll provide a flat-fee quote once he has a clearer picture of your goals and timeline.\n\n"
            "If you have any existing governance documents, operating agreements, or ownership records, feel free to send those at your convenience so we can factor them into the planning.\n\n"
            "We look forward to continuing the conversation with hopes to assist you with your business needs.\n\n"
            "Kindly,\n\n"
            "TyRhonda\nCostaras Law"
        ),
        "Send governance docs and ownership records",
        "succession_planning",
    ),
    (
        "Will (Standalone)",
        "Following Up — Will Preparation / Costaras Law",
        (
            "Good afternoon {{contact.first_name}},\n\n"
            "Thank you for your time today; it was a pleasure speaking with you!\n\n"
            "Following up on our conversation, you're seeking legal assistance with preparing a will to ensure your assets, property, and personal wishes are clearly documented and legally enforceable.\n\n"
            "Our attorney Nicholas Costaras will review your situation and provide a flat-fee quote for the services. To help him prepare, it would be helpful to have a general idea of your assets, any named beneficiaries, and whether you have minor children who may need guardianship provisions.\n\n"
            "If you have any existing documents — such as a prior will or trust — feel free to send those at your convenience.\n\n"
            "We look forward to continuing the conversation with hopes to assist you with your estate planning needs.\n\n"
            "Kindly,\n\n"
            "TyRhonda\nCostaras Law"
        ),
        "Share asset overview, beneficiaries, guardianship needs",
        "will_standalone",
    ),
    (
        "General Inquiry",
        "Following Up — Your Inquiry / Costaras Law",
        (
            "Good afternoon {{contact.first_name}},\n\n"
            "Thank you for your time today; it was a pleasure speaking with you!\n\n"
            "Following up on our conversation, you're exploring legal assistance with {{custom_values.inquiry_summary}}. Our attorney Nicholas Costaras would be happy to review the details and recommend the best path forward.\n\n"
            "Feel free to send any relevant documents or background information at your convenience, and he'll provide a flat-fee quote for the services once the scope is clear.\n\n"
            "If any additional questions come to mind in the meantime, don't hesitate to reach out.\n\n"
            "We look forward to continuing the conversation with hopes to assist you.\n\n"
            "Kindly,\n\n"
            "TyRhonda\nCostaras Law"
        ),
        "Send relevant documents or background info",
        "general_inquiry",
    ),
]


# ═══════════════════════════════════════════════
# SHEET 1 — Email Templates
# ═══════════════════════════════════════════════
ws = wb.active
ws.title = "Follow-Up Templates"

headers = [
    "Service Type",
    "GHL Tag Value\n(custom_values.service_type)",
    "Subject Line",
    "Email Body (with GHL Merge Tags)",
    "Client Next Step",
]
col_widths = [22, 22, 45, 75, 40]

# Write headers
for col, (h, w) in enumerate(zip(headers, col_widths), 1):
    cell = ws.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    cell.border = thin_border
    ws.column_dimensions[get_column_letter(col)].width = w

ws.row_dimensions[1].height = 36

# Write data rows
for i, (service, subject, body, next_step, tag) in enumerate(templates, 2):
    row_data = [service, tag, subject, body, next_step]
    fill = alt_fill if i % 2 == 0 else PatternFill()
    for col, val in enumerate(row_data, 1):
        cell = ws.cell(row=i, column=col, value=val)
        cell.font = bold_font if col == 1 else body_font
        cell.alignment = wrap
        cell.border = thin_border
        cell.fill = fill
    ws.row_dimensions[i].height = 220

# Freeze top row
ws.freeze_panes = "A2"

# Auto-filter
ws.auto_filter.ref = f"A1:E{len(templates)+1}"


# ═══════════════════════════════════════════════
# SHEET 2 — GHL Custom Fields Reference
# ═══════════════════════════════════════════════
ws2 = wb.create_sheet("GHL Custom Fields")

ghl_fields = [
    ("{{contact.first_name}}", "Contact First Name", "All templates", "Built-in GHL field — no setup needed"),
    ("{{contact.last_name}}", "Contact Last Name", "Optional — signature or formal greeting", "Built-in GHL field"),
    ("{{contact.email}}", "Contact Email", "For internal reference / workflows", "Built-in GHL field"),
    ("{{custom_values.service_type}}", "Service Type Tag", "Workflow trigger / filtering", "Custom Value — create in Settings > Custom Values"),
    ("{{custom_values.contract_type}}", "Contract Type", "Business Contract Review template", "e.g., commercial lease, vendor agreement, service agreement"),
    ("{{custom_values.transaction_type}}", "Transaction Type", "Real Estate template", "e.g., purchase, sale, transfer, closing"),
    ("{{custom_values.oa_action}}", "OA Action", "Operating Agreement template", "e.g., drafting, reviewing"),
    ("{{custom_values.deal_type}}", "Deal Type", "Business Sale / Acquisition template", "e.g., purchasing, selling"),
    ("{{custom_values.inquiry_summary}}", "Inquiry Summary", "General Inquiry template", "Brief description of client situation"),
]

headers2 = ["GHL Merge Tag", "Field Name", "Used In", "Notes / Setup"]
col_widths2 = [38, 22, 40, 50]

for col, (h, w) in enumerate(zip(headers2, col_widths2), 1):
    cell = ws2.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    cell.border = thin_border
    ws2.column_dimensions[get_column_letter(col)].width = w

ws2.row_dimensions[1].height = 32

for i, (tag, name, used_in, notes) in enumerate(ghl_fields, 2):
    row_data = [tag, name, used_in, notes]
    fill = alt_fill if i % 2 == 0 else PatternFill()
    for col, val in enumerate(row_data, 1):
        cell = ws2.cell(row=i, column=col, value=val)
        cell.font = Font(name="Consolas", size=10, color=NAVY) if col == 1 else body_font
        cell.alignment = wrap
        cell.border = thin_border
        cell.fill = fill
    ws2.row_dimensions[i].height = 28

ws2.freeze_panes = "A2"


# ═══════════════════════════════════════════════
# SHEET 3 — GHL Workflow Setup Guide
# ═══════════════════════════════════════════════
ws3 = wb.create_sheet("GHL Workflow Guide")

guide_rows = [
    ("Step", "Action", "Details"),
    ("1", "Create Custom Fields", "Go to Settings > Custom Fields > Contact.\nCreate fields: service_type (dropdown), contract_type (text), transaction_type (text), oa_action (dropdown: drafting/reviewing), deal_type (dropdown: purchasing/selling), inquiry_summary (text)."),
    ("2", "Create Email Templates", "Go to Marketing > Emails > Templates.\nCreate one template per service type. Copy the Subject Line and Email Body from the 'Follow-Up Templates' sheet. The merge tags will auto-populate from contact data."),
    ("3", "Build Workflow", "Go to Automation > Workflows > Create Workflow.\nTrigger: Manual or Pipeline Stage Change.\nAdd IF/ELSE branch on custom field 'service_type'.\nEach branch sends the matching email template."),
    ("4", "Set Pipeline Stages", "Recommended stages:\n• New Lead\n• Consultation Completed\n• Follow-Up Sent\n• Documents Received\n• Quote Sent\n• Retained\n• Closed — Not Retained"),
    ("5", "Tag Contacts", "After each consultation, update the contact's 'service_type' field and any relevant custom fields (contract_type, etc.) so the workflow sends the correct template."),
    ("6", "Test", "Create a test contact, set the service_type field, trigger the workflow, and verify the correct email is sent with populated merge tags."),
]

col_widths3 = [10, 28, 85]
# Header row
for col, (h, w) in enumerate(zip(guide_rows[0], col_widths3), 1):
    cell = ws3.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    cell.border = thin_border
    ws3.column_dimensions[get_column_letter(col)].width = w

ws3.row_dimensions[1].height = 32

for i, (step, action, details) in enumerate(guide_rows[1:], 2):
    for col, val in enumerate([step, action, details], 1):
        cell = ws3.cell(row=i, column=col, value=val)
        cell.font = bold_font if col <= 2 else body_font
        cell.alignment = wrap
        cell.border = thin_border
        cell.fill = alt_fill if i % 2 == 0 else PatternFill()
    ws3.row_dimensions[i].height = 80

ws3.freeze_panes = "A2"


# ── Save ──
output_path = "/Volumes/Expansion/Costaras Law/Email_Templates/Consultation_FollowUp_Templates_GHL.xlsx"
wb.save(output_path)
print(f"✅ Saved to: {output_path}")
