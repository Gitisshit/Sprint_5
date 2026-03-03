from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import Data, Urls
from locators import AuthorisationLocators


class TestUserLogin:

    def test_user_login_is_url_correct(self, driver): # Проверка корректности перехода на главную страницу после входа
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(Data.registered_login) # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_ACCOUNT_BUTTON).click() # Нажать кнопку "Войти"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
        assert driver.current_url == Urls.main_page

    def test_user_login_avatar_is_displayed(self, driver): # Проверка отображения аватара пользователя после входа
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(Data.registered_login) # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_ACCOUNT_BUTTON).click() # Нажать кнопку "Войти"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
        assert driver.find_element(*AuthorisationLocators.AVATAR_BUTTON).is_displayed()

    def test_user_login_username_is_displayed(self, driver): # Проверка отображения дефолтного имени пользователя после входа
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(Data.registered_login) # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_ACCOUNT_BUTTON).click() # Нажать кнопку "Войти"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
        assert (driver.find_element(*AuthorisationLocators.LOGGED_USER_NAME).is_displayed()
                and driver.find_element(*AuthorisationLocators.LOGGED_USER_NAME).text == Data.default_username)
