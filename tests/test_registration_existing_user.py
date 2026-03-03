from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import AuthorisationLocators
from data import Data


class TestRegistrationExistingUser:

    def test_registration_existing_user_email_div_red_border(self, driver): # Проверка выделения красным поля "Email" при регистрации существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON)) # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click() # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(Data.registered_login) # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(Data.registered_password)  # Повторить ввод пароля существующего пользователя
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.EMAIL_DIV, 'class',Data.div_class_error))  # Ожидание изменения атрибута class поля "Введите Email"
        assert driver.find_element(*AuthorisationLocators.EMAIL_DIV).value_of_css_property('border') == Data.border_error_properties

    def test_registration_existing_user_password_red_border(self, driver): # Проверка выделения красным поля "Email" при регистрации существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON))  # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT))  # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(Data.registered_login)  # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(Data.registered_password)  # Повторить ввод пароля существующего пользователя
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.PASSWORD_DIV, 'class',Data.div_class_error))  # Ожидание изменения атрибута class поля "Пароль"
        assert driver.find_element(*AuthorisationLocators.PASSWORD_DIV).value_of_css_property('border') == Data.border_error_properties

    def test_registration_existing_user_repeat_password_red_border(self, driver): # Проверка выделения красным поля "Повторите пароль" при регистрации существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON))  # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT))  # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(Data.registered_login)  # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(Data.registered_password)  # Повторить ввод пароля существующего пользователя
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.REPEAT_PASSWORD_DIV, 'class',Data.div_class_error))  # Ожидание изменения атрибута class поля "Пароль"
        assert driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_DIV).value_of_css_property('border') == Data.border_error_properties

    def test_registration_existing_user_tooltip_error(self, driver): # Проверка появления подсказки "Ошибка" при регистрации существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON))  # Ожидание кнопки "Нет аккаунта"
        driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT))  # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(Data.registered_login)  # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(Data.registered_password)  # Повторить ввод пароля существующего пользователя
        driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.ERROR_TOOLTIP))  # Ожидание появления подсказки
        assert driver.find_element(*AuthorisationLocators.ERROR_TOOLTIP).text == Data.email_error_text
