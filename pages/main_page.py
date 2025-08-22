# from selenium.webdriver.common.by import By
# from support.assertions import Assertions
# from base.base_object import BaseObject
#
# class ProfilePage(BaseObject):
#     EMAIL_FIELD = (By.CSS_SELECTOR, '#profile_email')
#     FIRST_NAME_FIELD = (By.CSS_SELECTOR, '#profile_firstName')
#     LAST_NAME_FIELD = (By.CSS_SELECTOR, '#profile_lastName')
#     CODE_NAME_FIElD = (By.CSS_SELECTOR, '#profile_codename')
#     PASSWORD_FIELD = (By.CSS_SELECTOR, '#lprofile_password')
#     UPDATE_BUTTON = (By.XPATH, '//button[.//span[normalize-space()="Update details"]]')
#     SUCCESS_MESSAGE = (By.XPATH, '//div[contains(@class, "ant-message-success")]//span[not(@role)]')
#
#     def __init__(self, driver):
#         super().__init__(driver)
#         self.assertion = Assertions
# 
#     def verify_email_not_clickable(self):
#         result = self._is_not_clickable(self.LAST_NAME_FIELD)
#         self.assertion.assert_equal(result, True)
#
#     def verify_codename_not_clickable(self):
#         result = self._is_not_clickable(self.CODE_NAME_FIElD)
#         self.assertion.assert_equal(result, True)
#
#     def change_name(self, name='Igor'):
#         self.send_keys(self.FIRST_NAME_FIELD, name)
#
#     def change_surname(self, surname='Nicolaev'):
#         self.send_keys(self.LAST_NAME_FIELD, surname)
#
#     def click_button(self):
#         self.click(self.UPDATE_BUTTON)
#
#     def is_success_message_correct(self, message='Details was updated successfully!'):
#         self.assertion.assert_equal(
#             expected=message,
#             actual=self.get_text(self.SUCCESS_MESSAGE)
#         )