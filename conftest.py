import os
from pathlib import Path

import allure
import pytest
from playwright.sync_api import sync_playwright

from utilities.utils import Utils


RECIPIENT_LIST = ["vishwasrvibhu@gmail.com", "vishwasrchonu@gmail.com"]
PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_BASE_URL = "https://www.saucedemo.com/"


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        default=os.getenv("BROWSER", "chromium"),
        choices=["chromium", "chrome", "firefox", "webkit", "edge"],
        help="Playwright browser to run. chrome maps to bundled chromium unless --browser-channel is provided.",
    )
    parser.addoption(
        "--browser-channel",
        default=os.getenv("BROWSER_CHANNEL"),
        help="Optional installed browser channel, for example chrome or msedge.",
    )
    parser.addoption("--base-url", default=os.getenv("BASE_URL", DEFAULT_BASE_URL))
    parser.addoption("--headed", action="store_true", default=False)
    parser.addoption("--slowmo", type=int, default=int(os.getenv("SLOW_MO", "0")))
    parser.addoption("--timeout", type=int, default=int(os.getenv("PW_TIMEOUT", "30000")))
    parser.addoption(
        "--pw-trace",
        default=os.getenv("PW_TRACE", "retain-on-failure"),
        choices=["off", "on", "retain-on-failure"],
    )


@pytest.fixture(scope="class", autouse=True)
def browser(request):
    return request.config.getoption("--browser")


@pytest.fixture(scope="class", autouse=False)
def setup_teardown(request, browser):
    log = Utils.custom_logger()
    base_url = request.config.getoption("--base-url")
    headed = request.config.getoption("--headed")
    slow_mo = request.config.getoption("--slowmo")
    timeout = request.config.getoption("--timeout")
    trace_mode = request.config.getoption("--pw-trace")
    channel = request.config.getoption("--browser-channel")

    headless = not headed
    if os.getenv("GITLAB_CI") == "true":
        headless = True

    browser_name = {"chrome": "chromium", "edge": "chromium"}.get(browser, browser)
    launch_options = {
        "headless": headless,
        "slow_mo": slow_mo,
        "args": ["--no-sandbox", "--disable-dev-shm-usage"],
    }
    if channel:
        launch_options["channel"] = channel
    elif browser == "edge":
        launch_options["channel"] = "msedge"

    artifacts_dir = PROJECT_ROOT / "reports" / "playwright_artifacts"
    videos_dir = artifacts_dir / "videos"
    traces_dir = artifacts_dir / "traces"
    screenshots_dir = artifacts_dir / "screenshots"
    for directory in (videos_dir, traces_dir, screenshots_dir):
        directory.mkdir(parents=True, exist_ok=True)

    playwright = sync_playwright().start()
    browser_instance = getattr(playwright, browser_name).launch(**launch_options)
    context = browser_instance.new_context(
        viewport={"width": 1440, "height": 900},
        record_video_dir=str(videos_dir),
        ignore_https_errors=True,
    )
    context.set_default_timeout(timeout)
    context.set_default_navigation_timeout(timeout)

    if trace_mode in {"on", "retain-on-failure"}:
        context.tracing.start(screenshots=True, snapshots=True, sources=True)

    page = context.new_page()
    page.goto(base_url, wait_until="domcontentloaded")

    request.cls.driver = page
    request.cls.page = page
    request.cls.context = context
    request.cls.browser = browser_instance
    request.cls.playwright = playwright
    request.cls._playwright_failed = False

    yield page

    failed = getattr(request.cls, "_playwright_failed", False)
    trace_path = traces_dir / f"{request.cls.__name__}.zip"
    try:
        if trace_mode == "on" or (trace_mode == "retain-on-failure" and failed):
            context.tracing.stop(path=str(trace_path))
            if trace_path.exists():
                allure.attach.file(
                    str(trace_path),
                    name=f"{request.cls.__name__} Playwright trace",
                    attachment_type=allure.attachment_type.ZIP,
                )
        elif trace_mode == "retain-on-failure":
            context.tracing.stop()
    finally:
        context.close()
        browser_instance.close()
        playwright.stop()
        log.warning("\n" + "=" * 80)


def pytest_html_report_title(report):
    report.title = "My Learning"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        test_class = item.cls
        page = getattr(item.instance, "page", None) or getattr(test_class, "page", None)

        if test_class:
            test_class._playwright_failed = True

        if page:
            screenshot = page.screenshot(full_page=True)
            allure.attach(
                screenshot,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG,
            )


@pytest.hookimpl(tryfirst=True)
def pytest_sessionfinish(session, exitstatus):
    # generate_allure_report()

    # zip_path = zip_allure_reports()
    # for recipient in RECIPIENT_LIST:
    #     send_email(zip_path, recipient)
    # print("Allure reports zipped and emailed successfully.")

    # # Clear Allure folders AFTER sending email
    # clear_folder_contents(Path("reports/allure_reports"))
    # clear_folder_contents(Path("reports/allure_results"))
    # zip_path.unlink(missing_ok=True)
    pass