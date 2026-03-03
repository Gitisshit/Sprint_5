from locators import AuthorisationLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import Data
from helpers import fake_email, fake_password


class TestUserRegistrationUncorrectEmailMask:

    def test_user_registration_uncorrect_email_mask_email_div_red_border(self, driver): # Проверка выделения красным поля "Email" при вводе email не по маске
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON)) # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click() # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(fake_email().replace('@','')) # Ввести в поле "Введите Email" Email без символа "@"
        password = fake_password()  # Переменная для хранения сгенерированного пароля
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(password)  # Ввести пароль из переменной в поле "Пароль"
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(password)  # Повторить ввод пароля из переменной в поле "Повторите пароль"
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.EMAIL_DIV, 'class',Data.div_class_error))  # Ожидание изменения атрибута class поля "Введите Email"
        assert driver.find_element(*AuthorisationLocators.EMAIL_DIV).value_of_css_property('border') == Data.border_error_properties

    def test_user_registration_uncorrect_email_mask_password_red_border(self, driver): # Проверка выделения красным поля "Пароль" при вводе email не по маске
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON))  # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT))  # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(fake_email().replace('@', ''))  # Ввести в поле "Введите Email" Email без символа "@"
        password = fake_password()  # Переменная для хранения сгенерированного пароля
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(password)  # Ввести пароль из переменной в поле "Пароль"
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(password)  # Повторить ввод пароля из переменной в поле "Повторите пароль"
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.PASSWORD_DIV, 'class',Data.div_class_error))  # Ожидание изменения атрибута class поля "Пароль"
        assert driver.find_element(*AuthorisationLocators.PASSWORD_DIV).value_of_css_property('border') == Data.border_error_properties

    def test_user_registration_uncorrect_email_mask_repeat_password_red_border(self, driver): # Проверка выделения красным поля "Повторите пароль" при вводе email не по маске
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON))  # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT))  # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(fake_email().replace('@', ''))  # Ввести в поле "Введите Email" Email без символа "@"
        password = fake_password()  # Переменная для хранения сгенерированного пароля
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(password)  # Ввести пароль из переменной в поле "Пароль"
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(password)  # Повторить ввод пароля из переменной в поле "Повторите пароль"
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.REPEAT_PASSWORD_DIV, 'class',Data.div_class_error))  # Ожидание изменения атрибута class поля "Пароль"
        assert driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_DIV).value_of_css_property('border') == Data.border_error_properties

    def test_user_registration_uncorrect_email_mask_tooltip_error(self, driver): # Проверка появления подсказки "Ошибка" при вводе email не по маске
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON))  # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT))  # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(fake_email().replace('@', ''))  # Ввести в поле "Введите Email" Email без символа "@"
        password = fake_password()  # Переменная для хранения сгенерированного пароля
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(password)  # Ввести пароль из переменной в поле "Пароль"
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(password)  # Повторить ввод пароля из переменной в поле "Повторите пароль"
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.ERROR_TOOLTIP))  # Ожидание появления подсказки
        assert driver.find_element(*AuthorisationLocators.ERROR_TOOLTIP).text == Data.email_error_text