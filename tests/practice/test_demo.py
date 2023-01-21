from pathlib import Path

from _pytest.fixtures import fixture
from from_root import from_root
from pytest import mark

from pages.procedure.enum.procedure_type import Corp
from pages.tree.enum.tree import TreeProcedures
from tests.conftest import ALLURE_ENVIRONMENT_PROPERTIES_FILE


# @allure.title('test for wait more than 30 seconds')
# def test_wait_more_30_sec(desktop_app_auth):
#     desktop_app_auth.navigate_to('Demo pages')
#     desktop_app_auth.demo_pages.open_page_after_wait(32)
#     assert desktop_app_auth.demo_pages.check_wait_page()
#
#
# def test_ajax(desktop_app_auth):
#     desktop_app_auth.navigate_to('Demo pages')
#     desktop_app_auth.demo_pages.open_page_and_wait_ajax(2)
#     assert 2 == desktop_app_auth.demo_pages.get_ajax_responses_count()
#
#
# def test_handlers(desktop_app_auth):
#     desktop_app_auth.navigate_to('Demo pages')
#     desktop_app_auth.demo_pages.click_new_page_button()
#     desktop_app_auth.demo_pages.inject_js()
#     desktop_app_auth.navigate_to('Test cases')
#     assert desktop_app_auth.test_cases.check_test_exists('Check new test')


##################

# [FIXTURES]


@fixture()
def create_draft(desktop_app_auth):
    desktop_app_auth.tree_list.procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE)
    desktop_app_auth.tree_list.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)


# [TEST DATA]

params_test01 = {'argnames': 'login, password',
                 'argvalues': [('testoos@yandex.ru', '12345678WorK'), ('rg_zak20@gmail.ru', 'Zak12345')],
                 'ids': ['auth with: testoos@yandex.ru', 'auth with: rg_zak20@gmail.ru']}


# [TESTS]

@mark.usefixtures()
@mark.parametrize(**params_test01)
def test01_authorization(desktop_app, login, password):
    desktop_app.login(login=login, password=password)
    desktop_app.logout_by_button()


@mark.parametrize('desktop_app_auth', ['customer1'], indirect=True)
def test_create_procedure(desktop_app_auth):
    desktop_app_auth.tree_list.procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE)
    desktop_app_auth.tree_list.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)


@mark.parametrize('desktop_app_auth', ['customer1'], indirect=True)
def test_create_procedure_validate(desktop_app_auth, create_draft):
    desktop_app_auth.notice_base.check_edit_draft_form()

