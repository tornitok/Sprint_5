from time import sleep

from config import Secrets
import pytest


def test_sign_up_positive(sign_up_page):
    sign_up_page.click_login_open_button()
    sign_up_page.click_no_account_button()
    sign_up_page.enter_email()
    sign_up_page.enter_password()
    sign_up_page.enter_confirm_password()
    sign_up_page.click_create_account()
    sign_up_page.should_be_logged_in_as_user()



@pytest.mark.parametrize(
    'email, password, confirm_password, error_message',
    [
        ('test.com', '123456', '123456' , 'Ошибка'),
        ('test@gmail.com', '123456', '1234' ,'Пароли не совпадают'),
        (f'{Secrets.USER_EMAIL}', f'{Secrets.USER_PASSWORD}', f'{Secrets.USER_PASSWORD}', 'Ошибка')
    ],
    ids=[
        'wrong_email_format',
        'password_not_match',
        'user_exists',
    ]
)
def test_sign_up_negative(sign_up_page, email, password,confirm_password, error_message):
    sign_up_page.click_login_open_button()
    sign_up_page.click_no_account_button()
    sign_up_page.enter_email(email)
    sign_up_page.enter_password(password)
    sign_up_page.enter_confirm_password(confirm_password)
    sign_up_page.click_create_account()
    sign_up_page.is_error_message_correct(error_message)
