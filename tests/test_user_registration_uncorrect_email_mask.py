from conftest import driver_registration_error
from locators import AuthorisationLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import data


class TestUserRegistrationUncorrectEmailMask:

    def test_user_registration_uncorrect_email_mask_email_div_red_border(self, driver_registration_error): # Проверка выделения красным поля "Email" при вводе email не по маске
        WebDriverWait(driver_registration_error, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.EMAIL_DIV, 'class',data.div_class_error))  # Ожидание изменения атрибута class поля "Введите Email"
        assert driver_registration_error.find_element(*AuthorisationLocators.EMAIL_DIV).value_of_css_property('border') == data.border_error_properties

    def test_user_registration_uncorrect_email_mask_password_red_border(self, driver_registration_error): # Проверка выделения красным поля "Пароль" при вводе email не по маске
        WebDriverWait(driver_registration_error, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.PASSWORD_DIV, 'class',data.div_class_error))  # Ожидание изменения атрибута class поля "Пароль"
        assert driver_registration_error.find_element(*AuthorisationLocators.PASSWORD_DIV).value_of_css_property('border') == data.border_error_properties

    def test_user_registration_uncorrect_email_mask_repeat_password_red_border(self, driver_registration_error): # Проверка выделения красным поля "Повторите пароль" при вводе email не по маске
        WebDriverWait(driver_registration_error, 3).until(expected_conditions.text_to_be_present_in_element_attribute(AuthorisationLocators.REPEAT_PASSWORD_DIV, 'class',data.div_class_error))  # Ожидание изменения атрибута class поля "Пароль"
        assert driver_registration_error.find_element(*AuthorisationLocators.REPEAT_PASSWORD_DIV).value_of_css_property('border') == data.border_error_properties

    def test_user_registration_uncorrect_email_mask_tooltip_error(self, driver_registration_error): # Проверка появления подсказки "Ошибка" при вводе email не по маске
        WebDriverWait(driver_registration_error, 3).until(expected_conditions.visibility_of_element_located(AuthorisationLocators.ERROR_TOOLTIP))  # Ожидание появления подсказки
        assert driver_registration_error.find_element(*AuthorisationLocators.ERROR_TOOLTIP).text == data.email_error_text