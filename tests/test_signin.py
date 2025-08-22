from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators

class TestSignin:

    _login = "masha_ivanova_29@yandex.ru"
    _passwd = "525525"
    _main_url = "https://stellarburgers.nomoreparties.site/"

    def login(self, driver):
        input_edits = driver.find_elements(By.XPATH, locators.signin_form_input)
        input_edits[0].send_keys(self._login)
        input_edits[1].send_keys(self._passwd)

        driver.find_element(By.XPATH, locators.signin_button_login).click()
        WebDriverWait(driver, 3).until(expected_conditions.url_to_be(self._main_url))


    def test_signin_button(self, driver_signin):

        driver_signin.find_element(By.XPATH, locators.signin_button).click()
        WebDriverWait(driver_signin, 3).until(expected_conditions.url_contains("login"))

        self.login(driver_signin)

        assert driver_signin.find_element(By.XPATH, locators.order_button) is not None
        driver_signin.quit()

    def test_account_button(self, driver_signin):

        driver_signin.find_element(By.XPATH, locators.account_button).click()
        WebDriverWait(driver_signin, 3).until(expected_conditions.url_contains("login"))

        self.login(driver_signin)

        assert driver_signin.find_element(By.XPATH, locators.order_button) is not None
        driver_signin.quit() 

    def test_signin_button_in_register_form(self, driver_registration):

        driver_registration.find_element(By.XPATH, locators.signin_ref_register).click()
        WebDriverWait(driver_registration, 3).until(expected_conditions.url_contains("login"))

        self.login(driver_registration)

        assert driver_registration.find_element(By.XPATH, locators.order_button) is not None
        driver_registration.quit() 


    def test_signin_button_in_forgot_password_form(self, driver_forgot_password):

        driver_forgot_password.find_element(By.XPATH, locators.signin_ref_register).click()
        WebDriverWait(driver_forgot_password, 3).until(expected_conditions.url_contains("login"))

        self.login(driver_forgot_password)

        assert driver_forgot_password.find_element(By.XPATH, locators.order_button) is not None
        driver_forgot_password.quit() 
