from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class Base:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)

    def wait_until_be_visible(self,locator,path):
        return self.wait.until(EC.visibility_of_element_located((locator,path)))

    def wait_until_element_be_clickable(self,locator,path):
        return self.wait.until(EC.element_to_be_clickable((locator,path)))

    def wait_until_elements_be_visible(self,locator,path):
        return self.wait.until(EC.visibility_of_all_elements_located((locator,path)))