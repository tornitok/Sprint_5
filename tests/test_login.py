def test_sign_up(login_page):
    login_page.click_login_open_button()
    login_page.enter_email()
    login_page.enter_password()
    login_page.click_sign_in()
    login_page.should_be_logged_in_as_user()
