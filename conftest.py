from urllib.parse import urlparse

import pytest
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from pages.login_page import SignUpPage
from pages.profile_page import ProfilePage
from pages.workspace_page import WorkspacePage
from config import URL, Secrets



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

# @pytest.fixture
# def profile_page(get_web_driver, auth_token):
#     get_web_driver.get(URL.BASE_URL)
#     parsed = urlparse(URL.BASE_URL)
#     cookie = {
#         "name": "access_token",
#         "value": auth_token,
#         "domain": parsed.hostname,
#         "path": "/"
#     }
#     get_web_driver.add_cookie(cookie)
#     get_web_driver.refresh()
#     get_web_driver.get(URL.PROFILE_PAGE)
#     return ProfilePage(get_web_driver)
#
# @pytest.fixture
# def workspace_page(get_web_driver, auth_token):
#     get_web_driver.get(URL.BASE_URL)
#     parsed = urlparse(URL.BASE_URL)
#     cookie = {
#         "name": "access_token",
#         "value": auth_token,
#         "domain": parsed.hostname,
#         "path": "/"
#     }
#     get_web_driver.add_cookie(cookie)
#     get_web_driver.refresh()
#     get_web_driver.get(URL.WORKSPACE_PAGE)
#     return WorkspacePage(get_web_driver)