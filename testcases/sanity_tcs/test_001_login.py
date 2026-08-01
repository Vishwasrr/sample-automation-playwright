import logging
import os

import allure
import pytest
import softest
from ddt import data, ddt, unpack

from automation_pages.sauce_login import LoginPage
from utilities.utils import Utils


@allure.feature("Login")
@allure.story("Login for sanity check")
@pytest.mark.usefixtures("setup_teardown")
@ddt
class TestLogin(softest.TestCase):
    log = Utils.custom_logger(log_level=logging.INFO)
    PATH = r"testdata\sauce_login.csv"

    if os.name == "posix":  # Unix / Linux / macOS
        PATH = r"testdata/sauce_login.csv"

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.login = LoginPage(self.driver)
        self.utils = Utils()

    @data(*Utils.read_data_from_csv(PATH))
    @unpack
    def test_login_place_order(self, username, password):
        assert self.login.enter_username(username)
        assert self.login.enter_password(password)
        assert self.login.click_on_login()
