from datetime import datetime as dt

from selenium.webdriver.common.by import By
from base.base_object import BaseObject
from support.assertions import Assertions


class WorkspacePage(BaseObject):
    CREATE_NEW_WORKSPACE_BUTTON = (
        By.XPATH,
        "//button[.//span[normalize-space() = 'Create new workspace']]"
    )
    WORKSPACE_NAME_FIELD = (By.CSS_SELECTOR, '#login_name')
    WORKSPACE_CARDS = (
        By.XPATH,
        "//div[contains(@class, '_workspacesItem_')]"
    )
    WORKSPACE_ADMIN_FIELD = (
        By.XPATH,
        "//div[@data-testid='workspace-admin-select']//input[@type='search']"
    )
    WORKSPACE_LEAD_FIELD = (
        By.XPATH,
        "//div[@data-testid='workspace-lead-select']//input[@type='search']"
    )
    WORKSPACE_BUYERS_FIELD = (
        By.XPATH,
        "//div[@data-testid='workspace-buyers-select']//input[@type='search']"
    )
    WORKSPACE_ANALYST_FIELD = (
        By.XPATH,
        "//div[@data-testid='workspace-analysts-select']//input[@type='search']"
    )
    CREATE_BUTTON = (By.XPATH, "//span[normalize-space() = 'Create']/parent::button")
    SUCCESS_MESSAGE = (By.XPATH, '//div[contains(@class, "ant-message-success")]//span[not(@role)]')
    ERROR_WORKSPACE_NAME_REQUIRED = (
        By.XPATH,
        "//div[contains(@class, 'ant-form-item-explain-error') and text() = 'Workspace name is required!']"
    )

    WORKSPACE_NAME = f'Workspace_AUTOTEST_{dt.now().strftime("%d-%m-%Y")}'

    def __init__(self, driver):
        super().__init__(driver)
        self.assertion = Assertions

    def get_workspaces_count(self) -> int:
        count = self.get_elements_count(self.WORKSPACE_CARDS)
        print(count)
        return count

    def click_new_workspace_button(self):
        self.click(self.CREATE_NEW_WORKSPACE_BUTTON)

    def enter_ws_name(self, email=WORKSPACE_NAME):
        self.send_keys(self.WORKSPACE_NAME_FIELD, email)

    def enter_user_to_field(self, field_locator, email):
        self.click(field_locator)
        self.send_keys(field_locator, email)
        self.click(
            (By.XPATH, f"//div[contains(@class, 'ant-select-item-option') and .//div[contains(text(), '{email}')]]"))
        self.press_tab()

    def enter_ws_admin(self, email='meveba4595@cybtric.com'):
        self.enter_user_to_field(self.WORKSPACE_ADMIN_FIELD, email)

    def enter_ws_lead(self, email='yefime5334@dmener.com'):
        self.enter_user_to_field(self.WORKSPACE_LEAD_FIELD, email)

    def enter_ws_buyer(self, email='bajiho1106@dmener.com'):
        self.enter_user_to_field(self.WORKSPACE_BUYERS_FIELD, email)

    def enter_ws_analyst(self, email='mehafa7909@dmener.com'):
        self.enter_user_to_field(self.WORKSPACE_ANALYST_FIELD, email)

    def click_create_button(self):
        self.click(self.CREATE_BUTTON)


    def is_success_message_correct(
            self,
            message=f'The workspace {WORKSPACE_NAME} has been successfully created.'):
        self.assertion.assert_equal(
            expected=message,
            actual=self.get_text(self.SUCCESS_MESSAGE)
        )

    def is_error_message_is_valid(self):
        self.assertion.assert_equal(
            expected='Workspace name is required!',
            actual=self.get_text(self.ERROR_WORKSPACE_NAME_REQUIRED)
        )

    def is_ws_created(self, before_count: int) -> None:
        expected_count = before_count + 1
        after_count = self.get_elements_count(
            self.WORKSPACE_CARDS,
            min_count=expected_count
        )
        print(f"[WorkspacePage] before={before_count}, after={after_count}")
        self.assertion.assert_equal(
            expected=expected_count,
            actual=after_count,
        )