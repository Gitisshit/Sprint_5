from conftest import driver_success_registration
from locators import AuthorisationLocators
import data


class TestUserRegistration:

    def test_user_registration_is_url_correct(self, driver_success_registration): # Проверка корректности перехода на главную страницу по окончанию регистрации
        assert driver_success_registration.current_url == data.main_page

    def test_user_registration_avatar_is_displayed(self, driver_success_registration): # Проверка отображения аватара пользователя по окончанию регистрации
        assert driver_success_registration.find_element(*AuthorisationLocators.AVATAR_BUTTON).is_displayed()

    def test_user_registration_username_is_displayed(self, driver_success_registration): # Проверка отображения дефолтного имени пользователя по окончанию регистрации
        assert (driver_success_registration.find_element(*AuthorisationLocators.LOGGED_USER_NAME).is_displayed()
                and driver_success_registration.find_element(*AuthorisationLocators.LOGGED_USER_NAME).text == data.default_username)
