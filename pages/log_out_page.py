from selenium.webdriver.common.by import By
from base.base_object import BaseObject
from support.assertions import Assertions
from config import Secrets


class LogoutPage(BaseObject):
    LOGIN_OPEN_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Вход и регистрация']"
        " | //a[normalize-space()='Вход и регистрация']"
        " | //*[@aria-label='Вход и регистрация']"
    )

    EMAIL_INPUT = (
        By.XPATH,
        "//form//input[@type='email' or contains(@name,'email') or contains(@id,'email')]"
    )

    PASSWORD_INPUT = (
        By.XPATH,
        "//form//input[@type='password' and "
        "not(contains(@name,'confirm') or contains(@id,'confirm'))]"
    )

    SIGN_IN_BUTTON = (
        By.XPATH,
        "//button[@type='submit' and normalize-space()='Войти']"
    )

    LOG_OUT_BUTTON = (
        By.XPATH,"//button[normalize-space()='Выйти']"
    )



    def __init__(self, driver):
        super().__init__(driver)
        self.assertion = Assertions

    def log_in(self, email=Secrets.USER_EMAIL, password=Secrets.USER_PASSWORD):
        self.click(self.LOGIN_OPEN_BUTTON)
        self.send_keys(self.EMAIL_INPUT, email)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.SIGN_IN_BUTTON)

    def log_out(self):
        self.click(self.LOG_OUT_BUTTON)

    def login_button_present(self):
        assert self._is_visible(self.LOGIN_OPEN_BUTTON), "Аватар пользователя не отображается"