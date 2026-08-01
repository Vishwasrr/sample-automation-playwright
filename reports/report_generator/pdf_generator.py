# import json
#
# from reportlab.lib.units import inch
# from reportlab.platypus import SimpleDocTemplate
# from .sections import cover_page
# from pathlib import Path
#
# from weasyprint import HTML
#
#
# class PDFReport:
#
#     def __init__(self):
#
#         self.config = {
#             "company_name": "My Company",
#             "project_name": "Sample Automation Framework",
#             "environment": "QA",
#             "browser": "Chrome",
#             "inch": inch,
#         }
#
#         with open("reports/report.json") as f:
#             self.data = json.load(f)
#
#     # def generate(self):
#     #
#     #     story = []
#     #
#     #     cover_page(story, self.config)
#     #
#     #     doc = SimpleDocTemplate("reports/Test_Report.pdf")
#     #
#     #     doc.build(story)
#
#     def generate(self):
#
#         build_dir = Path("reports/build")
#
#         html_file = build_dir / "report.html"
#         pdf_file = build_dir / "Test_Report.pdf"
#
#         HTML(filename=str(html_file)).write_pdf(str(pdf_file))
#
#         print(f"PDF generated: {pdf_file}")

from pathlib import Path
from playwright.sync_api import sync_playwright


class PDFGenerator:

    def generate(self):

        build_dir = Path("reports/build").resolve()

        html_file = build_dir / "report.html"
        pdf_file = build_dir / "Test_Report.pdf"

        with sync_playwright() as p:

            browser = p.chromium.launch()

            page = browser.new_page()

            page.goto(html_file.as_uri())

            page.pdf(
                path=str(pdf_file),
                format="A4",
                print_background=True,
                margin={
                    "top": "15mm",
                    "right": "15mm",
                    "bottom": "15mm",
                    "left": "15mm",
                },
            )

            browser.close()

        print(f"PDF generated: {pdf_file}")
