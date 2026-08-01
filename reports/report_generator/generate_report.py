# from reports.report_generator import PDFReport
#
# PDFReport().generate()


#
# context = parser.get_context()
#
# HTMLGenerator().generate(context)
#
# print("HTML report generated.")


from reports.report_generator.charts import ChartGenerator
from reports.report_generator.parser import ReportParser
from reports.report_generator.html_generator import HTMLGenerator
from reports.report_generator.pdf_generator import PDFGenerator

parser = ReportParser("reports/report.json")


context = parser.get_context()

ChartGenerator().generate_summary_chart(context["summary"])

HTMLGenerator().generate(context)
PDFGenerator().generate()
print("Generating chart...")
ChartGenerator().generate_summary_chart(context["summary"])
print("Chart generation complete.")
