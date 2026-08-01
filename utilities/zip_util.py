import zipfile
from pathlib import Path


def zip_allure_reports():
    reports_dir = Path("reports")
    zip_path = reports_dir / "allure_reports.zip"

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for folder_name in ["allure_reports", "allure_results"]:
            folder_path = reports_dir / folder_name
            if folder_path.exists():
                for file in folder_path.rglob("*"):
                    zipf.write(file, file.relative_to(reports_dir))

    return zip_path
