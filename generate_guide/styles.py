"""
SafeRoute AI Study Guide - PDF Styling and ReportLab Utilities
"""

import html
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY

# Palette
PRIMARY_NAVY = colors.HexColor('#1E3A8A')       # Dark Navy
SECONDARY_BLUE = colors.HexColor('#2563EB')     # Royal Blue
TEAL_ACCENT = colors.HexColor('#0D9488')        # Safe Teal
AMBER_WARN = colors.HexColor('#D97706')         # Warning Amber
RED_ALERT = colors.HexColor('#DC2626')          # Red High Risk
DARK_TEXT = colors.HexColor('#1E293B')          # Slate 800
MUTED_TEXT = colors.HexColor('#64748B')         # Slate 500
LIGHT_BG = colors.HexColor('#F8FAFC')           # Slate 50
CODE_BG = colors.HexColor('#F1F5F9')            # Slate 100
BORDER_COLOR = colors.HexColor('#CBD5E1')       # Slate 300
NOTE_BG = colors.HexColor('#EFF6FF')            # Blue 50
NOTE_BORDER = colors.HexColor('#3B82F6')        # Blue 500
WARN_BG = colors.HexColor('#FFFBEB')            # Amber 50
WARN_BORDER = colors.HexColor('#F59E0B')        # Amber 500
SUCCESS_BG = colors.HexColor('#ECFDF5')         # Emerald 50
SUCCESS_BORDER = colors.HexColor('#10B981')     # Emerald 500

PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN = 42
USABLE_WIDTH = PAGE_WIDTH - 2 * MARGIN  # 595.27 - 84 = 511.27 pt

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute and stamp total page count,
    running headers and footers on every page except the cover.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, total_pages):
        # Skip header and footer on cover page
        if self._pageNumber == 1:
            return

        self.saveState()

        # Header
        self.setFont('Helvetica-Bold', 7.5)
        self.setFillColor(PRIMARY_NAVY)
        self.drawString(MARGIN, PAGE_HEIGHT - 32, "SafeRoute AI — Comprehensive Technical Study Guide & Architecture Manual")

        self.setFont('Helvetica', 7.5)
        self.setFillColor(MUTED_TEXT)
        self.drawRightString(PAGE_WIDTH - MARGIN, PAGE_HEIGHT - 32, "B.Tech / M.Tech Viva & Technical Reference")

        # Header Line
        self.setStrokeColor(BORDER_COLOR)
        self.setLineWidth(0.6)
        self.line(MARGIN, PAGE_HEIGHT - 36, PAGE_WIDTH - MARGIN, PAGE_HEIGHT - 36)

        # Footer Line
        self.line(MARGIN, 38, PAGE_WIDTH - MARGIN, 38)

        # Footer
        self.setFont('Helvetica', 7.5)
        self.setFillColor(MUTED_TEXT)
        self.drawString(MARGIN, 26, "SafeRoute AI: AI-Powered Road Accident Risk Prediction & Safe Route Recommendation System")
        self.drawRightString(PAGE_WIDTH - MARGIN, 26, f"Page {self._pageNumber} of {total_pages}")

        self.restoreState()


