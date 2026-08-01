import allure
import pytest
import softest
from ddt import ddt


@allure.feature("Home")
@allure.story("Home for sanity check")
@pytest.mark.usefixtures("setup_teardown")
@ddt
class TestHome(softest.TestCase):
    assert True

    # log = Utils.custom_logger(log_level=logging.INFO)
    # PATH = r"testdata\sauce_login.csv"
    #
    # if os.name == "posix":  # Unix / Linux / macOS
    #     PATH = r"testdata/sauce_login.csv"
    #
    # @pytest.fixture(autouse=True)
    # def class_setup(self):
    #     # self.login = LoginPage(self.driver)
    #     self.home = HomePage(self.driver)
    #     self.utils = Utils()
    #
    # @data(*Utils.read_data_from_csv(PATH))
    # @unpack
    # def test_login(self, username, password):
    #     assert self.home.enter_username(username)
    #     assert self.home.enter_password(password)
    #     assert self.home.click_on_login()
    #     pass

    # @data(*Utils.read_data_from_csv(PATH))
    # @unpack
    # def test_add_to_cart(self):
    #     assert self.home.add_to_cart()
    #     sleep(1)
