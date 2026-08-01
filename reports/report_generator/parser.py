import json


class ReportParser:

    def __init__(self, json_file):
        with open(json_file, "r", encoding="utf-8") as f:
            self.data = json.load(f)

    def get_context(self):

        summary = self.data["summary"]

        tests = []

        for test in self.data["tests"]:

            raw_name = test["nodeid"].split("::")[-1]

            pretty_name = raw_name.replace("_", " ").replace("-", " ").strip().title()

            duration = round(
                test["setup"]["duration"]
                + test["call"]["duration"]
                + test["teardown"]["duration"],
                2,
            )

            tests.append(
                {
                    "name": pretty_name,
                    "status": test["outcome"].upper(),
                    "duration": duration,
                }
            )

        return {
            "title": "Automation Test Report",
            "project": "Sample Automation Framework",
            "summary": {
                "total": summary.get("total", 0),
                "passed": summary.get("passed", 0),
                "failed": summary.get("failed", 0),
                "skipped": summary.get("skipped", 0),
            },
            "tests": tests,
        }
