from tkinter.constants import RADIOBUTTON

from selenium.webdriver.common.by import By
from base.base_object import BaseObject
from support.assertions import Assertions
from config import Secrets


class CreateAdPage(BaseObject):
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

    CREATE_AD_BUTTON = (
        By.XPATH,
        "//button[normalize-space(.)='Разместить объявление']"
    )

    AD_NAME_INPUT = (
        By.XPATH,
        "//input[@name='name' and @type='text' and @placeholder='Название']"
    )

    DESCRIPTION_INPUT = (
        By.XPATH,
        "//textarea[@name='description' and @placeholder='Описание товара']"
    )

    PRICE_INPUT = (
        By.XPATH,
        "//input[@name='price']"
    )

    CATEGORY_DROPDOWN = (
        By.XPATH,
        "//div[contains(@class,'dropDownMenu_input')]//button[@type='button']"
    )

    def radio_button(self, text: str):
        return (
            By.XPATH,
            f"//div[@class='radioUnput_shell__Wtdwe'][.//label[normalize-space()='{text}']]"
            "//div[contains(@class,'radioUnput_inputRegular__')]"
        )

    CITY_DROPDOWN = (
        By.XPATH,
        "//div[contains(@class,'dropDownMenu_input')]//button[@type='button']"
    )

    PUBLISH_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Опубликовать']"
    )

    LOGIN_WINDOW = (
        By.XPATH,
        "//form[contains(@class,'popUp_shell__')]//h1[normalize-space()='Чтобы разместить объявление, авторизуйтесь']"
    )


    def __init__(self, driver):
        super().__init__(driver)
        self.assertion = Assertions

    def log_in(self, email=Secrets.USER_EMAIL, password=Secrets.USER_PASSWORD):
        self.click(self.LOGIN_OPEN_BUTTON)
        self.send_keys(self.EMAIL_INPUT, email)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.SIGN_IN_BUTTON)

    def click_create_ad_button(self):
        self.click(self.CREATE_AD_BUTTON)

    def enter_ad_name(self, ad_name="Ноутбук Lenovo"):
        self.send_keys(self.AD_NAME_INPUT, ad_name)

    def enter_description(self, description="Отличный ноутбук для работы"):
        self.send_keys(self.DESCRIPTION_INPUT, description)

    def enter_price(self, price="35000"):
        self.send_keys(self.PRICE_INPUT, price)

    def click_radio_button(self, text):
        self.click(self.radio_button(text))

    def select_category(self):
        self.click(self.CATEGORY_DROPDOWN)

    def select_city(self):
        self.click(self.CITY_DROPDOWN)

    def click_publish_button(self):
        self.click(self.PUBLISH_BUTTON)

    def log_in_window_is_visible(self):
        assert self._is_visible(self.LOGIN_WINDOW), "Аватар пользователя не отображается"


