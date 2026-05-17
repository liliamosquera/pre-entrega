from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

pytest.fixture
def driver_logged(login_driver):
    driver = login_driver 
    return driver

def test_inventory_title(login_in_driver):
    titulo = login_in_driver.title
    assert titulo == "Swag Labs", " El titulo de la pagina a la que se accede no ews corecto"

def test_producto_visibles(login_in_driver):
    productos = login_in_driver.find_elements(By.CLASS_NAME,"inventory_item")
    assert len(productos)> 0

def test_ui_elements(login_in_driver):
    menu=login_in_driver.find_element(By.ID,"react-burger-menu-btn")
    filtro = login_in_driver.find_element(By.CLASS_NAME, "product_sort_container")

    assert menu.is_displayed(), "El icono del menu no esta presente en la pagina"
    assert filtro.is_displayed(),"El filtro del catalogo no esta presente en la pagina"
          