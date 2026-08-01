import subprocess
from pathlib import Path


def generate_allure_report():
    result_dir = Path("reports/allure_results")
    report_dir = Path("reports/allure_reports")

    # project root = atlas_automation
    PROJECT_ROOT = Path(__file__).resolve().parents[1]

    print(PROJECT_ROOT)
    result_dir = PROJECT_ROOT / "reports" / "allure_results"
    report_dir = PROJECT_ROOT / "reports" / "allure_reports"

    print(f"[DEBUG] PROJECT_ROOT = {PROJECT_ROOT}")
    print(f"[DEBUG] result_dir   = {result_dir} (exists={result_dir.exists()})")
    print(f"[DEBUG] report_dir   = {report_dir}")

    if not result_dir.exists():
        print("Allure results not found, skipping report generation")
        return

    print("allure", "generate", str(result_dir),
          "-o", str(report_dir), "--clean")
    subprocess.run(
        [
            "allure",
            "generate",
            str(result_dir),
            "-o",
            str(report_dir),
            "--clean"
        ],
        check=True
    )
