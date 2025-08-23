import pytest
import locators
import urls
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

BASE_URL = urls.url_main

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    yield driver
    driver.quit()


@pytest.fixture
def logged_in(driver):
    login = "masha_ivanova_29@yandex.ru"
    passwd = "525525"

    driver.get(BASE_URL.rstrip('/') + '/' + urls.url_login.lstrip('/'))
    input_edits = driver.find_elements(By.XPATH, locators.signin_form_input)
    input_edits[0].send_keys(login)
    input_edits[1].send_keys(passwd)

    driver.find_element(By.XPATH, locators.signin_button_login).click()
    WebDriverWait(driver, 3).until(expected_conditions.url_to_be(BASE_URL))

    return driver

@pytest.fixture
def driver_registration(driver):
    driver.get(BASE_URL.rstrip('/') + '/' + urls.url_register.lstrip('/'))
    return driver

@pytest.fixture
def driver_signin(driver):
    driver.get(BASE_URL)
    return driver

@pytest.fixture
def driver_forgot_password(driver):
    driver.get(BASE_URL.rstrip('/') + '/' + urls.url_forgot_password.lstrip('/'))
    return driver

@pytest.fixture
def driver_account(logged_in):
    return logged_in
