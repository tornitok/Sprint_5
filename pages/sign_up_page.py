from uuid import uuid4
from selenium.webdriver.common.by import By
from base.base_object import BaseObject
from support.assertions import Assertions


class SignUpPage(BaseObject):
    # 1) Кнопка «Вход и регистрация» (бывает <button> или <a>)
    LOGIN_OPEN_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Вход и регистрация']"
        " | //a[normalize-space()='Вход и регистрация']"
        " | //*[@aria-label='Вход и регистрация']"
    )

    # 2) Кнопка/ссылка «Нет аккаунта»
    NO_ACCOUNT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Нет аккаунта']"
        " | //a[normalize-space()='Нет аккаунта']"
        " | //*[@aria-label='Нет аккаунта']"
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

    # 5) Подтверждение пароля (если есть)
    CONFIRM_PASSWORD_INPUT = (
        By.XPATH,
        "//form//input[@type='password' and "
        "(contains(@name,'confirm') or contains(@id,'confirm') or @name='submitPassword')]"
    )

    # 6) Кнопка «Создать аккаунт» в форме
    CREATE_ACCOUNT_BUTTON = (
        By.XPATH,
        "//button[@type='submit' and normalize-space()='Создать аккаунт']"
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

    ERROR_MESSAGE = (
        By.CLASS_NAME, "input_span__yWPqB"
    )

    def __init__(self, driver):
        super().__init__(driver)
        self.assertion = Assertions


    def click_login_open_button(self):
        self.click(self.LOGIN_OPEN_BUTTON)


    def click_no_account_button(self):
        self.click(self.NO_ACCOUNT_BUTTON)

    def enter_email(self, email: str | None = None):
        if email is None:
            email = f"autotest+{uuid4().hex[:8]}@example.com"
        self.send_keys(self.EMAIL_INPUT, email)

    def enter_password(self, password: str = 'Test1234!'):
        self.send_keys(self.PASSWORD_INPUT, password)

    def enter_confirm_password(self, password: str = 'Test1234!'):
        self.send_keys(self.CONFIRM_PASSWORD_INPUT, password)

    def click_create_account(self):
        self.click(self.CREATE_ACCOUNT_BUTTON)

    def should_be_logged_in_as_user(self):
        assert self._is_visible(self.USER_AVATAR), "Аватар пользователя не отображается"
        actual_name = self.get_text(self.USER_NAME).strip()
        self.assertion.assert_equal(expected="User.", actual=actual_name)

    def is_error_message_correct(self, message):
        self.assertion.assert_equal(
            expected=message,
            actual=self.get_text(self.ERROR_MESSAGE)
        )