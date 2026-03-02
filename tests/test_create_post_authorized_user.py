from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import PostLocators, ProfileLocators
import data


class TestCreatePostAuthorizedUser:

    def test_create_post_authorized_user_post_contains_in_user_profile(self, driver_login_user): # Проверка наличия созданного объявления в профиле пользователя
        driver_login_user.find_element(*PostLocators.CREATE_POST_BUTTON).click() # Нажать на кнопку "Разместить объявление"
        driver_login_user.find_element(*PostLocators.POST_NAME_INPUT).send_keys(data.post_name) # Заполнить поле "Название"
        WebDriverWait(driver_login_user, 3).until(expected_conditions.visibility_of_element_located(PostLocators.CATEGORY_LIST_BUTTON)) # Ожидание выпадающего списка "Категория"
        driver_login_user.find_element(*PostLocators.CATEGORY_LIST_BUTTON).click() # Развернуть выпадающий список "Категория"
        driver_login_user.find_element(*PostLocators.LAST_CATEGORY_BUTTON).click() # Выбрать последнее значение
        driver_login_user.find_element(*PostLocators.CATEGORY_LIST_BUTTON).click() # Свернуть выпадающий список "Категория"
        driver_login_user.find_element(*PostLocators.NOVELTY_RADIO_BUTTON).click() # Установить радиобаттон на значение "Б\У"
        driver_login_user.find_element(*PostLocators.CITY_LIST_BUTTON).click() # Развернуть выпадающий список "Город"
        driver_login_user.find_element(*PostLocators.LAST_CITY_BUTTON).click() # Выбрать последнее значение
        driver_login_user.find_element(*PostLocators.CITY_LIST_BUTTON).click() # Свернуть выпадающий список "Город"
        driver_login_user.find_element(*PostLocators.PRODUCT_DESCRIPTION_TEXTAREA).send_keys(data.product_description) # Заполнить поле "Описание товара"
        driver_login_user.find_element(*PostLocators.PRICE_INPUT).send_keys(data.price) # Заполнить поле "Стоимость"
        driver_login_user.find_element(*PostLocators.POST_BUTTON).click() # Нажать на кнопку "Опубликовать"
        driver_login_user.get(data.profile_page) # Перейти на страницу профиля
        WebDriverWait(driver_login_user, 10).until(expected_conditions.visibility_of_element_located(ProfileLocators.POST_DESCRIPTION_DIV)) # Ожидание описания объявления
        assert driver_login_user.find_element(*ProfileLocators.POST_DESCRIPTION_DIV).text == data.post_name




