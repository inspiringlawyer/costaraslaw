#!/usr/bin/env python3
"""
Costaras Law — Branded Prompt Library PDF Generator
Converts all Prompt_Library markdown files into premium branded PDFs.
Uses Costaras Law's navy/gold/white palette with Georgia & Menlo fonts.
"""

import os
import re
import sys
from fpdf import FPDF

# ─── Configuration ─────────────────────────────────────────────────────────────
PROMPT_LIB_DIR = "/Volumes/Expansion/Costaras Law/Prompt_Library"
PDF_OUTPUT_DIR = "/Volumes/Expansion/Costaras Law/Prompt_Library_PDFs"
LOGO_PATH = "/Volumes/Expansion/Costaras Law/assets/images/costaras-logo.png"

# Brand Colors (RGB)
NAVY = (15, 30, 68)
GOLD = (198, 163, 95)
WHITE = (255, 255, 255)
DARK_TEXT = (30, 30, 40)
MEDIUM_TEXT = (70, 75, 90)
LIGHT_BG = (245, 246, 250)
TABLE_HEAD_BG = (15, 30, 68)
TABLE_ALT_BG = (240, 242, 248)
CODE_BG = (38, 42, 56)
CODE_TEXT = (220, 225, 235)
GOLD_ACCENT = (198, 163, 95)
BORDER_LIGHT = (210, 215, 225)
DIVIDER = (198, 163, 95)

# Font paths
GEORGIA = "/System/Library/Fonts/Supplemental/Georgia.ttf"
GEORGIA_BOLD = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
GEORGIA_ITALIC = "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"
MENLO = "/System/Library/Fonts/Menlo.ttc"


