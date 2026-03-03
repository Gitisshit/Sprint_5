from selenium.webdriver.common.by import By


class AuthorisationLocators:
    LOG_IN_AND_REGISTRATION_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']") # Главная, кнопка "Вход и регистрация"
    POPUP_REGISTRATION = (By.CSS_SELECTOR, '.popUp_titleRow__M7tGg') # Popup "Зарегистрироваться"\"Войти"
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']") # Popup "Зарегистрироваться"\"Войти", кнопка "Нет аккаунта"
    EMAIL_INPUT = (By.CSS_SELECTOR, '.input_inputStandart__JweLZ[name="email"]')  # Popup "Зарегистрироваться"\"Войти", поле "Введите Email"
    EMAIL_DIV = (By.XPATH, '//input[@name="email"]/parent::div')  # Popup "Зарегистрироваться"\"Войти", блок ввода email
    ERROR_TOOLTIP = (By.XPATH, '//div[@class="popUp_inputColumn__RgD8n"]/div/span') # Popup "Зарегистрироваться"\"Войти", блок ввода email, подсказка о наличии ошибки ввода
    PASSWORD_INPUT = (By.CSS_SELECTOR, '.input_inputStandart__JweLZ[name="password"]')  # Popup "Зарегистрироваться"\"Войти", поле "Пароль"
    PASSWORD_DIV = (By.XPATH,'//div[@class="input_inputError__fLUP9"]')  # Popup "Зарегистрироваться"\"Войти", блок ввода пароля
    REPEAT_PASSWORD_INPUT = (By.CSS_SELECTOR, '.input_inputStandart__JweLZ[name="submitPassword"]')  # Popup "Зарегистрироваться"\"Войти", поле "Повторите пароль"
    REPEAT_PASSWORD_DIV = (By.XPATH, '//div[@class="popUp_inputColumn__RgD8n"]/div[last()]/div/div')  # Popup "Зарегистрироваться"\"Войти", блок повторного ввода пароля
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']") # Popup "Зарегистрироваться"\"Войти", кнопка "Создать аккаунт"
    LOG_IN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти']")  # Popup "Зарегистрироваться"\"Войти", кнопка "Войти"
    AVATAR_BUTTON = (By.CLASS_NAME, 'circleSmall') # Аватар зарегистрированного пользователя
    LOGGED_USER_NAME = (By.CLASS_NAME, 'profileText') # Дефолтное имя зарегистрированного пользователя
    LOG_OUT_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Выйти']") # Кнопка "Выйти"
    TITLE_REGISTRATION_OFFER = (By.XPATH,'//form/div/h1') # Popup Заголовок "Чтобы разместить объявление, авторизуйтесь"

class PostLocators:
    CREATE_POST_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")  # Кнопка "Разместить объявление"
    POST_NAME_INPUT = (By.CSS_SELECTOR, '.input_inputStandart__JweLZ[name="name"]') # Форма создания объявления, поле "Название"
    DROPDOWN_BUTTONS = (By.CSS_SELECTOR, '.dropDownMenu_arrowDown__pfGL1.dropDownMenu_noDefault__wSKsP') # Форма создания объявления, кнопки разворачивания списков "Категория" и "Город"
    CATEGORY_AND_CITY_BUTTON = (By.CLASS_NAME, 'dropDownMenu_btn__o8ARs.dropDownMenu_noDefault__wSKsP') # Форма создания объявления, кнопки выбора значения списков "Категория" и "Город"
    NOVELTY_RADIO_BUTTON = (By.CLASS_NAME, 'radioUnput_inputActive__eC-HY') # Форма создания объявления, радиобаттоны новизны
    PRODUCT_DESCRIPTION_TEXTAREA = (By.CSS_SELECTOR, '.textarea_inputStandart__IoNxq[name="description"]') # Форма создания объявления, поле "Описание товара"
    PRICE_INPUT = (By.CSS_SELECTOR, '.input_inputStandart__JweLZ[name="price"]') # Форма создания объявления, поле "Стоимость"
    POST_BUTTON = (By.XPATH,"//button[text()='Опубликовать']") # Форма создания объявления, поле "Опубликовать"

class ProfileLocators:
    POST_DESCRIPTION_DIV = (By.XPATH, '//div[@class="card"][last()]//div/h2')  # Профиль пользователя, заголовок последнего объявления
