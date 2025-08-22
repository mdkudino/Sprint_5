import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import login_generator
import locators

class TestRegistration:

    @pytest.mark.parametrize("passwd_len", [6, 7, 10, 20])
    def test_registration_valid_name(self, driver_registration, passwd_len):
        name = login_generator.generate_random_string()
        login = login_generator.generate_login()
        password = login_generator.generate_password(passwd_len)

        input_edits = driver_registration.find_elements(By.XPATH, locators.register_form_input)
        input_edits[0].send_keys(name)
        input_edits[1].send_keys(login)
        input_edits[2].send_keys(password)

        driver_registration.find_element(By.XPATH, locators.register_button).click()

        WebDriverWait(driver_registration, 3).until(expected_conditions.url_contains("login"))

        assert len(driver_registration.find_elements(By.XPATH, locators.register_form_input)) == 2
        assert driver_registration.find_element(By.XPATH, locators.signin_button_login) is not None
        driver_registration.quit() 


    @pytest.mark.parametrize("passwd_len", [6, 7])
    def test_registration_empty_name(self, driver_registration, passwd_len):

        login = login_generator.generate_login()
        password = login_generator.generate_password(passwd_len)
        input_edits = driver_registration.find_elements(By.XPATH, locators.register_form_input)
        input_edits[1].send_keys(login)
        input_edits[2].send_keys(password)

        driver_registration.find_element(By.XPATH, locators.register_button).click()
        WebDriverWait(driver_registration, 3)

        assert 'register' in driver_registration.current_url 
        driver_registration.quit() 

    @pytest.mark.parametrize("passwd_len", [1, 2, 3, 4, 5])
    def test_registration_short_password(self, driver_registration, passwd_len):

        name = login_generator.generate_random_string()
        login = login_generator.generate_login()
        password = login_generator.generate_password(passwd_len)
        input_edits = driver_registration.find_elements(By.XPATH, locators.register_form_input)
        input_edits[0].send_keys(name)
        input_edits[1].send_keys(login)
        input_edits[2].send_keys(password)

        driver_registration.find_element(By.XPATH, locators.register_button).click()
        WebDriverWait(driver_registration, 3)

        assert 'register' in driver_registration.current_url
        assert driver_registration.find_element(By.XPATH, locators.incorrect_passwd_label) is not None
        driver_registration.quit() 