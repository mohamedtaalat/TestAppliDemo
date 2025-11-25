import time
import unittest
import pytest
from ddt import ddt,file_data
from pages.login_page import LoginPage
@pytest.mark.usefixtures("driver")
@ddt
class TestLogin(unittest.TestCase):
    @file_data("../testdata/login_data.json")
    def test_login(self,username,password):
        login_page = LoginPage(self.driver)
        login_page.login(username,password)
        time.sleep(1)