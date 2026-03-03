from locators import AuthorisationLocators, PostLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import Data


class TestCreatePostUnauthorizedUser:

    def test_create_post_unauthorized_user_popup_registration(self, driver): # Проверка на появление заголовка "Чтобы разместить объявление, авторизуйтесь"
        driver.find_element(*PostLocators.CREATE_POST_BUTTON).click() # Нажать на кнопку "Разместить объявление"
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.POPUP_REGISTRATION)) # Ожидание Popup "Чтобы разместить объявление, авторизуйтесь"
        assert driver.find_element(*AuthorisationLocators.TITLE_REGISTRATION_OFFER).text == Data.registration_offer_title
