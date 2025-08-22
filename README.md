# Sprint\_5 — UI-автотесты для учебного сервиса «Доска»

Ниже — полностью готовый каркас проекта с локаторами, фикстурами и автономными тестами на Selenium (Chrome) и Pytest. Структура и код соответствуют требованиям задания: независимость тестов, генерация email для регистрации, отсутствие `sleep`/неявных ожиданий, локаторы вынесены в отдельный модуль.

---

## Дерево проекта

```
Sprint_5/
├── README.md
├── .gitignore
├── requirements.txt
├── config.py
├── locators.py
├── conftest.py
├── utils/
│   ├── __init__.py
│   └── generators.py
└── tests/
    ├── test_registration.py
    ├── test_login.py
    ├── test_logout.py
    └── test_create_ad.py
```

---

## README.md

````markdown
# Sprint_5 — UI-автотесты для «Доска» (Selenium + Pytest)

Проект покрывает сценарии:
- Регистрация пользователя (валидная, невалидный email, регистрация существующего пользователя)
- Login пользователя
- Logout пользователя
- Создание объявления (авторизованный/неавторизованный)

## Требования
- Google Chrome установлен локально
- Python 3.10+

## Установка
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
````

## Настройка

Заполните `config.py`:

* `BASE_URL` — URL учебного сервиса «Доска»
* `EXISTING_USER_EMAIL`/`EXISTING_USER_PASSWORD` — учётка, уже зарегистрированная в системе (для сценариев login/logout/создание объявления/проверка ошибки при регистрации существующего пользователя).

> Для регистрации нового пользователя в тестах email генерируется автоматически, ничего дополнительно настраивать не нужно.

Опционально:

* Переменная окружения `HEADLESS=true` запустит браузер без GUI.

## Запуск

```bash
pytest -v
```

Запуск отдельных модулей/классов/тестов:

```bash
pytest tests/test_registration.py::TestRegistration::test_register_success -v
```

## Примечания к реализации

* Используются **только явные ожидания** (`WebDriverWait`), `time.sleep` и неявные ожидания **не используются**.
* Локаторы вынесены в `locators.py` и **не используются напрямую** в тестах.
* Каждый тест автономен: браузер поднимается в фикстуре и закрывается через `driver.quit()`.
* Валидации завершаются `assert` c чётким сравнением фактического и ожидаемого.

## Версии

* Selenium 4.23+ (Selenium Manager автоматически найдёт chromedriver)
* Pytest 8+

```
```

---

## .gitignore

```gitignore
# venv
.venv/

# IDE
.idea/
.vscode/
*.iml

# Python
__pycache__/
*.pyc
*.pyo
*.pyd
*.pytest_cache/
.coverage*

# OS
.DS_Store
Thumbs.db
```

---

## requirements.txt

```txt
selenium>=4.23.0
pytest>=8.2.0
python-dotenv>=1.0.1
```

---

## config.py

```python
# Конфигурация проекта. Заполните значения под ваш стенд «Доска».

BASE_URL = "https://example.com"  # <-- Укажите базовый URL сервиса «Доска»

# Учетка, которая ЗАРАНЕЕ существует в системе (для login/logout/создания объявления,
# а также негативного кейса регистрации существующего пользователя):
EXISTING_USER_EMAIL = "student@example.com"   # <-- заменить
EXISTING_USER_PASSWORD = "password123"        # <-- заменить

# Таймауты явных ожиданий
SHORT_WAIT = 5
DEFAULT_WAIT = 10
LONG_WAIT = 20
```

---

## locators.py

