import logging
from time import sleep

from base.base_driver import BaseDriver, LocatorType
from locators.sauce_home_locators import SauceHomeLocators
from utilities.utils import Utils


class HomePage(BaseDriver):
    log = Utils.custom_logger(log_level=logging.INFO)

    def __init__(self, driver) -> None:
        super().__init__(driver)
        self.driver = driver

    def add_to_cart(self):
        self.wait_and_click(LocatorType.XPATH, SauceHomeLocators.add_to_cart)
        self.log.info("Clicking on add to cart button")
        sleep(1)
        return True

    def enter_username(self, username):
        self.wait_and_type(LocatorType.XPATH, SauceHomeLocators.username, username)
        self.log.info(f"Entering username: {username}")
        sleep(1)
        return True

    def enter_password(self, password):
        self.wait_and_type(LocatorType.XPATH, SauceHomeLocators.password, password)
        self.log.info(f"Entering password: {password}")
        sleep(1)
        return True

    def click_on_login(self):
        self.wait_and_click(LocatorType.XPATH, SauceHomeLocators.login)
        self.log.info("Clicking on login button")
        sleep(1)
        return True