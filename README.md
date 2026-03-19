# Fortnight Report Generator (DOCX -> PDF)

Generate fortnightly internship reports from a Word template using docxtpl and convert them to PDFs with docx2pdf.

## What It Does

- Uses report_template.docx as the template
- Loads context templates from report_contexts.json
- Builds a context per fortnight (01-15, 15-end of month)
- Stops at 15-03-2026
- Outputs PDFs directly into the reports/ folder

## Requirements

- Python 3.9+
- docxtpl
- docx2pdf (requires Microsoft Word on Windows)

Install:

```bash
pip install docxtpl docx2pdf
```

## Run

```bash
python report_generator.py
```

## Output Naming

PDFs are named like:

```
1272240228_ShrinidhiKumar_jan15-31.pdf
```

## Customize

- Edit report_contexts.json to change tasks/learnings/challenges/plans
- Update report_template.docx to change the layout
- Adjust date range in report_generator.py if needed
