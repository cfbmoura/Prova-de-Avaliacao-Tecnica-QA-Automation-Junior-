from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)
try:
    driver.get("https://forms.gle/USBdJTefgt5BGnqk9")
    campo_nome = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//input[@aria-label='Seu nome']"))
    )
    campo_nome.send_keys("Teste Selenium")
    campo_email = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//input[@aria-label]()_")))
