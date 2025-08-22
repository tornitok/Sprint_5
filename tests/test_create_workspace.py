def test_ws_error_message(workspace_page):
    workspace_page.click_new_workspace_button()
    workspace_page.click_create_button()
    workspace_page.is_error_message_is_valid()

def test_create_workspace(workspace_page):
    before = workspace_page.get_workspaces_count()
    workspace_page.click_new_workspace_button()
    workspace_page.enter_ws_name()
    workspace_page.enter_ws_admin()
    workspace_page.enter_ws_lead()
    workspace_page.enter_ws_buyer()
    workspace_page.enter_ws_analyst()
    workspace_page.click_create_button()
    workspace_page.is_ws_created(before)