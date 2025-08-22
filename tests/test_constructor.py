from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators

class TestConstructor:

    def test_sause_click(self, driver_account):
       
        driver_account.find_element(By.XPATH, locators.sause_section).click()
        WebDriverWait(driver_account, 3)
        assert 'tab_tab_type_current' in driver_account.find_element(By.XPATH, locators.sause_tab).get_attribute("class")
        driver_account.quit() 

    def test_fillings_click(self, driver_account):
       
        driver_account.find_element(By.XPATH, locators.fillings_section).click()
        WebDriverWait(driver_account, 3)
        assert 'tab_tab_type_current' in driver_account.find_element(By.XPATH, locators.fillings_tab).get_attribute("class")
        driver_account.quit() 

    def test_bread_click(self, driver_account):
    
        element = driver_account.find_element(By.XPATH, locators.spicy_sause)
        driver_account.execute_script("arguments[0].scrollIntoView();", element)
        WebDriverWait(driver_account, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.spicy_sause)))
        driver_account.find_element(By.XPATH, locators.bread_section).click()
        WebDriverWait(driver_account, 10).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.fluorescent_bread)))
        assert 'tab_tab_type_current' in driver_account.find_element(By.XPATH, locators.bread_tab).get_attribute("class")
        assert 'tab_tab_type_current' not in driver_account.find_element(By.XPATH, locators.sause_tab).get_attribute("class")
        driver_account.quit() 

    

    