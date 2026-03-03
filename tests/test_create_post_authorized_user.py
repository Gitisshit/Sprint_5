from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import PostLocators, AuthorisationLocators, ProfileLocators
import data


class TestCreatePostAuthorizedUser:

    def test_create_post_authorized_user_post_contains_in_user_profile(self, driver): # Проверка наличия созданного объявления в профиле пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_AND_REGISTRATION_BUTTON).click()  # Нажать на кнопку "Вход и регистрация"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.EMAIL_INPUT)) # Ожидание поля "Введите Email"
        driver.find_element(*AuthorisationLocators.EMAIL_INPUT).send_keys(data.Data.registered_login) # Ввести в поле "Введите Email" существующий Email
        driver.find_element(*AuthorisationLocators.PASSWORD_INPUT).send_keys(data.Data.registered_password)  # Ввести пароль существующего пользователя
        driver.find_element(*AuthorisationLocators.LOG_IN_ACCOUNT_BUTTON).click() # Нажать кнопку "Войти"
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthorisationLocators.LOG_OUT_ACCOUNT_BUTTON))  # Ожидание кнопки "Выйти"
        driver.find_element(*PostLocators.CREATE_POST_BUTTON).click() # Нажать на кнопку "Разместить объявление"
        driver.find_element(*PostLocators.POST_NAME_INPUT).send_keys(data.Data.post_name) # Заполнить поле "Название"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(PostLocators.DROPDOWN_BUTTONS)) # Ожидание выпадающего списка "Категория"
        driver.find_elements(*PostLocators.DROPDOWN_BUTTONS)[0].click() # Развернуть выпадающий список "Категория"
        driver.find_elements(*PostLocators.CATEGORY_AND_CITY_BUTTON)[0].click() # Выбрать первое значение
        driver.find_elements(*PostLocators.DROPDOWN_BUTTONS)[0].click() # Свернуть выпадающий список "Категория"
        driver.find_element(*PostLocators.NOVELTY_RADIO_BUTTON).click() # Установить радиобаттон на значение "Б\У"
        driver.find_elements(*PostLocators.DROPDOWN_BUTTONS)[-1].click() # Развернуть выпадающий список "Город"
        driver.find_elements(*PostLocators.CATEGORY_AND_CITY_BUTTON)[-1].click() # Выбрать последнее значение
        driver.find_elements(*PostLocators.DROPDOWN_BUTTONS)[-1].click() # Свернуть выпадающий список "Город"
        driver.find_element(*PostLocators.PRODUCT_DESCRIPTION_TEXTAREA).send_keys(data.Data.product_description) # Заполнить поле "Описание товара"
        driver.find_element(*PostLocators.PRICE_INPUT).send_keys(data.Data.price) # Заполнить поле "Стоимость"
        driver.find_element(*PostLocators.POST_BUTTON).click() # Нажать на кнопку "Опубликовать"
        driver.get(data.Urls.profile_page) # Перейти на страницу профиля
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(ProfileLocators.POST_DESCRIPTION_DIV)) # Ожидание описания объявления
        assert driver.find_element(*ProfileLocators.POST_DESCRIPTION_DIV).text == data.Data.post_name
