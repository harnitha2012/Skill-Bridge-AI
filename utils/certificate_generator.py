from pathlib import Path
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


# ============================================================
# CERTIFICATE GENERATOR
# ============================================================

def generate_completion_certificate(
    student_name,
    project_title,
    target_career,
    duration,
    evidence_path,
    evidence_name=None,
    output_path="data/certificates",
):
    """
    Generate a SkillBridge AI Micro Internship
    Certificate of Completion.

    IMPORTANT:
    A certificate can only be generated when valid
    project evidence has been supplied.
    """

    # ========================================================
    # EVIDENCE VALIDATION
    # ========================================================

    if not evidence_path:

        raise ValueError(
            "Project evidence is required before generating "
            "the certificate."
        )


    evidence_file = Path(
        evidence_path
    )


    if not evidence_file.exists():

        raise ValueError(
            "The submitted project evidence could not be found."
        )


    if evidence_file.stat().st_size <= 0:

        raise ValueError(
            "The submitted project evidence is empty."
        )


    # ========================================================
    # CLEAN INPUT VALUES
    # ========================================================

    student_name = str(
        student_name or "Student"
    ).strip()


    project_title = str(
        project_title or "Practical Career Project"
    ).strip()


    target_career = str(
        target_career or "Career Development"
    ).strip()


    duration = str(
        duration or "Practical Project"
    ).strip()


    evidence_name = str(
        evidence_name or evidence_file.name
    ).strip()


    # ========================================================
    # OUTPUT DIRECTORY
    # ========================================================

    certificate_directory = Path(
        output_path
    )

    certificate_directory.mkdir(
        parents=True,
        exist_ok=True,
    )


    # ========================================================
    # SAFE STUDENT NAME
    # ========================================================

    safe_student_name = "".join(
        character
        if character.isalnum()
        or character in " _-"
        else "_"
        for character in student_name
    ).strip()


    if not safe_student_name:

        safe_student_name = "Student"


    # ========================================================
    # CERTIFICATE FILE NAME
    # ========================================================

    certificate_filename = (
        "SkillBridge_AI_Certificate_"
        f"{safe_student_name}.pdf"
    )


    certificate_path = (
        certificate_directory
        / certificate_filename
    )


    # ========================================================
    # PAGE SETTINGS
    # ========================================================

    page_width, page_height = landscape(
        A4
    )


    document = SimpleDocTemplate(
        str(certificate_path),
        pagesize=landscape(A4),
        rightMargin=22 * mm,
        leftMargin=22 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
    )


    # ========================================================
    # STYLES
    # ========================================================

    brand_style = ParagraphStyle(
        "Brand",
        fontName="Helvetica-Bold",
        fontSize=27,
        leading=32,
        alignment=TA_CENTER,
        textColor=colors.HexColor(
            "#123B63"
        ),
        spaceAfter=5,
    )


    heading_style = ParagraphStyle(
        "CertificateHeading",
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=25,
        alignment=TA_CENTER,
        textColor=colors.HexColor(
            "#FF7F50"
        ),
        spaceAfter=8,
    )


    subtitle_style = ParagraphStyle(
        "Subtitle",
        fontName="Helvetica",
        fontSize=12,
        leading=17,
        alignment=TA_CENTER,
        textColor=colors.HexColor(
            "#52677A"
        ),
    )


    student_style = ParagraphStyle(
        "StudentName",
        fontName="Helvetica-Bold",
        fontSize=26,
        leading=31,
        alignment=TA_CENTER,
        textColor=colors.HexColor(
            "#123B63"
        ),
        spaceBefore=7,
        spaceAfter=7,
    )


    body_style = ParagraphStyle(
        "Body",
        fontName="Helvetica",
        fontSize=11,
        leading=17,
        alignment=TA_CENTER,
        textColor=colors.HexColor(
            "#334E68"
        ),
    )


    project_style = ParagraphStyle(
        "Project",
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=21,
        alignment=TA_CENTER,
        textColor=colors.HexColor(
            "#FF7F50"
        ),
        spaceBefore=5,
        spaceAfter=5,
    )


    motivation_style = ParagraphStyle(
        "Motivation",
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=17,
        alignment=TA_CENTER,
        textColor=colors.HexColor(
            "#123B63"
        ),
    )


    small_style = ParagraphStyle(
        "Small",
        fontName="Helvetica",
        fontSize=8.5,
        leading=12,
        alignment=TA_CENTER,
        textColor=colors.HexColor(
            "#627D98"
        ),
    )


    # ========================================================
    # CERTIFICATE CONTENT
    # ========================================================

    story = []


    story.append(
        Spacer(
            1,
            5 * mm
        )
    )


    # --------------------------------------------------------
    # BRAND
    # --------------------------------------------------------

    story.append(
        Paragraph(
            "SKILLBRIDGE AI",
            brand_style,
        )
    )


    # --------------------------------------------------------
    # CERTIFICATE HEADING
    # --------------------------------------------------------

    story.append(
        Paragraph(
            "CERTIFICATE OF COMPLETION",
            heading_style,
        )
    )


    story.append(
        Spacer(
            1,
            3 * mm
        )
    )


    # --------------------------------------------------------
    # PRESENTED TO
    # --------------------------------------------------------

    story.append(
        Paragraph(
            "This certificate is proudly presented to",
            subtitle_style,
        )
    )


    story.append(
        Paragraph(
            student_name,
            student_style,
        )
    )


    # --------------------------------------------------------
    # COMPLETION MESSAGE
    # --------------------------------------------------------

    story.append(
        Paragraph(
            "for successfully completing the "
            "SkillBridge AI Micro Internship project",
            body_style,
        )
    )


    story.append(
        Spacer(
            1,
            3 * mm
        )
    )


    # --------------------------------------------------------
    # PROJECT TITLE
    # --------------------------------------------------------

    story.append(
        Paragraph(
            project_title,
            project_style,
        )
    )


    story.append(
        Spacer(
            1,
            3 * mm
        )
    )


    # --------------------------------------------------------
    # CAREER INFORMATION
    # --------------------------------------------------------

    story.append(
        Paragraph(
            f"Career Direction: "
            f"<b>{target_career}</b>"
            "<br/>"
            f"Project Duration: "
            f"<b>{duration}</b>",
            body_style,
        )
    )


    story.append(
        Spacer(
            1,
            4 * mm
        )
    )


    # --------------------------------------------------------
    # EVIDENCE
    # --------------------------------------------------------

    story.append(
        Paragraph(
            "Project evidence submitted: "
            f"<b>{evidence_name}</b>",
            small_style,
        )
    )


    story.append(
        Spacer(
            1,
            4 * mm
        )
    )


    # --------------------------------------------------------
    # MOTIVATIONAL LINE
    # --------------------------------------------------------

    story.append(
        Paragraph(
            "Learn • Build • Improve • Showcase",
            motivation_style,
        )
    )


    story.append(
        Spacer(
            1,
            7 * mm
        )
    )


    # ========================================================
    # DATE
    # ========================================================

    certificate_date = datetime.now().strftime(
        "%d %B %Y"
    )


    # ========================================================
    # SIGNATURE SECTION
    # ========================================================

    signature_table = Table(
        [
            [
                Paragraph(
                    "__________________________"
                    "<br/>"
                    "<b>SkillBridge AI</b>",
                    small_style,
                ),
                Paragraph(
                    "__________________________"
                    "<br/>"
                    "<b>Date</b>"
                    "<br/>"
                    f"{certificate_date}",
                    small_style,
                ),
            ]
        ],
        colWidths=[
            80 * mm,
            80 * mm,
        ],
        hAlign="CENTER",
    )


    signature_table.setStyle(
        TableStyle(
            [
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "TOP",
                ),
                (
                    "ALIGN",
                    (0, 0),
                    (-1, -1),
                    "CENTER",
                ),
            ]
        )
    )


    story.append(
        signature_table
    )


    # ========================================================
    # BUILD PDF
    # ========================================================

    document.build(
        story,
        onFirstPage=_draw_certificate_background,
    )


    return str(
        certificate_path
    )


