import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import AuthorisationLocators
from helpers import fake_email, fake_password
from selenium.webdriver.chrome.options import ChromiumOptions
import data



@pytest.fixture(scope="function")
def driver_without_authorization(): # Фикстура без авторизации
    options = ChromiumOptions()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options) # Открыть браузер Chrome
    driver.get(data.main_page) # Открыть главную страницу
    yield driver # Выполнение проверки
    driver.quit() # Закрыть браузер

@pytest.fixture(scope="function")
def driver_success_registration(): # Фикстура успешной регистрации нового пользователя
    options = ChromiumOptions()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options) # Открыть браузер Chrome
    driver.get(data.main_page) # Открыть главную страницу
    driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click() # Нажать на кнопку "Вход и регистрация"
    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON)) # Ожидание кнопки "Нет аккаунта"
    driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click() # Нажать на кнопку "Нет аккаунта"
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
    driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(fake_email()) # Ввести в поле "Введите Email" неизвестный для системы Email
    password = fake_password() # Переменная для хранения сгенерированного пароля
    driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(password) # Ввести пароль из переменной в поле "Пароль"
    driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(password) # Повторить ввод пароля из переменной в поле "Повторите пароль"
    driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click() # Нажать на кнопку "Создать аккаунт"
    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON)) # Ожидание кнопки "Выйти"
    yield driver # Выполнение проверки
    driver.quit() # Закрыть браузер

@pytest.fixture(scope="function")
def driver_registration_error(): # Фикстура провальной регистрации нового пользователя
    options = ChromiumOptions()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options) # Открыть браузер Chrome
    driver.get(data.main_page) # Открыть главную страницу
    driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click() # Нажать на кнопку "Вход и регистрация"
    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON)) # Ожидание кнопки "Нет аккаунта"
    driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click() # Нажать на кнопку "Нет аккаунта"
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
    driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(fake_email().replace('@','')) # Ввести в поле "Введите Email" Email без символа "@"
    password = fake_password()  # Переменная для хранения сгенерированного пароля
    driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(password)  # Ввести пароль из переменной в поле "Пароль"
    driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(password)  # Повторить ввод пароля из переменной в поле "Повторите пароль"
    driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
    yield driver # Выполнение проверки
    driver.quit() # Закрыть браузер

@pytest.fixture(scope="function")
def driver_registration_existing_user(): # Фикстура регистрации существующего пользователя
    options = ChromiumOptions()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options) # Открыть браузер Chrome
    driver.get(data.main_page) # Открыть главную страницу
    driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click() # Нажать на кнопку "Вход и регистрация"
    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.NO_ACCOUNT_BUTTON)) # Ожидание кнопки "Нет аккаунта"
    driver.find_element(*AuthorisationLocators.NO_ACCOUNT_BUTTON).click() # Нажать на кнопку "Нет аккаунта"
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
    driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(data.registered_login) # Ввести в поле "Введите Email" существующий Email
    driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(data.registered_password)  # Ввести пароль существующего пользователя
    driver.find_element(*AuthorisationLocators.REPEAT_PASSWORD_INPUT).send_keys(data.registered_password)  # Повторить ввод пароля существующего пользователя
    driver.find_element(*AuthorisationLocators.CREATE_ACCOUNT_BUTTON).click()  # Нажать на кнопку "Создать аккаунт"
    yield driver # Выполнение проверки
    driver.quit() # Закрыть браузер

@pytest.fixture(scope="function")
def driver_login_user(): # Фикстура login пользователя
    options = ChromiumOptions()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options) # Открыть браузер Chrome
    driver.get(data.main_page) # Открыть главную страницу
    driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click() # Нажать на кнопку "Вход и регистрация"
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
    driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(data.registered_login) # Ввести в поле "Введите Email" существующий Email
    driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(data.registered_password)  # Ввести пароль существующего пользователя
    driver.find_element(*AuthorisationLocators.LOG_IN_ACCOUNT_BUTTON).click() # Нажать кнопку "Войти"
    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
    yield driver # Выполнение проверки
    driver.quit() # Закрыть браузер

@pytest.fixture(scope="function")
def driver_logout_user(): # Фикстура logout пользователя
    options = ChromiumOptions()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options) # Открыть браузер Chrome
    driver.get(data.main_page) # Открыть главную страницу
    driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click() # Нажать на кнопку "Вход и регистрация"
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
    driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(data.registered_login) # Ввести в поле "Введите Email" существующий Email
    driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(data.registered_password)  # Ввести пароль существующего пользователя
    driver.find_element(*AuthorisationLocators.LOG_IN_ACCOUNT_BUTTON).click() # Нажать кнопку "Войти"
    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
    driver.find_element(*AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON).click() # Нажать кнопку "Выйти"
    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON))  # Ожидание кнопки "Вход и регистрация"
    yield driver # Выполнение проверки
    driver.quit() # Закрыть браузер