```python
from selenium.webdriver.common.by import By

# Все локаторы собраны в едином модуле и сгруппированы по областям.
# Используются устойчивые стратегии: по тексту, по aria-ролям/label (если есть), по data-testid (если есть).
# При необходимости адаптируйте под реальный DOM учебного стенда «Доска».

class MainPageLocators:
    LOGIN_OPEN_BUTTON = (By.XPATH, "//button[normalize-space() = 'Вход и регистрация']")
    PLACE_AD_BUTTON = (By.XPATH, "//button[normalize-space() = 'Разместить объявление']")
    USER_MENU_AVATAR = (By.XPATH, "//div[contains(@class,'avatar') or @data-testid='user-avatar']")
    USER_MENU_NAME = (By.XPATH, "//span[contains(@class,'username') and normalize-space()='User'] | //div[@data-testid='username' and normalize-space()='User']")

class AuthModalLocators:
    MODAL_ROOT = (By.XPATH, "//div[contains(@class,'modal') or @role='dialog']")
    LOGIN_TAB_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")
    SIGNUP_SWITCH_BUTTON = (By.XPATH, "//button[normalize-space()='Нет аккаунта']")

class LoginFormLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='email' or @name='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and not(@name='confirm')] | //input[@name='password']")
    SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")

class SignupFormLocators:
    NAME_INPUT = (By.XPATH, "//input[@name='name' or @placeholder='Имя']")
    EMAIL_INPUT = (By.XPATH, "//input[@type='email' or @name='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='password' and @type='password']")
    CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@name='confirm' or @placeholder='Повторите пароль']")
    SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Создать аккаунт']")

    # Валидации
    EMAIL_ERROR_TEXT = (By.XPATH, "//input[@type='email' or @name='email']/following::*[contains(@class,'error') or @data-testid='email-error'][1][contains(normalize-space(),'Ошибка')]")
    EMAIL_INPUT_INVALID = (By.XPATH, "//input[@type='email' or @name='email'][contains(@class,'error') or contains(@class,'invalid') or @aria-invalid='true']")
    PASSWORD_INPUT_INVALID = (By.XPATH, "//input[@name='password'][contains(@class,'error') or contains(@class,'invalid') or @aria-invalid='true']")
    CONFIRM_INPUT_INVALID = (By.XPATH, "//input[@name='confirm' or @placeholder='Повторите пароль'][contains(@class,'error') or contains(@class,'invalid') or @aria-invalid='true']")

class UserMenuLocators:
    OPEN_MENU_BUTTON = (By.XPATH, "//div[contains(@class,'avatar') or @data-testid='user-avatar']")
    LOGOUT_BUTTON = (By.XPATH, "//button[normalize-space()='Выйти']")

class AdModalLocators:
    AUTH_REQUIRED_TITLE = (By.XPATH, "//div[contains(@class,'modal') or @role='dialog']//h2[normalize-space()='Чтобы разместить объявление, авторизуйтесь']")

class CreateAdPageLocators:
    TITLE_INPUT = (By.XPATH, "//input[@name='title' or @placeholder='Название']")
    DESCRIPTION_TEXTAREA = (By.XPATH, "//textarea[@name='description' or @placeholder='Описание товара']")
    PRICE_INPUT = (By.XPATH, "//input[@name='price' or @placeholder='Стоимость']")

    CATEGORY_DROPDOWN = (By.XPATH, "//label[.//span[normalize-space()='Категория']]/following::div[contains(@class,'select')][1] | //select[@name='category']")
    CATEGORY_OPTION = lambda value: (By.XPATH, f"//div[contains(@class,'select-options')]//div[normalize-space()='{value}'] | //select[@name='category']/option[normalize-space()='{value}']")

    CITY_DROPDOWN = (By.XPATH, "//label[.//span[normalize-space()='Город']]/following::div[contains(@class,'select')][1] | //select[@name='city']")
    CITY_OPTION = lambda value: (By.XPATH, f"//div[contains(@class,'select-options')]//div[normalize-space()='{value}'] | //select[@name='city']/option[normalize-space()='{value}']")

    CONDITION_RADIO = lambda value: (By.XPATH, f"//label[normalize-space()='{value}']/input[@type='radio'] | //input[@type='radio' and @value='{value}']")

    PUBLISH_BUTTON = (By.XPATH, "//button[normalize-space()='Опубликовать']")

class ProfilePageLocators:
    MY_ADS_BLOCK = (By.XPATH, "//section[.//h2[normalize-space()='Мои объявления']]")
    MY_AD_CARD_TITLE = lambda title: (By.XPATH, f"//section[.//h2[normalize-space()='Мои объявления']]//h3[normalize-space()='{title}']")
```

---

## conftest.py

