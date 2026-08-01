# Project Guidelines

## Architecture

This is a Selenium-based automation testing project using the Page Object Model (POM) pattern.

- **BaseDriver** (`base/base_driver.py`): Reusable Selenium interactions with waits, screenshots, and logging.
- **Page Objects** (`automation_pages/`): Inherit BaseDriver, contain UI actions using locators.
- **Locators** (`locators/`): Pure classes with XPath strings as attributes.
- **Tests** (`testcases/`): Data-driven pytest tests using softest for soft assertions and Allure for reporting.
- **Utilities** (`utilities/`): Static methods for logging, CSV reading, etc.

Key pattern: Page object methods return `True` for assertion chaining.

## Build and Test

- Install dependencies: `pip install -r requirements.txt`
- Run tests: `python -m pytest testcases/`
- Generate Allure reports: `python -m pytest testcases/ --alluredir=reports/allure_results` then `allure generate reports/allure_results -o reports/allure_reports --clean`
- Serve reports: `allure serve reports/allure_results/`

Agents will attempt to run these commands automatically.

## Conventions

- **Naming**: Page objects PascalCase, locators snake_case XPath attributes, test methods `test_` + snake_case.
- **Locators**: Always use `(By.XPATH, SomeLocators.element)`.
- **Waits**: Use BaseDriver methods with 10-30 second WebDriverWait.
- **Data-driven**: Use `@data(*Utils.read_data_from_csv(PATH))` with `@unpack`.
- **Logging**: `Utils.custom_logger()` to `automation.log`.
- **Imports order**: Standard library → Third-party → Local.
- **Cross-platform**: Check `os.name == "posix"` for paths.

## Potential Pitfalls

- `requirements.txt` may be UTF-16 encoded—re-save as UTF-8 if install fails.
- Chromedriver version mismatch between local (webdriver-manager) and CI (pre-installed).
- Uncomment report cleanup in `conftest.py` for auto-clearing reports.
- Replace `sleep(1)` calls with explicit waits where possible.