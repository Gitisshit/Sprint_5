from locators import AuthorisationLocators
from data import Data, Urls
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from helpers import fake_email, fake_password


class TestUserRegistration:

    def test_user_registration_is_url_correct(self, driver): # Проверка корректности перехода на главную страницу по окончанию регистрации
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON)) # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click() # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(fake_email()) # Ввести в поле "Введите Email" неизвестный для системы Email
        password = fake_password() # Переменная для хранения сгенерированного пароля
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(password) # Ввести пароль из переменной в поле "Пароль"
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(password) # Повторить ввод пароля из переменной в поле "Повторите пароль"
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click() # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON)) # Ожидание кнопки "Выйти"
        assert driver.current_url == Urls.main_page

    def test_user_registration_avatar_is_displayed(self, driver): # Проверка отображения аватара пользователя по окончанию регистрации
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON))  # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT))  # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(fake_email())  # Ввести в поле "Введите Email" неизвестный для системы Email
        password = fake_password()  # Переменная для хранения сгенерированного пароля
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(password)  # Ввести пароль из переменной в поле "Пароль"
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(password)  # Повторить ввод пароля из переменной в поле "Повторите пароль"
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
        assert driver.find_element(*AuthorisationLocators.AVATAR_BUTTON).is_displayed()

    def test_user_registration_username_is_displayed(self, driver): # Проверка отображения дефолтного имени пользователя по окончанию регистрации
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON))  # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT))  # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(fake_email())  # Ввести в поле "Введите Email" неизвестный для системы Email
        password = fake_password()  # Переменная для хранения сгенерированного пароля
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(password)  # Ввести пароль из переменной в поле "Пароль"
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(password)  # Повторить ввод пароля из переменной в поле "Повторите пароль"
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
        assert (driver.find_element(*AuthorisationLocators.LOGGED_USER_NAME).is_displayed()
                and driver.find_element(*AuthorisationLocators.LOGGED_USER_NAME).text == Data.default_username)
