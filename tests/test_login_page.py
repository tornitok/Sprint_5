import pytest

from conftest import login_page
from config import Secrets


@pytest.mark.parametrize(
    'login',
    [
        Secrets.USER_NAME_ADMIN,
        Secrets.USER_NAME_WSA,
        Secrets.USER_NAME_LEAD,
        Secrets.USER_NAME_BUYER,
        Secrets.USER_NAME_ANALYTIC
    ],
    ids=[
        'Admin', 'WS_Admin', 'Lead', 'Buyer', 'Analytic'
    ]
)

@pytest.mark.qase("https://app.qase.io/case/adtracking-13", "https://app.qase.io/case/adtracking-14", "https://app.qase.io/case/adtracking-15")
def test_success_log_in(login_page,login):
    login_page.enter_email(login)
    login_page.enter_password()
    login_page.click_button()
    login_page.is_url_valid()


@pytest.mark.parametrize(
    'user_name, password, error_message',
    [
        (Secrets.USER_NAME_ADMIN, '123456', 'username or password incorrect'),
        ('', '123456', 'Email is required!'),
        ('tomsmith@mail.com', '', 'Password is required!')
    ],
    ids=[
        'invalid_credentials',
        'empty_email',
        'empty_password'
    ]
)
def test_unsuccessful_log_in(login_page, user_name, password, error_message):
    login_page.enter_email(user_name)
    login_page.enter_password(password)
    login_page.click_button()
    login_page.is_error_message_correct(error_message)
