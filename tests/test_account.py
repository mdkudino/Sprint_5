from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators

class TestAccount:

    _main_url = "https://stellarburgers.nomoreparties.site/"

    def test_account_click(self, driver_account):
        driver_account.find_element(By.XPATH, locators.account_button).click()

        WebDriverWait(driver_account, 3).until(expected_conditions.url_contains("account/profile"))

        assert driver_account.find_element(By.XPATH, locators.save_button) is not None
        driver_account.quit() 

    def test_constructor_click(self, driver_account):
        driver_account.find_element(By.XPATH, locators.account_button).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_contains("account/profile"))

        driver_account.find_element(By.XPATH, locators.constructor_button).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_to_be(self._main_url))

        assert driver_account.find_element(By.XPATH, locators.active_constructor_link) is not None 
        assert driver_account.find_element(By.XPATH, locators.order_button) is not None
        driver_account.quit() 

    def test_logo_click(self, driver_account):
        driver_account.find_element(By.XPATH, locators.account_button).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_contains("account/profile"))

        driver_account.find_element(By.XPATH, locators.logo_link).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_to_be(self._main_url))

        assert driver_account.find_element(By.XPATH, locators.active_constructor_link) is not None 
        assert driver_account.find_element(By.XPATH, locators.order_button) is not None
        driver_account.quit() 
       
    def test_logout(self, driver_account):
        driver_account.find_element(By.XPATH, locators.account_button).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_contains("account/profile"))

        driver_account.find_element(By.XPATH, locators.logout_button).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_contains("login"))
        assert driver_account.find_element(By.XPATH, locators.signin_button_login) is not None
        driver_account.quit() 
       