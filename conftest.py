import pytest
from selenium import webdriver


@pytest.fixture(scope="function")
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("start-maximized")
    options.add_argument("headless")
    options.add_argument("no-sandbox")
    options.add_argument("disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    driver.get("https://demo.applitools.com/")
    request.cls.driver = driver
    yield driver
    driver.quit()