def sanitize_text(text):
    """Replace problematic Unicode characters with safe equivalents."""
    replacements = {
        '\u2014': '--',     # em dash
        '\u2013': '-',      # en dash
        '\u2192': '->',     # right arrow
        '\u2190': '<-',     # left arrow
        '\u2026': '...',    # ellipsis
        '\u201c': '"',      # left double quote
        '\u201d': '"',      # right double quote
        '\u2018': "'",      # left single quote
        '\u2019': "'",      # right single quote
        '\u2022': '*',      # bullet
        '\u2713': '[ok]',   # check mark
        '\u2717': '[x]',    # ballot x
        '\U0001f4c1': '',   # folder emoji
        '\U0001f3af': '',   # target emoji
        '\U0001f3f7': '',   # label emoji
        '\ufe0f': '',       # variation selector
        '\U0001f6ab': '',   # prohibited emoji
        '\U0001f5e3': '',   # speaking head emoji
        '\U0001f4cb': '',   # clipboard emoji
        '\U0001f3a8': '',   # palette emoji
        '\U0001f6d1': '',   # stop sign emoji
        '\U0001f5b1': '',   # mouse emoji
        '\u270d': '',       # writing hand emoji
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    # Remove any remaining emoji/special characters (above BMP)
    text = ''.join(c for c in text if ord(c) < 0x10000 or c in replacements.values())
    return text


class CostarasLawPDF(FPDF):
    """Custom PDF class with Costaras Law branding."""

    def __init__(self):
        super().__init__(orientation='P', unit='mm', format='Letter')
        self.set_auto_page_break(auto=True, margin=25)

        # Register fonts
        self.add_font("Georgia", "", GEORGIA, uni=True)
        self.add_font("Georgia", "B", GEORGIA_BOLD, uni=True)
        self.add_font("Georgia", "I", GEORGIA_ITALIC, uni=True)
        self.add_font("Menlo", "", MENLO, uni=True)

        self.folder_title = ""
        self.prompt_title = ""
        self.is_first_page = True

    def header(self):
        if self.is_first_page:
            return

        # Top gold accent line
        self.set_draw_color(*GOLD)
        self.set_line_width(0.8)
        self.line(15, 10, self.w - 15, 10)

        # Logo (small, top-left)
        if os.path.exists(LOGO_PATH):
            self.image(LOGO_PATH, 15, 13, 35)

        # Folder title (right-aligned)
        self.set_font("Georgia", "I", 8)
        self.set_text_color(*MEDIUM_TEXT)
        self.set_y(14)
        self.cell(0, 5, self.folder_title, 0, 0, 'R')

        # Thin line under header
        self.set_draw_color(*BORDER_LIGHT)
        self.set_line_width(0.3)
        self.line(15, 23, self.w - 15, 23)

        self.set_y(28)

    def footer(self):
        if self.is_first_page:
            return

        self.set_y(-20)

        # Gold divider
        self.set_draw_color(*GOLD)
        self.set_line_width(0.4)
        self.line(15, self.get_y(), self.w - 15, self.get_y())

        # Footer text
        self.set_y(-17)
        self.set_font("Georgia", "I", 7)
        self.set_text_color(*MEDIUM_TEXT)
        self.cell(0, 5, "Costaras Law  |  AI Prompt Library  |  Confidential", 0, 0, 'L')
        self.cell(0, 5, f"Page {self.page_no()}", 0, 0, 'R')

    def render_cover_page(self, folder_name, prompt_title, purpose=""):
        """Render a premium branded cover page with light background for logo visibility."""
        self.is_first_page = True
        self.add_page()

        # ── Light cream/white background ──
        self.set_fill_color(250, 249, 247)
        self.rect(0, 0, self.w, self.h, 'F')

        # Gold accent bar at very top
        self.set_fill_color(*GOLD)
        self.rect(0, 0, self.w, 3, 'F')

        # Thin navy line below gold bar
        self.set_fill_color(*NAVY)
        self.rect(0, 3, self.w, 1, 'F')

        # ── Logo centered (now fully visible on light background) ──
        if os.path.exists(LOGO_PATH):
            logo_w = 90
            logo_x = (self.w - logo_w) / 2
            self.image(LOGO_PATH, logo_x, 32, logo_w)

        # Gold divider line below logo
        self.set_draw_color(*GOLD)
        self.set_line_width(0.5)
        self.line(55, 72, self.w - 55, 72)

        # "AI PROMPT LIBRARY" label
        self.set_y(78)
        self.set_font("Georgia", "", 10)
        self.set_text_color(*GOLD)
        self.cell(0, 7, "AI PROMPT LIBRARY", 0, 1, 'C')

        # Folder category
        self.set_y(90)
        self.set_font("Georgia", "I", 11)
        self.set_text_color(*MEDIUM_TEXT)
        folder_display = folder_name.replace("_", " ")
        folder_display = re.sub(r'^\d+\s+', '', folder_display)
        self.cell(0, 7, sanitize_text(folder_display), 0, 1, 'C')

        # ── Navy banner for title area ──
        banner_y = 108
        banner_h = 55
        self.set_fill_color(*NAVY)
        self.rect(0, banner_y, self.w, banner_h, 'F')

        # Gold accent lines on banner edges
        self.set_fill_color(*GOLD)
        self.rect(0, banner_y, self.w, 1.5, 'F')
        self.rect(0, banner_y + banner_h - 1.5, self.w, 1.5, 'F')

        # Main title (white on navy banner)
        self.set_y(banner_y + 10)
        self.set_font("Georgia", "B", 24)
        self.set_text_color(*WHITE)
        title_clean = prompt_title.replace("_", " ").title()
        title_clean = re.sub(r'^\d+\s+', '', title_clean)
        self.multi_cell(0, 12, sanitize_text(title_clean), 0, 'C')

        # Purpose text (below banner, on light background)
        if purpose:
            self.set_y(banner_y + banner_h + 12)
            self.set_font("Georgia", "I", 10)
            self.set_text_color(*MEDIUM_TEXT)
            self.multi_cell(0, 6, sanitize_text(purpose), 0, 'C')

        # ── Bottom section ──
        # Gold accent bar near bottom
        self.set_fill_color(*GOLD)
        self.rect(0, self.h - 32, self.w, 1, 'F')

        # Bottom info (dark text on light background)
        self.set_y(self.h - 28)
        self.set_font("Georgia", "", 8)
        self.set_text_color(*NAVY)
        self.cell(0, 5, "Northern Ohio  |  Business Law  |  Estate Planning  |  Proactive Legal Strategy", 0, 1, 'C')

        self.set_font("Georgia", "", 7)
        self.set_text_color(*MEDIUM_TEXT)
        self.cell(0, 5, "CONFIDENTIAL -- For Internal Use Only", 0, 1, 'C')

        # Navy bar at very bottom
        self.set_fill_color(*NAVY)
        self.rect(0, self.h - 4, self.w, 4, 'F')

        self.is_first_page = False

    def add_content_page(self):
        """Start a new content page with header/footer."""
        self.add_page()


def parse_markdown(filepath):
    """Parse a markdown file into structured content blocks."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    blocks = []
    lines = content.split('\n')
    i = 0
    purpose = ""
    in_code_block = False
    code_lines = []

    while i < len(lines):
        line = lines[i]

        # Track code blocks
        if line.strip().startswith('```'):
            if in_code_block:
                blocks.append(('code', '\n'.join(code_lines)))
                code_lines = []
                in_code_block = False
            else:
                in_code_block = True
            i += 1
            continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        # Headers
        if line.startswith('# '):
            blocks.append(('h1', line[2:].strip()))
        elif line.startswith('## '):
            text = line[3:].strip()
            blocks.append(('h2', text))
        elif line.startswith('### '):
            blocks.append(('h3', line[4:].strip()))
        elif line.startswith('**') and line.strip().endswith('**'):
            blocks.append(('bold_line', line.strip().strip('*').strip()))
        # Horizontal rule
        elif line.strip() == '---':
            blocks.append(('hr', ''))
        # Table detection
        elif '|' in line and not line.strip().startswith('```'):
            table_rows = []
            while i < len(lines) and '|' in lines[i]:
                row = lines[i].strip()
                if not re.match(r'^\|[\s\-:|]+\|$', row):
                    cells = [c.strip() for c in row.split('|')[1:-1]]
                    if cells:
                        table_rows.append(cells)
                i += 1
            if table_rows:
                blocks.append(('table', table_rows))
            continue
        # Checkbox items
        elif line.strip().startswith('- [ ]') or line.strip().startswith('- [x]'):
            text = re.sub(r'^- \[.\]\s*', '', line.strip())
            checked = '[x]' in line
            blocks.append(('checkbox', (text, checked)))
        # Bullet points
        elif line.strip().startswith('- '):
            text = line.strip()[2:]
            blocks.append(('bullet', text))
        # Numbered items
        elif re.match(r'^\d+\.', line.strip()):
            text = re.sub(r'^\d+\.\s*', '', line.strip())
            blocks.append(('numbered', text))
        # Empty lines
        elif line.strip() == '':
            blocks.append(('space', ''))
        # Regular text
        elif line.strip():
            blocks.append(('text', line.strip()))

        # Extract purpose
        if line.strip().startswith('## ') and 'Purpose' in line:
            j = i + 1
            while j < len(lines) and lines[j].strip() == '':
                j += 1
            if j < len(lines) and not lines[j].startswith('#'):
                purpose = lines[j].strip()

        i += 1

    return blocks, purpose


def build_pdf(md_filepath, folder_name, output_path):
    """Build a branded PDF from a markdown prompt file."""
    blocks, purpose = parse_markdown(md_filepath)

    pdf = CostarasLawPDF()
    filename = os.path.splitext(os.path.basename(md_filepath))[0]
    folder_display = folder_name.replace("_", " ")
    folder_display = re.sub(r'^\d+\s+', '', folder_display)
    pdf.folder_title = sanitize_text(folder_display)

    # Find the title from H1
    title = filename.replace("_", " ").title()
    for btype, bval in blocks:
        if btype == 'h1':
            title = bval
            break

    # Render cover page
    pdf.render_cover_page(folder_name, filename, sanitize_text(purpose))

    # Start content
    pdf.add_content_page()

    skip_first_h1 = True
    space_count = 0

    for btype, bval in blocks:
        # Page break check
        if pdf.get_y() > 240:
            pdf.add_content_page()

        if btype == 'h1':
            if skip_first_h1:
                skip_first_h1 = False
                continue
            pdf.ln(3)
            pdf.set_font("Georgia", "B", 18)
            pdf.set_text_color(*NAVY)
            pdf.cell(0, 10, sanitize_text(bval), 0, 1)
            pdf.set_draw_color(*GOLD)
            pdf.set_line_width(0.6)
            pdf.line(pdf.l_margin, pdf.get_y(), pdf.l_margin + 50, pdf.get_y())
            pdf.ln(4)

        elif btype == 'h2':
            pdf.ln(5)
            pdf.set_font("Georgia", "B", 14)
            pdf.set_text_color(*NAVY)
            y_start = pdf.get_y()
            pdf.set_fill_color(*GOLD)
            pdf.rect(pdf.l_margin, y_start + 1, 2, 7, 'F')
            pdf.set_x(pdf.l_margin + 6)
            pdf.cell(0, 9, sanitize_text(bval), 0, 1)
            pdf.ln(2)

        elif btype == 'h3':
            pdf.ln(3)
            pdf.set_font("Georgia", "B", 11)
            pdf.set_text_color(*NAVY)
            pdf.cell(0, 7, sanitize_text(bval), 0, 1)
            pdf.ln(1)

        elif btype == 'bold_line':
            pdf.ln(2)
            safe_text = sanitize_text(bval)
            if any(kw in bval for kw in ['Email', 'Message', 'Step', 'Slide', 'Section',
                                          'Touchpoint', 'Sequence', 'Post', 'Hypothesis',
                                          'Category', 'Week', 'Quarter']):
                y = pdf.get_y()
                box_w = pdf.w - pdf.l_margin - pdf.r_margin
                pdf.set_fill_color(235, 238, 248)
                pdf.rect(pdf.l_margin, y, box_w, 8, 'F')
                pdf.set_fill_color(*GOLD)
                pdf.rect(pdf.l_margin, y, 2, 8, 'F')
                pdf.set_x(pdf.l_margin + 5)
                pdf.set_font("Georgia", "B", 10)
                pdf.set_text_color(*NAVY)
                pdf.cell(0, 8, safe_text, 0, 1)
            else:
                pdf.set_font("Georgia", "B", 10)
                pdf.set_text_color(*DARK_TEXT)
                pdf.cell(0, 6, safe_text, 0, 1)
            pdf.ln(1)

        elif btype == 'hr':
            pdf.ln(3)
            pdf.set_draw_color(*GOLD)
            pdf.set_line_width(0.3)
            mid = pdf.w / 2
            pdf.line(mid - 30, pdf.get_y(), mid + 30, pdf.get_y())
            pdf.ln(5)

        elif btype == 'code':
            pdf.ln(2)
            code_lines = bval.split('\n')

            # Calculate height
            total_height = len(code_lines) * 4.5 + 8

            # Check for page break
            if pdf.get_y() + min(total_height, 100) > 245:
                pdf.add_content_page()

            y_start = pdf.get_y()
            x_start = pdf.l_margin + 2
            w = pdf.w - pdf.l_margin - pdf.r_margin - 4

            # Draw background for visible portion
            visible_h = min(total_height, 245 - y_start)
            pdf.set_fill_color(*CODE_BG)
            pdf.set_draw_color(60, 65, 80)
            pdf.set_line_width(0.2)
            pdf.rect(x_start, y_start, w, visible_h, 'FD')

            # Gold accent bar at top
            pdf.set_fill_color(*GOLD)
            pdf.rect(x_start, y_start, w, 1.5, 'F')

            pdf.set_y(y_start + 5)
            pdf.set_font("Menlo", "", 7.5)
            pdf.set_text_color(*CODE_TEXT)

            for idx, code_line in enumerate(code_lines):
                if pdf.get_y() > 240:
                    pdf.add_content_page()
                    y_start = pdf.get_y()
                    remaining = len(code_lines) - idx
                    remaining_h = min(remaining * 4.5 + 5, 220)
                    pdf.set_fill_color(*CODE_BG)
                    pdf.set_draw_color(60, 65, 80)
                    pdf.rect(x_start, y_start, w, remaining_h, 'FD')
                    pdf.set_fill_color(*GOLD)
                    pdf.rect(x_start, y_start, w, 1.5, 'F')
                    pdf.set_y(y_start + 4)
                    pdf.set_font("Menlo", "", 7.5)
                    pdf.set_text_color(*CODE_TEXT)

                pdf.set_x(x_start + 4)
                display_line = sanitize_text(code_line)
                # Truncate very long lines
                if len(display_line) > 100:
                    display_line = display_line[:100] + "..."
                pdf.cell(0, 4.5, display_line, 0, 1)

            pdf.ln(4)

        elif btype == 'table':
            rows = bval
            if not rows:
                continue

            pdf.ln(2)
            num_cols = len(rows[0])
            if num_cols == 0:
                continue

            available_w = pdf.w - pdf.l_margin - pdf.r_margin - 4
            col_w = available_w / num_cols

            # Header row
            header = rows[0]
            pdf.set_font("Georgia", "B", 8)
            pdf.set_fill_color(*TABLE_HEAD_BG)
            pdf.set_text_color(*WHITE)
            pdf.set_draw_color(*NAVY)
            x = pdf.l_margin + 2
            for cell_text in header:
                pdf.set_x(x)
                pdf.cell(col_w, 7, sanitize_text(cell_text[:30]), 1, 0, 'C', fill=True)
                x += col_w
            pdf.ln()

            # Data rows
            for idx, row in enumerate(rows[1:]):
                if pdf.get_y() > 240:
                    pdf.add_content_page()

                if idx % 2 == 0:
                    pdf.set_fill_color(*WHITE)
                else:
                    pdf.set_fill_color(*TABLE_ALT_BG)

                pdf.set_font("Georgia", "", 8)
                pdf.set_text_color(*DARK_TEXT)
                pdf.set_draw_color(*BORDER_LIGHT)
                x = pdf.l_margin + 2
                for cell_text in row:
                    pdf.set_x(x)
                    pdf.cell(col_w, 6, sanitize_text(cell_text[:35]), 1, 0, 'L', fill=True)
                    x += col_w
                pdf.ln()

            pdf.ln(3)

        elif btype == 'bullet':
            pdf.set_font("Georgia", "", 9)
            pdf.set_text_color(*DARK_TEXT)
            x = pdf.l_margin + 4
            pdf.set_x(x)
            # Gold diamond bullet
            pdf.set_fill_color(*GOLD)
            pdf.rect(x, pdf.get_y() + 1.5, 1.5, 1.5, 'F')
            pdf.set_x(x + 5)
            clean_text = sanitize_text(bval.strip())
            pdf.multi_cell(pdf.w - x - 5 - pdf.r_margin, 5, clean_text, 0, 'L')
            pdf.ln(0.5)

        elif btype == 'numbered':
            pdf.set_font("Georgia", "", 9)
            pdf.set_text_color(*DARK_TEXT)
            x = pdf.l_margin + 4
            pdf.set_x(x)
            pdf.multi_cell(pdf.w - x - pdf.r_margin, 5, sanitize_text(bval), 0, 'L')
            pdf.ln(0.5)

        elif btype == 'checkbox':
            text, checked = bval
            pdf.set_font("Georgia", "", 9)
            pdf.set_text_color(*DARK_TEXT)
            x = pdf.l_margin + 4
            pdf.set_x(x)
            marker = "[X]" if checked else "[ ]"
            pdf.multi_cell(pdf.w - x - pdf.r_margin, 5, f"{marker}  {sanitize_text(text)}", 0, 'L')
            pdf.ln(0.5)

        elif btype == 'text':
            space_count = 0
            pdf.set_font("Georgia", "", 9)
            pdf.set_text_color(*DARK_TEXT)
            pdf.multi_cell(0, 5, sanitize_text(bval), 0, 'L')
            pdf.ln(1)

        elif btype == 'space':
            space_count += 1
            if space_count <= 2:
                pdf.ln(2)

    # Save
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    pdf.output(output_path)
    return output_path


def main():
    """Process all prompt markdown files and generate branded PDFs."""
    print("\n" + "=" * 60)
    print("  COSTARAS LAW -- BRANDED PDF GENERATOR")
    print("  Prompt Library -> Premium PDFs")
    print("=" * 60 + "\n")

    if not os.path.exists(PROMPT_LIB_DIR):
        print(f"ERROR: Prompt library not found at {PROMPT_LIB_DIR}")
        sys.exit(1)

    os.makedirs(PDF_OUTPUT_DIR, exist_ok=True)

    total_files = 0
    generated = 0
    errors = []

    folders = sorted([
        d for d in os.listdir(PROMPT_LIB_DIR)
        if os.path.isdir(os.path.join(PROMPT_LIB_DIR, d)) and not d.startswith('.')
    ])

    for folder in folders:
        folder_path = os.path.join(PROMPT_LIB_DIR, folder)
        md_files = sorted([
            f for f in os.listdir(folder_path)
            if f.endswith('.md') and not f.startswith('.')
        ])

        if not md_files:
            continue

        pdf_folder = os.path.join(PDF_OUTPUT_DIR, folder)
        os.makedirs(pdf_folder, exist_ok=True)

        folder_display = folder.replace("_", " ")
        folder_display = re.sub(r'^\d+\s+', '', folder_display)
        print(f"\n[FOLDER] {folder_display}")
        print(f"   {'=' * 45}")

        for md_file in md_files:
            total_files += 1
            md_path = os.path.join(folder_path, md_file)
            pdf_name = os.path.splitext(md_file)[0] + ".pdf"
            pdf_path = os.path.join(pdf_folder, pdf_name)

            try:
                build_pdf(md_path, folder, pdf_path)
                print(f"   [OK] {pdf_name}")
                generated += 1
            except Exception as e:
                errors.append((md_file, str(e)))
                print(f"   [FAIL] {pdf_name} -- {e}")
                import traceback
                traceback.print_exc()

    # Also generate README index PDF
    readme_path = os.path.join(PROMPT_LIB_DIR, "README.md")
    if os.path.exists(readme_path):
        total_files += 1
        try:
            pdf_path = os.path.join(PDF_OUTPUT_DIR, "00_Prompt_Library_Index.pdf")
            build_pdf(readme_path, "Master Index", pdf_path)
            print(f"\n   [OK] 00_Prompt_Library_Index.pdf (Master Index)")
            generated += 1
        except Exception as e:
            errors.append(("README.md", str(e)))
            print(f"\n   [FAIL] 00_Prompt_Library_Index.pdf -- {e}")
            import traceback
            traceback.print_exc()

    # Summary
    print("\n" + "=" * 60)
    print(f"  COMPLETE: {generated}/{total_files} PDFs generated")
    if errors:
        print(f"  ERRORS: {len(errors)}")
        for name, err in errors:
            print(f"    * {name}: {err}")
    print(f"\n  Output: {PDF_OUTPUT_DIR}")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