def get_custom_styles():
    base = getSampleStyleSheet()

    styles = {
        'CoverTitle': ParagraphStyle(
            'CoverTitle',
            parent=base['Normal'],
            fontName='Helvetica-Bold',
            fontSize=28,
            leading=34,
            textColor=PRIMARY_NAVY,
            alignment=TA_LEFT
        ),
        'CoverSubtitle': ParagraphStyle(
            'CoverSubtitle',
            parent=base['Normal'],
            fontName='Helvetica',
            fontSize=13,
            leading=18,
            textColor=SECONDARY_BLUE,
            alignment=TA_LEFT
        ),
        'CoverDesc': ParagraphStyle(
            'CoverDesc',
            parent=base['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=15,
            textColor=DARK_TEXT,
            alignment=TA_LEFT
        ),
        'CoverMeta': ParagraphStyle(
            'CoverMeta',
            parent=base['Normal'],
            fontName='Helvetica',
            fontSize=8.5,
            leading=13,
            textColor=MUTED_TEXT,
            alignment=TA_LEFT
        ),
        'ChapterHeaderNum': ParagraphStyle(
            'ChapterHeaderNum',
            parent=base['Normal'],
            fontName='Helvetica-Bold',
            fontSize=11,
            leading=14,
            textColor=TEAL_ACCENT,
            spaceAfter=4,
            keepWithNext=True
        ),
        'ChapterTitle': ParagraphStyle(
            'ChapterTitle',
            parent=base['Normal'],
            fontName='Helvetica-Bold',
            fontSize=19,
            leading=23,
            textColor=PRIMARY_NAVY,
            spaceAfter=12,
            keepWithNext=True
        ),
        'Heading1': ParagraphStyle(
            'GuideH1',
            parent=base['Heading1'],
            fontName='Helvetica-Bold',
            fontSize=13,
            leading=17,
            textColor=PRIMARY_NAVY,
            spaceBefore=14,
            spaceAfter=6,
            keepWithNext=True
        ),
        'Heading2': ParagraphStyle(
            'GuideH2',
            parent=base['Heading2'],
            fontName='Helvetica-Bold',
            fontSize=10.5,
            leading=14,
            textColor=SECONDARY_BLUE,
            spaceBefore=10,
            spaceAfter=4,
            keepWithNext=True
        ),
        'Heading3': ParagraphStyle(
            'GuideH3',
            parent=base['Heading3'],
            fontName='Helvetica-Bold',
            fontSize=9,
            leading=12,
            textColor=DARK_TEXT,
            spaceBefore=7,
            spaceAfter=3,
            keepWithNext=True
        ),
        'Body': ParagraphStyle(
            'GuideBody',
            parent=base['Normal'],
            fontName='Helvetica',
            fontSize=8.5,
            leading=12,
            textColor=DARK_TEXT,
            spaceAfter=5,
            alignment=TA_JUSTIFY
        ),
        'Bullet': ParagraphStyle(
            'GuideBullet',
            parent=base['Normal'],
            fontName='Helvetica',
            fontSize=8.5,
            leading=11.5,
            textColor=DARK_TEXT,
            leftIndent=14,
            firstLineIndent=-10,
            spaceAfter=3
        ),
        'Numbered': ParagraphStyle(
            'GuideNumbered',
            parent=base['Normal'],
            fontName='Helvetica',
            fontSize=8.5,
            leading=11.5,
            textColor=DARK_TEXT,
            leftIndent=16,
            firstLineIndent=-12,
            spaceAfter=3
        ),
        'Code': ParagraphStyle(
            'GuideCode',
            parent=base['Normal'],
            fontName='Courier',
            fontSize=7,
            leading=9,
            textColor=colors.HexColor('#0F172A')
        ),
        'CalloutTitle': ParagraphStyle(
            'GuideCalloutTitle',
            parent=base['Normal'],
            fontName='Helvetica-Bold',
            fontSize=8.5,
            leading=11,
            textColor=PRIMARY_NAVY,
            spaceAfter=2
        ),
        'CalloutBody': ParagraphStyle(
            'GuideCalloutBody',
            parent=base['Normal'],
            fontName='Helvetica',
            fontSize=8,
            leading=11,
            textColor=DARK_TEXT
        ),
        'TableHeader': ParagraphStyle(
            'GuideTableHeader',
            parent=base['Normal'],
            fontName='Helvetica-Bold',
            fontSize=8,
            leading=10,
            textColor=colors.white,
            alignment=TA_CENTER
        ),
        'TableCell': ParagraphStyle(
            'GuideTableCell',
            parent=base['Normal'],
            fontName='Helvetica',
            fontSize=7.5,
            leading=10,
            textColor=DARK_TEXT
        ),
        'TableCellBold': ParagraphStyle(
            'GuideTableCellBold',
            parent=base['Normal'],
            fontName='Helvetica-Bold',
            fontSize=7.5,
            leading=10,
            textColor=DARK_TEXT
        ),
        'TableCellCode': ParagraphStyle(
            'GuideTableCellCode',
            parent=base['Normal'],
            fontName='Courier',
            fontSize=7,
            leading=9,
            textColor=PRIMARY_NAVY
        ),
        'FormulaText': ParagraphStyle(
            'FormulaText',
            parent=base['Normal'],
            fontName='Courier-Bold',
            fontSize=8,
            leading=11,
            textColor=PRIMARY_NAVY,
            alignment=TA_CENTER
        ),
        'QTitle': ParagraphStyle(
            'QTitle',
            parent=base['Normal'],
            fontName='Helvetica-Bold',
            fontSize=8.5,
            leading=11.5,
            textColor=PRIMARY_NAVY,
            spaceBefore=4,
            spaceAfter=2,
            keepWithNext=True
        ),
        'QAns': ParagraphStyle(
            'QAns',
            parent=base['Normal'],
            fontName='Helvetica',
            fontSize=8,
            leading=11,
            textColor=DARK_TEXT,
            spaceAfter=4
        )
    }
    return styles

STYLES = get_custom_styles()

def p(text):
    return Paragraph(text, STYLES['Body'])

def bullet(text):
    return Paragraph(f"• &nbsp; {text}", STYLES['Bullet'])

def num_item(num, text):
    return Paragraph(f"<b>{num}.</b> &nbsp; {text}", STYLES['Numbered'])

def h1(text):
    return Paragraph(text, STYLES['Heading1'])

def h2(text):
    return Paragraph(text, STYLES['Heading2'])

def h3(text):
    return Paragraph(text, STYLES['Heading3'])

def chapter_banner(ch_num, ch_title):
    flowables = [
        Paragraph(f"CHAPTER {ch_num}", STYLES['ChapterHeaderNum']),
        Paragraph(ch_title, STYLES['ChapterTitle']),
        HRFlowable(width="100%", thickness=1.5, color=PRIMARY_NAVY, spaceBefore=2, spaceAfter=10)
    ]
    return flowables

def callout(title, text, kind='note'):
    bg_color = NOTE_BG
    border_color = NOTE_BORDER
    title_prefix = "📌 NOTE: "

    if kind == 'warn':
        bg_color = WARN_BG
        border_color = WARN_BORDER
        title_prefix = "⚠️ CAUTION / WARNING: "
    elif kind == 'impl':
        bg_color = SUCCESS_BG
        border_color = SUCCESS_BORDER
        title_prefix = "✅ VERIFIED IMPLEMENTATION: "
    elif kind == 'important':
        bg_color = NOTE_BG
        border_color = PRIMARY_NAVY
        title_prefix = "⚡ IMPORTANT ARCHITECTURAL CONCEPT: "

    content = [
        Paragraph(f"<b>{title_prefix}{title}</b>", STYLES['CalloutTitle']),
        Spacer(1, 2),
        Paragraph(text, STYLES['CalloutBody'])
    ]

    t = Table([[content]], colWidths=[USABLE_WIDTH])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), bg_color),
        ('BOX', (0, 0), (-1, -1), 1, border_color),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    return t

