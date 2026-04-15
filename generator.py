import os
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas as pdf_canvas

import openpyxl
from certificate import draw_certificate, PAGE_W, PAGE_H


def read_names_from_excel(filepath: str) -> list[str]:
    """Read participant names from column A of the first sheet.
    Expects header 'Name' in row 1; data starts from row 2.
    """
    wb = openpyxl.load_workbook(filepath)
    ws = wb.active
    names = []
    for row in ws.iter_rows(min_row=2, max_col=1, values_only=True):
        cell_value = row[0]
        if cell_value and str(cell_value).strip():
            names.append(str(cell_value).strip())
    return names


def generate_certificates(
    names: list[str],
    output_dir: str,
    progress_callback=None
) -> list[str]:
    """Generate one PDF per name, saved in output_dir.
    Returns list of created file paths.
    Calls progress_callback(current, total) if provided.
    """
    os.makedirs(output_dir, exist_ok=True)
    created = []
    total = len(names)

    for idx, name in enumerate(names, start=1):
        safe_name = "".join(c if c.isalnum() or c in " _-" else "_" for c in name)
        filename = os.path.join(output_dir, f"{safe_name}.pdf")

        c = pdf_canvas.Canvas(filename, pagesize=(PAGE_W, PAGE_H))
        draw_certificate(c, name)
        c.save()
        created.append(filename)

        if progress_callback:
            progress_callback(idx, total)

    return created