```python
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from config import BASE_URL, DEFAULT_WAIT
from locators import MainPageLocators, UserMenuLocators

@pytest.fixture
def driver():
    options = Options()
    if os.getenv("HEADLESS", "").lower() in {"1", "true", "yes"}:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,900")

    driver = webdriver.Chrome(options=options)
    driver.get(BASE_URL)

    yield driver

    driver.quit()

@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, DEFAULT_WAIT)

@pytest.fixture
def login(driver, wait):
    """Авторизует пользователя через модалку входа. Возвращает функцию login(email, password)."""
    from locators import AuthModalLocators, LoginFormLocators

    def _login(email: str, password: str):
        # Открыть модалку Вход/Регистрация
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_OPEN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthModalLocators.MODAL_ROOT))

        # Логин
        wait.until(EC.visibility_of_element_located(LoginFormLocators.EMAIL_INPUT)).send_keys(email)
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginFormLocators.SUBMIT_BUTTON).click()

        # Успешная авторизация: появились аватар и имя User справа вверху
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_MENU_AVATAR))
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_MENU_NAME))

    return _login

@pytest.fixture
def logout(driver, wait):
    """Выход из аккаунта, если пользователь авторизован."""
    def _logout():
        try:
            avatar = wait.until(EC.presence_of_element_located(MainPageLocators.USER_MENU_AVATAR))
            avatar.click()
            wait.until(EC.element_to_be_clickable(UserMenuLocators.LOGOUT_BUTTON)).click()
            # Проверяем, что кнопка "Вход и регистрация" вернулась
            wait.until(EC.visibility_of_element_located(MainPageLocators.LOGIN_OPEN_BUTTON))
        except Exception:
            # Если не авторизованы — ничего не делаем
            pass

    return _logout
```

---

## utils/generators.py

```python
import random
import string

def random_email(domain: str = "test.local") -> str:
    # Простая генерация уникального email, соответствующего маске ******@*******.***
    # Например: abcxyz123@test.local
    left = "".join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{left}@{domain}"
```

---

## tests/test\_registration.py

