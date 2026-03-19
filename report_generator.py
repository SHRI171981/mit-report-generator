from __future__ import annotations

from datetime import datetime
import calendar
from docxtpl import DocxTemplate
import os
import json
from docx2pdf import convert

def render_report(template_path: str, output_path: str, context: dict) -> None:
	"""Render a docx template to PDF using docxtpl + docx2pdf."""
	temp_docx_path = output_path.replace(".pdf", ".docx")
	doc = DocxTemplate(template_path)
	doc.render(context)
	doc.save(temp_docx_path)
	convert(temp_docx_path, output_path)
	os.remove(temp_docx_path)


_CONTEXT_TEMPLATES_CACHE: list[dict] | None = None


def load_context_templates(file_path: str = "report_contexts.json") -> list[dict]:
	global _CONTEXT_TEMPLATES_CACHE
	if _CONTEXT_TEMPLATES_CACHE is None:
		with open(file_path, "r", encoding="utf-8") as file_handle:
			payload = json.load(file_handle)
			templates = payload.get("templates") if isinstance(payload, dict) else None
			if not isinstance(templates, list) or not templates:
				raise ValueError("Context templates must be a non-empty list")
			_CONTEXT_TEMPLATES_CACHE = templates
	return _CONTEXT_TEMPLATES_CACHE


def build_context(period_index: int, start_date: datetime, end_date: datetime) -> dict:
	periods = load_context_templates()
	period = periods[min(period_index, len(periods) - 1)]
	return {
		"num": period_index + 1,
		"start_date": start_date.strftime("%d-%m-%Y"),
		"end_date": end_date.strftime("%d-%m-%Y"),
		"key_tasks": period["tasks"],
		"key_learnings": period["learnings"],
		"key_challenges": period["challenges"],
		"next_plans": period["plans"],
		"percent": period["percent"],
		"reasoning": period["reasoning"],
	}


if __name__ == "__main__":
	template_path = "report_template.docx"
	date_format = "%d-%m-%Y"

	today = datetime.today()
	max_end_date = datetime(2026, 3, 15)
	year = 2026
	month = 1
	period_index = 0

	while (year, month) <= (today.year, today.month):
		last_day = calendar.monthrange(year, month)[1]
		periods = [
			(datetime(year, month, 1), datetime(year, month, 15)),
			(datetime(year, month, 15), datetime(year, month, last_day)),
		]

		for start_date, end_date in periods:
			if end_date > max_end_date:
				continue
			if start_date <= today:
				context = build_context(period_index, start_date, end_date)
				output_dir = "reports"
				os.makedirs(output_dir, exist_ok=True)
				month_label = start_date.strftime("%b").lower()
				file_name = f"1272240228_ShrinidhiKumar_{month_label}{start_date.day}-{end_date.day}.pdf"
				output_path = f"{output_dir}/{file_name}"
				render_report(template_path, output_path, context)
				period_index += 1

		month += 1
		if month > 12:
			month = 1
			year += 1
