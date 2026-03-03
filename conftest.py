import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import ChromiumOptions
from data import Urls


@pytest.fixture(scope="function")
def driver(): # Фикстура драйвера браузера
    options = ChromiumOptions()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options) # Открыть браузер Chrome
    driver.get(Urls.main_page) # Открыть главную страницу
    yield driver # Выполнение проверки
    driver.quit() # Закрыть браузер
