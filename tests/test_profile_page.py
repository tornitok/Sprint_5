from time import sleep

from conftest import sign_up_page

def test_sign_up(sign_up_page):
    sign_up_page.click_login_open_button()
    sleep(10)
    sign_up_page.click_no_account_button()
    sleep(10)
    sign_up_page.enter_email()
    sign_up_page.enter_password()
    sign_up_page.enter_confirm_password()
    sign_up_page.should_be_logged_in_as_user()