def code_box(code_text, language=''):
    lines = code_text.strip().split('\n')
    chunk_size = 25
    table_data = []
    for i in range(0, len(lines), chunk_size):
        chunk = lines[i:i + chunk_size]
        safe_code = html.escape("\n".join(chunk))
        formatted = safe_code.replace('\n', '<br/>').replace(' ', '&nbsp;')
        p_code = Paragraph(formatted, STYLES['Code'])
        table_data.append([p_code])

    t = Table(table_data, colWidths=[USABLE_WIDTH])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), CODE_BG),
        ('BOX', (0, 0), (-1, -1), 0.75, BORDER_COLOR),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    return t

def formula_box(formula_text, explanation=''):
    items = [
        Paragraph(formula_text, STYLES['FormulaText'])
    ]
    if explanation:
        items.append(Spacer(1, 2))
        items.append(Paragraph(f"<i>{explanation}</i>", STYLES['CalloutBody']))

    t = Table([[items]], colWidths=[USABLE_WIDTH])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), LIGHT_BG),
        ('BOX', (0, 0), (-1, -1), 0.75, PRIMARY_NAVY),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ]))
    return t

def create_table(header_row, data_rows, col_widths=None):
    table_data = []

    # Headers
    h_row = [Paragraph(f"<b>{col}</b>", STYLES['TableHeader']) for col in header_row]
    table_data.append(h_row)

    # Data
    for r_idx, row in enumerate(data_rows):
        cur_row = []
        for cell in row:
            if isinstance(cell, str):
                cur_row.append(Paragraph(cell, STYLES['TableCell']))
            else:
                cur_row.append(cell)
        table_data.append(cur_row)

    if col_widths is None:
        col_widths = [USABLE_WIDTH / len(header_row)] * len(header_row)

    t = Table(table_data, colWidths=col_widths, repeatRows=1)

    t_style = [
        ('BACKGROUND', (0, 0), (-1, 0), PRIMARY_NAVY),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_COLOR),
    ]

    for r_idx in range(1, len(table_data)):
        bg = LIGHT_BG if r_idx % 2 == 0 else colors.white
        t_style.append(('BACKGROUND', (0, r_idx), (-1, r_idx), bg))

    t.setStyle(TableStyle(t_style))
    return t

def viva_qa(q_num, question, answer):
    return [
        Paragraph(f"<b>Q{q_num}: {question}</b>", STYLES['QTitle']),
        Paragraph(answer, STYLES['QAns'])
    ]

def chapter_summary_section(summary_text, terms_data, takeaways, practice_qs, project_qs):
    flowables = [
        Spacer(1, 10),
        HRFlowable(width="100%", thickness=1, color=SECONDARY_BLUE, spaceBefore=4, spaceAfter=8),
        h2("Chapter Learning Summary & Assessment"),
        h3("1. Comprehensive Chapter Summary"),
        p(summary_text),
        Spacer(1, 4),
        h3("2. Important Technical Terms"),
        create_table(["Term", "Definition & Context in SafeRoute AI"], terms_data, [130, USABLE_WIDTH - 130]),
        Spacer(1, 6),
        h3("3. Key Takeaways"),
    ]

    for item in takeaways:
        flowables.append(bullet(item))

    flowables.extend([
        Spacer(1, 6),
        h3("4. Theoretical & Analytical Practice Questions"),
    ])
    for idx, q in enumerate(practice_qs, 1):
        flowables.append(num_item(idx, q))

    flowables.extend([
        Spacer(1, 6),
        h3("5. Practical Project-Specific Questions"),
    ])
    for idx, q in enumerate(project_qs, 1):
        flowables.append(num_item(idx, q))

    flowables.append(Spacer(1, 10))
    return flowables
