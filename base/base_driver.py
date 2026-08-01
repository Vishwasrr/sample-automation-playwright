import re
from time import sleep, time

import allure
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from utilities.utils import Utils


class LocatorType:
    XPATH = "xpath"
    CSS_SELECTOR = "css selector"
    CSS = "css"
    ID = "id"
    NAME = "name"
    TEXT = "text"
    LINK_TEXT = "link text"
    PARTIAL_LINK_TEXT = "partial link text"


class NoSuchElementException(Exception):
    pass


class BaseDriver:
    log = Utils.custom_logger()

    def __init__(self, driver):
        self.driver = driver
        self.page = driver

    def _attach_screenshot(self, name):
        allure.attach(
            self.page.screenshot(full_page=True),
            name=name,
            attachment_type=allure.attachment_type.PNG,
        )

    def _css_string(self, value):
        return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"') + '"'

    def _selector(self, locator_type, locator_value=None):
        if locator_value is None:
            value = str(locator_type)
            if value.startswith(("xpath=", "css=", "text=", "//", "(//")):
                return value if "=" in value[:8] else f"xpath={value}"
            return value

        locator = str(locator_type).lower()
        value = str(locator_value)

        if locator in {"xpath", "by.xpath"}:
            return value if value.startswith("xpath=") else f"xpath={value}"
        if locator in {"css selector", "css", "by.css_selector"}:
            return value
        if locator in {"id", "by.id"}:
            return f"[id={self._css_string(value)}]"
        if locator in {"name", "by.name"}:
            return f"[name={self._css_string(value)}]"
        if locator in {"link text", "by.link_text"}:
            return f"a:has-text({self._css_string(value)})"
        if locator in {"partial link text", "by.partial_link_text"}:
            escaped = re.escape(value)
            return f"a:has-text(/.*{escaped}.*/)"
        if locator in {"text", "by.text"}:
            return f"text={value}"

        return value

    def _locator(self, locator_type, locator_value=None):
        return self.page.locator(self._selector(locator_type, locator_value))

    def page_scroll(self):
        self.page.keyboard.press("Enter")

    def scroll_to_custom_element(self, locator_type, locator_value):
        locator = self._locator(locator_type, locator_value)
        locator.wait_for(state="visible", timeout=30000)
        locator.scroll_into_view_if_needed(timeout=30000)
        self._attach_screenshot(f"Scrolling to element: {locator_type}, {locator_value}")

    def wait_for_presence_of_all_elements(self, locator_type, locator_value):
        locator = self._locator(locator_type, locator_value)
        locator.first.wait_for(state="attached", timeout=10000)
        self._attach_screenshot(
            f"Waiting for multiple elements to load: {locator_type}, {locator_value}"
        )
        return locator.all()

    def wait_until_element_is_clickable(self, locator_type, locator_value):
        locator = self._locator(locator_type, locator_value)
        locator.wait_for(state="visible", timeout=10000)
        locator.wait_for(state="attached", timeout=10000)
        self._attach_screenshot(
            f"Waiting for the element to be clickable: {locator_type}, {locator_value}"
        )
        return locator

    def wait_and_type(self, locator_type, locator_value, input_text):
        locator = self.wait_until_element_is_clickable(locator_type, locator_value)
        locator.fill(str(input_text))
        self._attach_screenshot(f"Sending keys to element: {locator_type}, {locator_value}")

    def wait_and_click(self, locator_type, locator_value):
        locator = self.wait_until_element_is_clickable(locator_type, locator_value)
        try:
            locator.click(timeout=30000)
            self._attach_screenshot(f"Clicking on element: {locator_type}, {locator_value}")
        except PlaywrightError:
            locator.click(timeout=30000, force=True)
            self._attach_screenshot(
                f"Retrying to click on element: {locator_type}, {locator_value}"
            )

    def wait_and_click_if_visible(self, locator_type, locator_value):
        locator = self._locator(locator_type, locator_value)
        try:
            if locator.is_visible(timeout=30000):
                locator.click()
        except PlaywrightTimeoutError:
            pass

    def wait_and_right_click(self, locator_type, locator_value):
        locator = self.wait_until_element_is_clickable(locator_type, locator_value)
        locator.click(button="right", timeout=40000)
        self._attach_screenshot(f"Right clicking on element: {locator_type}, {locator_value}")

    def js_click(self, locator_type, locator_value):
        locator = self._locator(locator_type, locator_value)
        locator.evaluate("element => element.click()")
        self._attach_screenshot(
            f"Clicking on element using JS: {locator_type}, {locator_value}"
        )

    def js_enter(self, locator_type, locator_value, input_text):
        locator = self._locator(locator_type, locator_value)
        locator.evaluate("(element, value) => element.value = value", str(input_text))
        self._attach_screenshot(f"Sending keys to element: {locator_type}, {locator_value}")

    def select_given_option_from_dropdown(self, locator_type, locator_value, option_text):
        locator = self._locator(locator_type, locator_value)
        locator.select_option(label=str(option_text))
        self._attach_screenshot(
            f"Selecting from dropdown the option: {option_text} -> {locator_type}, {locator_value}"
        )

    def dismiss_alerts(self):
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self._attach_screenshot("Dismissing alert")

    def refresh_browser(self):
        self.page.reload(wait_until="domcontentloaded")
        self._attach_screenshot("Refreshing browser")
        return True

    def scroll_until_element_found(self, locator_type, locator, timeout=50):
        end_time = time() + timeout
        grid_viewport = self._locator(
            "xpath", "//div[@class='ag-body-horizontal-scroll-viewport']"
        )
        try:
            grid_viewport.first.wait_for(state="attached", timeout=timeout * 1000)
        except PlaywrightTimeoutError as exc:
            raise NoSuchElementException("AG Grid horizontal scroll container not found!") from exc

        target = self._locator(locator_type, locator)
        while time() < end_time:
            if target.count() > 0:
                target.first.scroll_into_view_if_needed()
                return target.first
            grid_viewport.first.evaluate("element => element.scrollLeft += 300")
            sleep(0.3)

        raise TimeoutError(f"Element not found after scrolling: {locator}")