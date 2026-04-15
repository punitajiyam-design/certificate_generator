# Certificate Generator — Claude AI Workshop

## Project Overview
A desktop Python application that reads participant names from an Excel file and generates individual PDF certificates for the Claude AI Hands-On Workshop at L J University.

## Workshop Details
- **Event**: Claude AI — Hands-On Workshop
- **Venue**: L J University, Ahmedabad
- **Dates**: 13th April 2026 – 17th April 2026
- **Certificate Type**: Certificate of Participation

## Tech Stack
- **Python 3.x**
- `openpyxl` — read Excel (.xlsx) files
- `reportlab` — generate PDF certificates
- `tkinter` — GUI (built into Python, no install needed)

## Project Structure
```
certificate_generator/
├── main.py            # Tkinter GUI — entry point
├── certificate.py     # ReportLab PDF drawing logic
├── generator.py       # Excel reader + batch PDF generator
├── requirements.txt   # pip dependencies
├── lj_logo.png        # LJ University official logo (downloaded from ljku.edu.in)
├── CLAUDE.md          # This file
└── output/            # Generated PDFs are saved here
```

## How to Run
```bash
pip install -r requirements.txt
python main.py
```

## Excel File Format
| Name             |
|------------------|
| Punita Patel     |
| Amit Shah        |
| ...              |

- Column A = `Name`
- Row 1 = header, data starts from Row 2

## Certificate Design
- **Size**: A4 Landscape (841 x 595 pts)
- **Colors**: Navy `#1B2A5E`, Gold `#C9A84C`, Background `#FAFAF5`
- **Logo**: LJ University logo placed top-left of the header band
- **Header band**: Navy background with gold "CERTIFICATE OF PARTICIPATION" text
- **Body**: Participant name in large bold navy, gold underline, workshop details
- **Footer**: Two signature lines — Workshop Coordinator | Director / Principal
- **Output**: One PDF per participant, filename = `{Name}.pdf`

## Key Functions
| File | Function | Purpose |
|---|---|---|
| `certificate.py` | `draw_certificate(canvas, name)` | Draws full certificate layout on a ReportLab canvas |
| `generator.py` | `read_names_from_excel(filepath)` | Returns list of names from column A (skips header) |
| `generator.py` | `generate_certificates(names, output_dir, progress_callback)` | Batch generates PDFs |
| `main.py` | `App` class | Tkinter GUI window with browse, generate, progress bar, open folder |

## LJ University Logo
- Source: `https://ljku.edu.in/web/image/res.company/1/logo`
- Saved locally as `lj_logo.png` (35 KB)
- Displayed top-left inside the navy header band on each certificate

## Sample Certificate
- A sample certificate for **Punita Patel** is at `output/Punita_Patel.pdf`
