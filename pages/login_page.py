from selenium.webdriver.common.by import By
from base.base_object import BaseObject
from support.assertions import Assertions
from config import Secrets


class LoginPage(BaseObject):
    # 1) Кнопка «Вход и регистрация» (бывает <button> или <a>)
    LOGIN_OPEN_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Вход и регистрация']"
        " | //a[normalize-space()='Вход и регистрация']"
        " | //*[@aria-label='Вход и регистрация']"
    )


    # 3) Поле e-mail в форме регистрации
    EMAIL_INPUT = (
        By.XPATH,
        "//form//input[@type='email' or contains(@name,'email') or contains(@id,'email')]"
    )

    # 4) Поле пароля (НЕ подтверждение)
    PASSWORD_INPUT = (
        By.XPATH,
        "//form//input[@type='password' and "
        "not(contains(@name,'confirm') or contains(@id,'confirm'))]"
    )

    SIGN_IN_BUTTON = (
        By.XPATH,
        "//button[@type='submit' and normalize-space()='Войти']"
    )

    # 7) Аватар пользователя в шапке
    USER_AVATAR = (
        By.XPATH,
        "//button[contains(@class,'circleSmall')]"
    )

    # 8) Имя пользователя (показывается «User»)
    USER_NAME = (
        By.XPATH,
        "//h3[@class='profileText name' and normalize-space()='User.']"
    )


    def __init__(self, driver):
        super().__init__(driver)
        self.assertion = Assertions

    def click_login_open_button(self):
        self.click(self.LOGIN_OPEN_BUTTON)

    def enter_email(self, email=Secrets.USER_EMAIL):
        self.send_keys(self.EMAIL_INPUT, email)

    def enter_password(self, password=Secrets.USER_PASSWORD):
        self.send_keys(self.PASSWORD_INPUT, password)

    def click_sign_in(self):
        self.click(self.SIGN_IN_BUTTON)

    def should_be_logged_in_as_user(self):
        assert self._is_visible(self.USER_AVATAR), "Аватар пользователя не отображается"
        actual_name = self.get_text(self.USER_NAME).strip()
        self.assertion.assert_equal(expected="User.", actual=actual_name)
