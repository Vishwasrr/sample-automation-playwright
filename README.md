# Sauce Demo Playwright Framework

Python pytest automation framework for Sauce Demo using Playwright, Allure, and the existing custom HTML/PDF reporting pipeline.

## What is included

- Playwright browser lifecycle managed from `conftest.py`
- Class-based pytest tests with the existing DDT/CSV data approach
- Page objects under `automation_pages`
- Locator modules under `locators`
- Shared browser helpers under `base/base_driver.py`
- Failure screenshots attached to Allure
- Optional Playwright traces retained on failure
- JSON report generation for the custom HTML/PDF report generator
- Docker and GitLab CI friendly headless execution

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m playwright install chromium
```

On Linux containers or CI, install browser dependencies too:

```bash
python -m playwright install --with-deps chromium
```

## Run tests

```bash
python -m pytest
```

Useful options:

```bash
python -m pytest --browser chromium
python -m pytest --browser firefox
python -m pytest --headed --slowmo 250
python -m pytest --base-url https://www.saucedemo.com/
python -m pytest --pw-trace on
```

The default pytest options in `pytest.ini` generate:

- `reports/report.json`
- `reports/allure_results`
- `reports/playwright_artifacts`

## Generate custom report

```bash
python -m reports.report_generator.generate_report
```

Generated files are written under `reports/build`.

## Allure report

If the Allure CLI is installed:

```bash
allure generate reports/allure_results -o reports/allure_reports --clean
```

The existing `utilities/report_util.py`, zip, mail, and cleanup helpers are preserved for the same post-run workflow.

## Docker

```bash
docker build -t sauce-demo-playwright .
docker run --rm sauce-demo-playwright
```