```python
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import DEFAULT_WAIT
from locators import MainPageLocators, AuthModalLocators, SignupFormLocators
from utils.generators import random_email

class TestRegistration:
    def test_register_success(self, driver):
        wait = WebDriverWait(driver, DEFAULT_WAIT)

        # Открыть модалку и перейти в регистрацию
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_OPEN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthModalLocators.MODAL_ROOT))
        wait.until(EC.element_to_be_clickable(AuthModalLocators.SIGNUP_SWITCH_BUTTON)).click()

        # Заполнить форму регистрации
        driver.find_element(*SignupFormLocators.NAME_INPUT).send_keys("User")
        email = random_email()
        driver.find_element(*SignupFormLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*SignupFormLocators.PASSWORD_INPUT).send_keys("Qwerty123!")
        driver.find_element(*SignupFormLocators.CONFIRM_PASSWORD_INPUT).send_keys("Qwerty123!")
        driver.find_element(*SignupFormLocators.SUBMIT_BUTTON).click()

        # Ожидаем появления аватара и имени User в правом верхнем углу
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_MENU_AVATAR))
        user_name = wait.until(EC.visibility_of_element_located(MainPageLocators.USER_MENU_NAME))

        assert user_name.is_displayed(), "Имя пользователя 'User' не отображается после регистрации"

    def test_register_invalid_email_mask(self, driver):
        wait = WebDriverWait(driver, DEFAULT_WAIT)

        # Открыть модалку и перейти в регистрацию
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_OPEN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthModalLocators.MODAL_ROOT))
        wait.until(EC.element_to_be_clickable(AuthModalLocators.SIGNUP_SWITCH_BUTTON)).click()

        # Заполнить ТОЛЬКО email и отправить
        driver.find_element(*SignupFormLocators.EMAIL_INPUT).send_keys("invalid_email")
        driver.find_element(*SignupFormLocators.SUBMIT_BUTTON).click()

        # Проверяем выделение полей и текст ошибки
        email_error = wait.until(EC.visibility_of_element_located(SignupFormLocators.EMAIL_ERROR_TEXT))
        email_invalid = driver.find_element(*SignupFormLocators.EMAIL_INPUT_INVALID)
        pwd_invalid = driver.find_element(*SignupFormLocators.PASSWORD_INPUT_INVALID)
        confirm_invalid = driver.find_element(*SignupFormLocators.CONFIRM_INPUT_INVALID)

        assert email_error.is_displayed() and email_invalid.is_displayed() and pwd_invalid.is_displayed() and confirm_invalid.is_displayed(), (
            "Ожидались красные подсветки полей и сообщение 'Ошибка' под email"
        )

    def test_register_existing_user(self, driver):
        from config import EXISTING_USER_EMAIL
        wait = WebDriverWait(driver, DEFAULT_WAIT)

        # Открыть модалку и перейти в регистрацию
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_OPEN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthModalLocators.MODAL_ROOT))
        wait.until(EC.element_to_be_clickable(AuthModalLocators.SIGNUP_SWITCH_BUTTON)).click()

        # Ввести данные уже существующего пользователя
        driver.find_element(*SignupFormLocators.NAME_INPUT).send_keys("User")
        driver.find_element(*SignupFormLocators.EMAIL_INPUT).send_keys(EXISTING_USER_EMAIL)
        driver.find_element(*SignupFormLocators.PASSWORD_INPUT).send_keys("irrelevant123!")
        driver.find_element(*SignupFormLocators.CONFIRM_PASSWORD_INPUT).send_keys("irrelevant123!")
        driver.find_element(*SignupFormLocators.SUBMIT_BUTTON).click()

        # Ожидается ошибка и красные поля
        email_error = wait.until(EC.visibility_of_element_located(SignupFormLocators.EMAIL_ERROR_TEXT))
        email_invalid = driver.find_element(*SignupFormLocators.EMAIL_INPUT_INVALID)
        pwd_invalid = driver.find_element(*SignupFormLocators.PASSWORD_INPUT_INVALID)
        confirm_invalid = driver.find_element(*SignupFormLocators.CONFIRM_INPUT_INVALID)

        assert email_error.is_displayed() and email_invalid.is_displayed() and pwd_invalid.is_displayed() and confirm_invalid.is_displayed(), (
            "Для существующего пользователя ожидалась общая ошибка и подсветка полей"
        )
```

---

## tests/test\_login.py

```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import DEFAULT_WAIT, EXISTING_USER_EMAIL, EXISTING_USER_PASSWORD
from locators import MainPageLocators, AuthModalLocators, LoginFormLocators

class TestLogin:
    def test_login_success(self, driver):
        wait = WebDriverWait(driver, DEFAULT_WAIT)

        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_OPEN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthModalLocators.MODAL_ROOT))

        driver.find_element(*LoginFormLocators.EMAIL_INPUT).send_keys(EXISTING_USER_EMAIL)
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT).send_keys(EXISTING_USER_PASSWORD)
        driver.find_element(*LoginFormLocators.SUBMIT_BUTTON).click()

        # Успех: аватар и имя User в шапке
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_MENU_AVATAR))
        user_name = wait.until(EC.visibility_of_element_located(MainPageLocators.USER_MENU_NAME))

        assert user_name.is_displayed(), "Не найдено имя 'User' после авторизации"
```

---

## tests/test\_logout.py

```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import DEFAULT_WAIT, EXISTING_USER_EMAIL, EXISTING_USER_PASSWORD
from locators import MainPageLocators, UserMenuLocators, AuthModalLocators, LoginFormLocators

class TestLogout:
    def test_logout_success(self, driver):
        wait = WebDriverWait(driver, DEFAULT_WAIT)

        # Авторизуемся
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_OPEN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthModalLocators.MODAL_ROOT))
        driver.find_element(*LoginFormLocators.EMAIL_INPUT).send_keys(EXISTING_USER_EMAIL)
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT).send_keys(EXISTING_USER_PASSWORD)
        driver.find_element(*LoginFormLocators.SUBMIT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_MENU_AVATAR))

        # Выходим
        driver.find_element(*MainPageLocators.USER_MENU_AVATAR).click()
        wait.until(EC.element_to_be_clickable(UserMenuLocators.LOGOUT_BUTTON)).click()

        # Проверка: вместо аватара снова кнопка "Вход и регистрация"
        login_button = wait.until(EC.visibility_of_element_located(MainPageLocators.LOGIN_OPEN_BUTTON))
        assert login_button.is_displayed(), "Кнопка 'Вход и регистрация' не появилась после выхода"
```

