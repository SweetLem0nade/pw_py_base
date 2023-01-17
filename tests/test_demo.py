import allure
from _pytest.fixtures import fixture

from page_objects.procedure.enum.procedure_type import Corp
from page_objects.tree.enum.tree import TreeProcedures


@allure.title('test for wait more than 30 seconds')
def test_wait_more_30_sec(desktop_app_auth):
    desktop_app_auth.navigate_to('Demo pages')
    desktop_app_auth.demo_pages.open_page_after_wait(32)
    assert desktop_app_auth.demo_pages.check_wait_page()


def test_ajax(desktop_app_auth):
    desktop_app_auth.navigate_to('Demo pages')
    desktop_app_auth.demo_pages.open_page_and_wait_ajax(2)
    assert 2 == desktop_app_auth.demo_pages.get_ajax_responses_count()


def test_handlers(desktop_app_auth):
    desktop_app_auth.navigate_to('Demo pages')
    desktop_app_auth.demo_pages.click_new_page_button()
    desktop_app_auth.demo_pages.inject_js()
    desktop_app_auth.navigate_to('Test cases')
    assert desktop_app_auth.test_cases.check_test_exists('Check new test')


##################


@fixture()
def create_draft(desktop_app_auth):
    desktop_app_auth.tree_list.procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE)
    desktop_app_auth.tree_list.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)


def test_create_procedure(desktop_app_auth):
    desktop_app_auth.tree_list.procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE)
    desktop_app_auth.tree_list.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)


def test_create_procedure_validate(desktop_app_auth, create_draft):
    desktop_app_auth.notice_base.check_edit_draft_form()
