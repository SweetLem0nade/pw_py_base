import pytest

from help.decorators import with_logging
from pages.procedure.enum.procedure_type import Corp
from pages.tree.enum.tree import TreeProcedures


class TestAuth:

    # [FIXTURES]

    @pytest.fixture()
    def create_draft(self, desktop_app_auth):
        desktop_app_auth.tree_list.procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE)
        desktop_app_auth.tree_list.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)

    # [TEST DATA]

    params_test01 = {'argnames': 'login, password',
                     'argvalues': [('testoos@yandex.ru', '12345678WorK'), ('rg_zak20@gmail.ru1', 'Zak12345')],
                     'ids': ['auth with: testoos@yandex.ru', 'auth with: rg_zak20@gmail.ru']}

    # [TESTS]

    @with_logging
    @pytest.mark.usefixtures()
    @pytest.mark.parametrize(**params_test01)
    def test01_authorization(self, desktop_app, login, password):
        desktop_app.login(login=login, password=password)
        desktop_app.logout_by_button()

    @with_logging
    @pytest.mark.parametrize('desktop_app_auth', ['customer1'], indirect=True)
    def test_create_procedure(self, desktop_app_auth):
        desktop_app_auth.tree_list.procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE)
        desktop_app_auth.tree_list.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)

    @with_logging
    @pytest.mark.parametrize('desktop_app_auth', ['customer1'], indirect=True)
    def test_create_procedure_validate(self, desktop_app_auth, create_draft):
        desktop_app_auth.notice_base.check_edit_draft_form()
