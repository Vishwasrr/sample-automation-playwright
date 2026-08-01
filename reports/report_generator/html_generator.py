# from jinja2 import Environment, FileSystemLoader
#
#
# class HTMLGenerator:
#
#     def __init__(self):
#         self.env = Environment(loader=FileSystemLoader("reports/templates"))
#
#     def generate(self, context):
#
#         template = self.env.get_template("report.html")
#
#         html = template.render(context)
#
#         with open("reports/report.html", "w", encoding="utf-8") as f:
#             f.write(html)

# =========================================

# from pathlib import Path
#
# from jinja2 import Environment, FileSystemLoader
#
# BASE_DIR = Path(__file__).resolve().parent.parent
# # reports/
#
# TEMPLATE_DIR = BASE_DIR / "templates"
# OUTPUT_FILE = BASE_DIR / "report.html"
#
#
# class HTMLGenerator:
#
#     def __init__(self):
#         self.env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))
#
#     def generate(self, context):
#
#         template = self.env.get_template("report.html")
#
#         html = template.render(context)
#
#         OUTPUT_FILE.write_text(html, encoding="utf-8")


# ==========================================

# from pathlib import Path
# from jinja2 import Environment, FileSystemLoader
#
# BASE_DIR = Path(__file__).resolve().parent.parent
# TEMPLATE_DIR = BASE_DIR / "templates"
#
# print(f"BASE_DIR      : {BASE_DIR}")
# print(f"TEMPLATE_DIR  : {TEMPLATE_DIR}")
# print(f"Exists?       : {TEMPLATE_DIR.exists()}")
# print(f"Files         : {[p.name for p in TEMPLATE_DIR.iterdir()]}")
#
# env = Environment(loader=FileSystemLoader(str(TEMPLATE_DIR)))
#
# template = env.get_template("report.html")


# ==========================================


from pathlib import Path
from jinja2 import Environment, FileSystemLoader

BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = BASE_DIR / "templates"
# OUTPUT_FILE = BASE_DIR / "report.html"

BUILD_DIR = BASE_DIR / "build"
BUILD_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = BUILD_DIR / "report.html"

class HTMLGenerator:

    def __init__(self):
        self.env = Environment(
            loader=FileSystemLoader(str(TEMPLATE_DIR))
        )

    def generate(self, context):
        template = self.env.get_template("report.html")

        html = template.render(context)

        OUTPUT_FILE.write_text(html, encoding="utf-8")
