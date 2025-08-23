from time import sleep


def test_create_ad(create_ad_page):
    create_ad_page.log_in()
    sleep(1)
    create_ad_page.click_create_ad_button()
    create_ad_page.enter_ad_name()
    create_ad_page.enter_description()
    create_ad_page.enter_price()
    create_ad_page.click_radio_button("Б/У")
    create_ad_page.select_city()
    create_ad_page.select_category()
    create_ad_page.click_publish_button()

def test_create_ad_unauthorized(create_ad_page):
    create_ad_page.click_create_ad_button()
    create_ad_page.log_in_window_is_visible()