---

## tests/test\_create\_ad.py

```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import DEFAULT_WAIT, EXISTING_USER_EMAIL, EXISTING_USER_PASSWORD
from locators import (
    MainPageLocators,
    AuthModalLocators,
    LoginFormLocators,
    AdModalLocators,
    CreateAdPageLocators,
    ProfilePageLocators,
)

class TestCreateAd:
    def test_create_ad_unauthorized_shows_auth_modal(self, driver):
        wait = WebDriverWait(driver, DEFAULT_WAIT)

        # Нажимаем "Разместить объявление" неавторизованным
        wait.until(EC.element_to_be_clickable(MainPageLocators.PLACE_AD_BUTTON)).click()

        # Должно появиться модальное окно с требованием авторизоваться
        title = wait.until(EC.visibility_of_element_located(AdModalLocators.AUTH_REQUIRED_TITLE))
        assert title.is_displayed(), "Не показано модальное окно об авторизации при попытке разместить объявление"

    def test_create_ad_authorized_flow(self, driver):
        wait = WebDriverWait(driver, DEFAULT_WAIT)

        # Авторизация через модалку
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_OPEN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthModalLocators.MODAL_ROOT))
        driver.find_element(*LoginFormLocators.EMAIL_INPUT).send_keys(EXISTING_USER_EMAIL)
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT).send_keys(EXISTING_USER_PASSWORD)
        driver.find_element(*LoginFormLocators.SUBMIT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_MENU_AVATAR))

        # Переходим к созданию объявления
        wait.until(EC.element_to_be_clickable(MainPageLocators.PLACE_AD_BUTTON)).click()

        # Заполнение формы
        title_value = "Учебная гитара"
        driver.find_element(*CreateAdPageLocators.TITLE_INPUT).send_keys(title_value)
        driver.find_element(*CreateAdPageLocators.DESCRIPTION_TEXTAREA).send_keys("Состояние отличное, пользовались мало")
        driver.find_element(*CreateAdPageLocators.PRICE_INPUT).send_keys("12000")  # Только числовой формат

        # Категория
        driver.find_element(*CreateAdPageLocators.CATEGORY_DROPDOWN).click()
        driver.find_element(*CreateAdPageLocators.CATEGORY_OPTION("Музыкальные инструменты")).click()

        # Город
        driver.find_element(*CreateAdPageLocators.CITY_DROPDOWN).click()
        driver.find_element(*CreateAdPageLocators.CITY_OPTION("Москва")).click()

        # Состояние (RadioButton)
        driver.find_element(*CreateAdPageLocators.CONDITION_RADIO("Новый")).click()

        # Публикуем
        driver.find_element(*CreateAdPageLocators.PUBLISH_BUTTON).click()

        # Переходим в профиль и проверяем, что объявление появилось в "Мои объявления"
        # Предполагается, что переход в профиль осуществляется через клик по аватару/меню.
        driver.find_element(*MainPageLocators.USER_MENU_AVATAR).click()
        # Если есть пункт меню "Профиль" — выберите его; иначе предполагаем автоматический переход
        # Здесь ориентируемся на наличие блока "Мои объявления":
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.MY_ADS_BLOCK))
        card_title = wait.until(EC.visibility_of_element_located(ProfilePageLocators.MY_AD_CARD_TITLE(title_value)))

        assert card_title.is_displayed(), "Созданное объявление не найдено в разделе 'Мои объявления'"
```

---

## Что нужно будет поправить под ваш стенд

1. **`BASE_URL`** в `config.py`.
2. При необходимости — XPath селекторы в `locators.py` (если у стенда есть `data-testid`, лучше заменить на них).
3. В `test_create_ad.py` значения справочников: названия категории/города/радиокнопок.
4. В `config.py` — существующие креды пользователя для login/logout/создания объявления.

После этих минимальных правок тесты можно запускать командой `pytest -v`.
