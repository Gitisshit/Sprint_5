from locators import AuthorisationLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import Data


class TestUserLogout:

    def test_user_logout_avatar_not_displayed(self, driver): # Проверка отсутствия аватара пользователя после выхода
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(Data.registered_login) # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_ACCOUNT_BUTTON).click() # Нажать кнопку "Войти"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
        driver.find_element(*AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON).click() # Нажать кнопку "Выйти"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON))  # Ожидание кнопки "Вход и регистрация"
        assert not driver.find_elements(*AuthorisationLocators.AVATAR_BUTTON)

    def test_user_logout_username_not_displayed(self, driver): # Проверка отсутствия имени пользователя после выхода
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT))  # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(Data.registered_login)  # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_ACCOUNT_BUTTON).click()  # Нажать кнопку "Войти"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
        driver.find_element(*AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON).click()  # Нажать кнопку "Выйти"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON))  # Ожидание кнопки "Вход и регистрация"
        assert not driver.find_elements(*AuthorisationLocators.LOGGED_USER_NAME)

    def test_user_logout_create_post_button_displayed(self, driver): # Проверка наличия кнопки "Вход и регистрация" после выхода
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT))  # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(Data.registered_login)  # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_ACCOUNT_BUTTON).click()  # Нажать кнопку "Войти"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
        driver.find_element(*AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON).click()  # Нажать кнопку "Выйти"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON))  # Ожидание кнопки "Вход и регистрация"
        assert driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).is_displayed()
