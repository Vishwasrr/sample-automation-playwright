# import json
# from reportlab.lib.styles import getSampleStyleSheet
# from reportlab.platypus import SimpleDocTemplate, Paragraph

# # Read pytest JSON
# with open("reports/report.json", "r") as f:
#     data = json.load(f)

# summary = data["summary"]

# doc = SimpleDocTemplate("reports/Test_Report.pdf")
# styles = getSampleStyleSheet()

# elements = []

# elements.append(Paragraph("<b>Automation Test Report</b>", styles["Title"]))
# elements.append(
#     Paragraph(f"Total Tests : {summary['total']}", styles["BodyText"]))
# elements.append(
#     Paragraph(f"Passed      : {summary['passed']}", styles["BodyText"]))
# elements.append(
#     Paragraph(f"Failed      : {summary.get('failed', 0)}", styles["BodyText"]))
# elements.append(
#     Paragraph(f"Skipped     : {summary.get('skipped', 0)}", styles["BodyText"]))

# doc.build(elements)

# print("PDF generated successfully.")

from reports.report_generator import PDFReport

PDFReport().generate()
