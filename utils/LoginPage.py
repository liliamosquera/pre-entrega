from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def login(driver):
    driver.get("https://www.saucedemo.com/")

    # Ingresar usuario
    usuario = driver.find_element(By.ID, "user-name")
    usuario.send_keys("standard_user")

    # Ingresar contraseña
    password = driver.find_element(By.ID, "password")
    password.send_keys("secret_sauce")

    # Click en login
    boton = driver.find_element(By.ID, "login-button")
    boton.click()

    # Esperar a que cargue el inventario
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item"))
    )
driver = webdriver.Chrome()

print("Login exitoso")

driver = webdriver.Chrome()

login(driver)

driver.quit()





