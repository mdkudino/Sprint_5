import pytest
import locators
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

@pytest.fixture
def driver_registration():
    url = "https://stellarburgers.nomoreparties.site/register"
    driver = webdriver.Chrome()
    driver.get(url)

    return driver

@pytest.fixture
def driver_signin():
    url = "https://stellarburgers.nomoreparties.site"
    driver = webdriver.Chrome()
    driver.get(url)

    return driver

@pytest.fixture
def driver_forgot_password():
    url = "https://stellarburgers.nomoreparties.site/forgot-password"
    driver = webdriver.Chrome()
    driver.get(url)

    return driver

@pytest.fixture
def driver_account():
    login = "masha_ivanova_29@yandex.ru"
    passwd = "525525"
    main_url = "https://stellarburgers.nomoreparties.site/"
    url = "https://stellarburgers.nomoreparties.site/login"
    driver = webdriver.Chrome()
    driver.get(url)

    input_edits = driver.find_elements(By.XPATH, locators.signin_form_input)
    input_edits[0].send_keys(login)
    input_edits[1].send_keys(passwd)

    driver.find_element(By.XPATH, locators.signin_button_login).click()
    WebDriverWait(driver, 3).until(expected_conditions.url_to_be(main_url))

    return driver
