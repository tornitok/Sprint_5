from selenium.webdriver.common.by import By
from base.base_object import BaseObject
from support.assertions import Assertions
from config import Secrets, URL


class SignUpPage(BaseObject):
    LOGIN_OPEN_BUTTON = (By.XPATH, "//button[normalize-space() = 'Вход и регистрация']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[normalize-space()='Нет аккаунта']")
    EMAIL_INPUT = (By.XPATH, "//input[@name='email'")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='password' and @type='password']")
    CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@name='submitPassword']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[@name='submit']")
    USER_AVATAR = (By.CSS_SELECTOR, "[data-testid='user-avatar'], .user-avatar, .header__user-avatar")
    USER_NAME = (By.XPATH, "//*[normalize-space()='User']")

    def __init__(self, driver):
        super().__init__(driver)
        self.assertion = Assertions

    def click_login_open_button(self):
        self.click(self.LOGIN_OPEN_BUTTON)

    def click_no_account_button(self):
        self.click(self.NO_ACCOUNT_BUTTON)

    def enter_email(self, email="test-auto@ts.ts"):
        self.send_keys(self.EMAIL_INPUT, email)

    def enter_password(self, password='Test1234!'):
        self.send_keys(self.PASSWORD_INPUT, password)
        self.send_keys(self.CONFIRM_PASSWORD_INPUT, password)

    def click_button(self):
        self.click(self.CREATE_ACCOUNT_BUTTON)

    def should_be_logged_in_as_user(self):
        avatar_visible = self._is_visible(self.USER_AVATAR)
        self.assertion.assert_equal(expected=True, actual=avatar_visible)

        actual_name = self.get_text(self.USER_NAME)
        self.assertion.assert_equal(expected="User.", actual=actual_name.strip() if actual_name else actual_name)
