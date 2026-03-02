from selenium.webdriver.common.by import By


class AuthorisationLocators:
    LOG_IN_AND_REGISTRATION_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']") # Главная, кнопка "Вход и регистрация"
    POPUP_REGISTRATION = (By.XPATH, '//div[@id="root"]/div/div[2]/div[5]/form') # Popup "Зарегистрироваться"\"Войти"
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']") # Popup "Зарегистрироваться"\"Войти", кнопка "Нет аккаунта"
    EMAIL_INPUT = (By.CSS_SELECTOR, '.input_inputStandart__JweLZ[name="email"]')  # Popup "Зарегистрироваться"\"Войти", поле "Введите Email"
    EMAIL_DIV = (By.XPATH, '//form/div[2]/div[1]/div/div')  # Popup "Зарегистрироваться"\"Войти", блок ввода email
    ERROR_TOOLTIP = (By.XPATH, '//form/div[2]/div[1]/span') # Popup "Зарегистрироваться"\"Войти", блок ввода email, подсказка о наличии ошибки ввода
    PASSWORD_INPUT = (By.CSS_SELECTOR, '.input_inputStandart__JweLZ[name="password"]')  # Popup "Зарегистрироваться"\"Войти", поле "Пароль"
    PASSWORD_DIV = (By.XPATH,'//form/div[2]/div[2]/div/div')  # Popup "Зарегистрироваться"\"Войти", блок ввода пароля
    REPEAT_PASSWORD_INPUT = (By.CSS_SELECTOR, '.input_inputStandart__JweLZ[name="submitPassword"]')  # Popup "Зарегистрироваться"\"Войти", поле "Повторите пароль"
    REPEAT_PASSWORD_DIV = (By.XPATH, '//div[@id="root"]/div/div[2]/div/form/div[2]/div[3]/div/div')  # Popup "Зарегистрироваться"\"Войти", блок повторного ввода пароля
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']") # Popup "Зарегистрироваться"\"Войти", кнопка "Создать аккаунт"
    LOG_IN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти']")  # Popup "Зарегистрироваться"\"Войти", кнопка "Войти"
    AVATAR_BUTTON = (By.CLASS_NAME, 'circleSmall') # Аватар зарегистрированного пользователя
    LOGGED_USER_NAME = (By.CLASS_NAME, 'profileText') # Дефолтное имя зарегистрированного пользователя
    LOG_OUT_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Выйти']") # Кнопка "Выйти"
    TITLE_REGISTRATION_OFFER = (By.XPATH,'//form/div/h1') # Popup Заголовок "Чтобы разместить объявление, авторизуйтесь"

class PostLocators:
    CREATE_POST_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")  # Кнопка "Разместить объявление"
    POST_NAME_INPUT = (By.CSS_SELECTOR, '.input_inputStandart__JweLZ[name="name"]') # Форма создания объявления, поле "Название"
    CATEGORY_LIST_BUTTON = (By.XPATH, '//form/div[2]/div[2]/div[1]/button') # Форма создания объявления, выпадающий список "Категория"
    LAST_CATEGORY_BUTTON = (By.XPATH, '//form/div[2]/div[2]/div[2]/button[last()]') # Форма создания объявления, выпадающий список "Категория", последнее значение
    NOVELTY_RADIO_BUTTON = (By.CLASS_NAME, 'radioUnput_inputActive__eC-HY') # Форма создания объявления, радиобаттоны новизны
    CITY_LIST_BUTTON = (By.XPATH, '//form/div[3]/div[1]/button') # Форма создания объявления, выпадающий список "Город"
    LAST_CITY_BUTTON = (By.XPATH, '//form/div[3]/div[2]/button[last()]') # Форма создания объявления, выпадающий список "Город", последнее значение
    PRODUCT_DESCRIPTION_TEXTAREA = (By.CSS_SELECTOR, '.textarea_inputStandart__IoNxq[name="description"]') # Форма создания объявления, поле "Описание товара"
    PRICE_INPUT = (By.CSS_SELECTOR, '.input_inputStandart__JweLZ[name="price"]') # Форма создания объявления, поле "Стоимость"
    POST_BUTTON = (By.XPATH,"//button[text()='Опубликовать']") # Форма создания объявления, поле "Опубликовать"


class ProfileLocators:
    POST_DESCRIPTION_DIV = (By.XPATH, '//div[@class="card"][last()]/div/div/h2')  # Профиль пользователя, заголовок последнего объявления