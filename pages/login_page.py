from selenium.webdriver.common.by import By

from base.base_file import Base


class LoginPage(Base):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver

    def write_username(self,username):
        self.wait_until_be_visible(
            By.XPATH,
            "//input[@id='username']"
        ).send_keys(username)

    def write_password(self,password):
        self.wait_until_be_visible(
            By.XPATH,
            "//input[@id='password']"
        ).send_keys(password)

    def click_login(self):
        self.wait_until_element_be_clickable(
            By.XPATH,
            "//a[@id='log-in']"
        ).click()

    def login(self,username,password):
        self.write_username(username)
        self.write_password(password)
        self.click_login()


