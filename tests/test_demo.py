import pytest

from pages.procedure.enum.procedure_type import Corp
from pages.tree.enum.tree import TreeProcedures


class TestAuth:

    # [FIXTURES]

    @pytest.fixture()
    def create_draft(self, get_app_with_auth):
        get_app_with_auth.tree_list.procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE)
        get_app_with_auth.tree_list.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)

    # [TEST DATA]

    params_test01 = {'argnames': 'login, password',
                     'argvalues': [('testoos@yandex.ru', '12345678WorK'), ('rg_zak20@gmail.ru', 'Zak12345')],
                     'ids': ['auth with: testoos@yandex.ru', 'auth with: rg_zak20@gmail.ru']}

    # [TESTS]

    @pytest.mark.usefixtures()
    @pytest.mark.parametrize(**params_test01)
    def test01_authorization(self, get_app_without_auth, login, password):
        get_app_without_auth.auth_by_login_password(login=login, password=password)
        get_app_without_auth.logout_by_button()

    @pytest.mark.parametrize('get_app_with_auth', ['customer1'], indirect=True)
    def test_create_procedure(self, get_app_with_auth):
        get_app_with_auth.tree_list.procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE)
        get_app_with_auth.tree_list.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)

    @pytest.mark.parametrize('get_app_with_auth', ['customer1'], indirect=True)
    def test_create_procedure_validate(self, get_app_with_auth, create_draft):
        get_app_with_auth.notice_base.check_edit_draft_form()
