from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import AuthorisationLocators
import data


class TestRegistrationExistingUser:

    def test_registration_existing_user_email_div_red_border(self, driver_registration_existing_user): # Проверка выделения красным поля "Email" при регистрации существующего пользователя
        WebDriverWait(driver_registration_existing_user, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.EMAIL_DIV, 'class',data.div_class_error))  # Ожидание изменения атрибута class поля "Введите Email"
        assert driver_registration_existing_user.find_element(*AuthorisationLocators.EMAIL_DIV).value_of_css_property('border') == data.border_error_properties

    def test_registration_existing_user_password_red_border(self, driver_registration_existing_user): # Проверка выделения красным поля "Email" при регистрации существующего пользователя
        WebDriverWait(driver_registration_existing_user, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.PASSWORD_DIV, 'class',data.div_class_error))  # Ожидание изменения атрибута class поля "Пароль"
        assert driver_registration_existing_user.find_element(*AuthorisationLocators.PASSWORD_DIV).value_of_css_property('border') == data.border_error_properties

    def test_registration_existing_user_repeat_password_red_border(self, driver_registration_existing_user): # Проверка выделения красным поля "Повторите пароль" при регистрации существующего пользователя
        WebDriverWait(driver_registration_existing_user, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.REPEAT_PASSWORD_DIV, 'class',data.div_class_error))  # Ожидание изменения атрибута class поля "Пароль"
        assert driver_registration_existing_user.find_element(*AuthorisationLocators.REPEAT_PASSWORD_DIV).value_of_css_property('border') == data.border_error_properties

    def test_registration_existing_user_tooltip_error(self, driver_registration_existing_user): # Проверка появления подсказки "Ошибка" при регистрации существующего пользователя
        WebDriverWait(driver_registration_existing_user, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.ERROR_TOOLTIP))  # Ожидание появления подсказки
        assert driver_registration_existing_user.find_element(*AuthorisationLocators.ERROR_TOOLTIP).text == data.email_error_text