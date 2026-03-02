from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import data
from locators import AuthorisationLocators


class TestUserLogin:

    def test_user_login_is_url_correct(self, driver_login_user): # Проверка корректности перехода на главную страницу после входа
        assert driver_login_user.current_url == data.main_page

    def test_user_login_avatar_is_displayed(self, driver_login_user): # Проверка отображения аватара пользователя после входа
        assert driver_login_user.find_element(*AuthorisationLocators.AVATAR_BUTTON).is_displayed()

    def test_user_login_username_is_displayed(self, driver_login_user): # Проверка отображения дефолтного имени пользователя после входа
        assert (driver_login_user.find_element(*AuthorisationLocators.LOGGED_USER_NAME).is_displayed()
                and driver_login_user.find_element(*AuthorisationLocators.LOGGED_USER_NAME).text == data.default_username)