import logging
from time import sleep, time

from base.base_driver import BaseDriver, LocatorType
from locators.sauce_login_locators import SauceLoginLocators
from utilities.utils import Utils


class LoginPage(BaseDriver):
    log = Utils.custom_logger(log_level=logging.INFO)

    def __init__(self, driver) -> None:
        super().__init__(driver)
        self.driver = driver

    def enter_username(self, username):
        self.wait_and_type(LocatorType.XPATH, SauceLoginLocators.username, username)
        self.log.info(f"Entering username: {username}")
        sleep(1)
        return True

    def enter_password(self, password):
        self.wait_and_type(LocatorType.XPATH, SauceLoginLocators.password, password)
        self.log.info(f"Entering password: {password}")
        sleep(1)
        return True

    def click_on_login(self):
        self.wait_and_click(LocatorType.XPATH, SauceLoginLocators.login)
        self.log.info("Clicking on login button")
        sleep(1)
        return True

    def click_ok_on_pop_up(self):
        sleep(5)
        return True

    def refresh_browser_until_status_online(self):
        online_status_button_xpath = (
            "(//div[text()='Sosuv Lab']/ancestor::div[contains(@class,"
            "'header')]/following-sibling::app-top-right-menu//div)[position()=2]"
        )
        locator = self._locator(LocatorType.XPATH, online_status_button_xpath)
        locator.wait_for(state="visible", timeout=30000)

        end_time = time() + 300
        online_status_button_color = locator.get_attribute("class") or ""
        print(online_status_button_color)

        while "green" not in online_status_button_color and time() < end_time:
            self.page.reload(wait_until="domcontentloaded")
            sleep(5)
            locator.wait_for(state="visible", timeout=30000)
            online_status_button_color = locator.get_attribute("class") or ""

        return "green" in online_status_button_color