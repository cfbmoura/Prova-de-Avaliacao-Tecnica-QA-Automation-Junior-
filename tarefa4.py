from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.google.com")
    wait = WebDriverWait(driver, 10)
    campo_busca = wait.until(
        EC.element_to_be_clickable((By.NAME, "q"))
    )
    campo_busca.send_keys("Selenium WebDriver")
    campo_busca.send_keys(Keys.RETURN)

    resultados = wait.until(
        EC.presence_of_element_located((By.ID, "search"))
    )
    assert resultados.is_displayed()
    assert "Selenium WebDriver" in driver.title
    print("Busca realizada com sucesso!")

finally:
    driver.quit()