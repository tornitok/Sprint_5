from selenium.webdriver.common.by import By


class Locators:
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
        By.XPATH, "//button[normalize-space()='Выйти']"
    )