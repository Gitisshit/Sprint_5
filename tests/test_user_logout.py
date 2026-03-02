from locators import AuthorisationLocators


class TestUserLogout:

    def test_user_logout_avatar_not_displayed(self, driver_logout_user): # Проверка отсутствия аватара пользователя после выхода
        assert not driver_logout_user.find_elements(*AuthorisationLocators.AVATAR_BUTTON)

    def test_user_logout_username_not_displayed(self, driver_logout_user): # Проверка отсутствия имени пользователя после выхода
        assert not driver_logout_user.find_elements(*AuthorisationLocators.LOGGED_USER_NAME)

    def test_user_logout_create_post_button_displayed(self, driver_logout_user): # Проверка наличия кнопки "Вход и регистрация" после выхода
        assert driver_logout_user.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).is_displayed()