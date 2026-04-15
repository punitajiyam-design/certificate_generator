import os
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas as pdf_canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader

LOGO_PATH = os.path.join(os.path.dirname(__file__), "lj_logo.png")

# Colors
NAVY = HexColor("#1B2A5E")
GOLD = HexColor("#C9A84C")
LIGHT_GOLD = HexColor("#F0D080")
WHITE = colors.white
DARK_GREY = HexColor("#333333")

PAGE_W, PAGE_H = landscape(A4)  # 841.89 x 595.28 pts


def draw_certificate(c: pdf_canvas.Canvas, name: str):
    """Draw a single certificate page on canvas c for the given name."""
    w, h = PAGE_W, PAGE_H

    # --- Background ---
    c.setFillColor(HexColor("#FAFAF5"))
    c.rect(0, 0, w, h, fill=1, stroke=0)

    # --- Outer border (navy) ---
    c.setStrokeColor(NAVY)
    c.setLineWidth(6)
    c.rect(18, 18, w - 36, h - 36, fill=0, stroke=1)

    # --- Inner border (gold) ---
    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.rect(26, 26, w - 52, h - 52, fill=0, stroke=1)

    # --- Corner decorations ---
    _draw_corner_ornaments(c, w, h)

    # --- Top navy band ---
    c.setFillColor(NAVY)
    c.rect(26, h - 110, w - 52, 84, fill=1, stroke=0)

    # --- LJ University Logo (left side of header band) ---
    if os.path.exists(LOGO_PATH):
        logo_h = 68
        logo_w = 68
        logo_x = 38
        logo_y = h - 104
        c.drawImage(LOGO_PATH, logo_x, logo_y, width=logo_w, height=logo_h,
                    preserveAspectRatio=True, mask="auto")

    # --- Header: CERTIFICATE OF PARTICIPATION ---
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 28)
    c.drawCentredString(w / 2, h - 68, "CERTIFICATE OF PARTICIPATION")

    # --- Decorative line below header band ---
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.5)
    c.line(60, h - 120, w - 60, h - 120)

    # --- "This is to certify that" ---
    c.setFillColor(DARK_GREY)
    c.setFont("Times-Italic", 16)
    c.drawCentredString(w / 2, h - 160, "This is to certify that")

    # --- Participant Name ---
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 34)
    c.drawCentredString(w / 2, h - 210, name)

    # --- Underline for name ---
    name_width = c.stringWidth(name, "Times-Bold", 34)
    line_x1 = w / 2 - name_width / 2 - 10
    line_x2 = w / 2 + name_width / 2 + 10
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.5)
    c.line(line_x1, h - 218, line_x2, h - 218)

    # --- Body text ---
    c.setFillColor(DARK_GREY)
    c.setFont("Times-Roman", 14)
    c.drawCentredString(w / 2, h - 252,
                        "has successfully participated in the five-day hands-on workshop on")

    # --- Workshop title ---
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 22)
    c.drawCentredString(w / 2, h - 286, "\u2605  CLAUDE AI \u2014 Hands-On Workshop  \u2605")

    # --- Venue + Dates ---
    c.setFillColor(DARK_GREY)
    c.setFont("Times-Roman", 13)
    c.drawCentredString(w / 2, h - 316,
                        "Organized at  L J University, Ahmedabad")
    c.setFont("Times-Italic", 13)
    c.drawCentredString(w / 2, h - 334,
                        "13th April 2026  \u2013  17th April 2026")

    # --- Divider line above footer ---
    c.setStrokeColor(GOLD)
    c.setLineWidth(1)
    c.line(60, 110, w - 60, 110)

    # --- Signature lines ---
    sig_y_line = 90
    sig_y_label = 72
    sig_y_title = 56

    # Left signature
    left_x = w / 4
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    c.line(left_x - 70, sig_y_line, left_x + 70, sig_y_line)
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 11)
    c.drawCentredString(left_x, sig_y_label, "Workshop Coordinator")
    c.setFont("Times-Roman", 10)
    c.setFillColor(DARK_GREY)
    c.drawCentredString(left_x, sig_y_title, "L J University")

    # Right signature
    right_x = 3 * w / 4
    c.line(right_x - 70, sig_y_line, right_x + 70, sig_y_line)
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 11)
    c.drawCentredString(right_x, sig_y_label, "Director / Principal")
    c.setFont("Times-Roman", 10)
    c.setFillColor(DARK_GREY)
    c.drawCentredString(right_x, sig_y_title, "L J University")

    # --- Bottom watermark / institute name ---
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 10)
    c.drawCentredString(w / 2, 36, "L J University  \u2022  Ahmedabad")


def _draw_corner_ornaments(c, w, h):
    """Draw small gold diamond ornaments at all four inner border corners."""
    corners = [
        (38, h - 38),
        (w - 38, h - 38),
        (38, 38),
        (w - 38, 38),
    ]
    c.setFillColor(GOLD)
    c.setStrokeColor(GOLD)
    size = 6
    for (cx, cy) in corners:
        p = c.beginPath()
        p.moveTo(cx, cy + size)
        p.lineTo(cx + size, cy)
        p.lineTo(cx, cy - size)
        p.lineTo(cx - size, cy)
        p.close()
        c.drawPath(p, fill=1, stroke=0)
