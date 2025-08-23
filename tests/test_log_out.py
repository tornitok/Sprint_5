def test_log_out(log_out_page):
    log_out_page.log_in()
    log_out_page.log_out()
    log_out_page.login_button_present()