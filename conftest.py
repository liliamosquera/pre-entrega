
import pytest
from selenium import webdriver
from utils.LoginPage import login


@pytest.fixture
def driver():

    # Configuración de Chrome
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")

    # Crear navegador
    driver = webdriver.Chrome(options = options)


    yield driver

    # Cerrar navegador
    driver.quit()


@pytest.fixture
def login_in_driver(driver):
    login(driver)
    return driver
