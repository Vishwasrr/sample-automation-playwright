from pathlib import Path

REPORTS_DIR = Path(__file__).resolve().parent.parent

BUILD_DIR = REPORTS_DIR / "build"
TEMPLATE_DIR = REPORTS_DIR / "templates"
ASSETS_DIR = REPORTS_DIR / "assets"
BUILD_ASSETS_DIR = BUILD_DIR / "assets"

BUILD_DIR.mkdir(exist_ok=True)
BUILD_ASSETS_DIR.mkdir(parents=True, exist_ok=True)
