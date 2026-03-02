from locators import AuthorisationLocators, PostLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import data


class TestCreatePostUnauthorizedUser:

    def test_create_post_unauthorized_user_popup_registration(self, driver_without_authorization): # Проверка на появление заголовка "Чтобы разместить объявление, авторизуйтесь"
        driver_without_authorization.find_element(*PostLocators.CREATE_POST_BUTTON).click()
        WebDriverWait(driver_without_authorization, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.POPUP_REGISTRATION))
        assert driver_without_authorization.find_element(*AuthorisationLocators.TITLE_REGISTRATION_OFFER).text == data.registration_offer_title