# ============================================================
# CERTIFICATE BACKGROUND
# ============================================================

def _draw_certificate_background(
    canvas,
    document,
):
    """
    Draw the professional certificate border
    and SkillBridge AI accent elements.
    """

    page_width, page_height = landscape(
        A4
    )


    canvas.saveState()


    # ========================================================
    # OUTER BLUE BORDER
    # ========================================================

    canvas.setStrokeColor(
        colors.HexColor(
            "#123B63"
        )
    )

    canvas.setLineWidth(
        2.2
    )

    canvas.rect(
        10 * mm,
        10 * mm,
        page_width - 20 * mm,
        page_height - 20 * mm,
    )


    # ========================================================
    # INNER CORAL BORDER
    # ========================================================

    canvas.setStrokeColor(
        colors.HexColor(
            "#FF7F50"
        )
    )

    canvas.setLineWidth(
        0.9
    )

    canvas.rect(
        14 * mm,
        14 * mm,
        page_width - 28 * mm,
        page_height - 28 * mm,
    )


    # ========================================================
    # TOP ACCENT LINES
    # ========================================================

    canvas.setStrokeColor(
        colors.HexColor(
            "#FF7F50"
        )
    )

    canvas.setLineWidth(
        2
    )


    canvas.line(
        30 * mm,
        page_height - 35 * mm,
        70 * mm,
        page_height - 35 * mm,
    )


    canvas.line(
        page_width - 70 * mm,
        page_height - 35 * mm,
        page_width - 30 * mm,
        page_height - 35 * mm,
    )


    # ========================================================
    # BOTTOM ACCENT LINES
    # ========================================================

    canvas.line(
        30 * mm,
        35 * mm,
        70 * mm,
        35 * mm,
    )


    canvas.line(
        page_width - 70 * mm,
        35 * mm,
        page_width - 30 * mm,
        35 * mm,
    )


    canvas.restoreState()

