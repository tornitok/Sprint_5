import pytest
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

from pages.create_ad_page import CreateAdPage
from pages.log_out_page import LogoutPage
from pages.login_page import LoginPage
from pages.sign_up_page import SignUpPage
from config import URL



@pytest.fixture
def get_chrome_options():
    options = Options()
    return options

@pytest.fixture
def get_web_driver(get_chrome_options):
    driver = webdriver.Chrome(
        options=get_chrome_options,
        service=Service(
            ChromeDriverManager().install()
        )
    )
    return driver

@pytest.fixture
def sign_up_page(get_web_driver):
    get_web_driver.get(URL.BASE_URL)
    yield SignUpPage(get_web_driver)
    get_web_driver.quit()

@pytest.fixture
def login_page(get_web_driver):
    get_web_driver.get(URL.BASE_URL)
    yield LoginPage(get_web_driver)
    get_web_driver.quit()

@pytest.fixture
def log_out_page(get_web_driver):
    get_web_driver.get(URL.BASE_URL)
    yield LogoutPage(get_web_driver)
    get_web_driver.quit()

@pytest.fixture
def create_ad_page(get_web_driver):
    get_web_driver.get(URL.BASE_URL)
    yield CreateAdPage(get_web_driver)
    get_web_driver.quit()