from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators
import urls

class TestAccount:

    def test_account_click(self, driver_account):
        driver_account.find_element(By.XPATH, locators.account_button).click()

        WebDriverWait(driver_account, 3).until(expected_conditions.url_contains("account/profile"))

        assert driver_account.find_element(By.XPATH, locators.save_button).text == 'Сохранить'

    def test_constructor_click(self, driver_account):
        driver_account.find_element(By.XPATH, locators.account_button).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_contains("account/profile"))

        driver_account.find_element(By.XPATH, locators.constructor_button).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_to_be(urls.url_main))

        assert 'AppHeader_header__link_active' in driver_account.find_element(By.XPATH, locators.active_constructor_link).get_attribute('class')
        assert driver_account.find_element(By.XPATH, locators.order_button).text == 'Оформить заказ'

    def test_logo_click(self, driver_account):
        driver_account.find_element(By.XPATH, locators.account_button).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_contains("account/profile"))

        driver_account.find_element(By.XPATH, locators.logo_link).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_to_be(urls.url_main))

        assert 'AppHeader_header__link_active' in driver_account.find_element(By.XPATH, locators.active_constructor_link).get_attribute('class')
        assert driver_account.find_element(By.XPATH, locators.order_button).text == 'Оформить заказ'
       
    def test_logout(self, driver_account):
        driver_account.find_element(By.XPATH, locators.account_button).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_contains("account/profile"))

        driver_account.find_element(By.XPATH, locators.logout_button).click()
        WebDriverWait(driver_account, 3).until(expected_conditions.url_contains("login"))
        assert driver_account.find_element(By.XPATH, locators.signin_button_login).text == 'Войти'
       