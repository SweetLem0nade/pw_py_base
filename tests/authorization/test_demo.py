import pytest

from data.data_test import Test_01
from help.loguru_decorator import with_logging
from pages.procedure.enum.procedure_type import Corp
from pages.tree.enum.tree import TreeProcedures


class TestAuth:

    # [ FIXTURES ]

    @with_logging
    @pytest.fixture()
    def create_draft(self, app_not_authorized):
        app_not_authorized.tree_list \
            .procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE) \
            .procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)

    # [ TESTS ]

    @with_logging
    @pytest.mark.parametrize(**Test_01.__dict__)
    def test01_authorization(self, app_not_authorized, login, password):
        app_not_authorized \
            .auth_by_login_password(login=login, password=password) \
            .logout_by_button()

    @with_logging
    @pytest.mark.parametrize('app_authorized', ['customer1'], indirect=True)
    def test_create_procedure(self, app_authorized):
        app_authorized.tree_list \
            .procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE) \
            .procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)
        app_authorized.logout_by_button()

    @with_logging
    @pytest.mark.parametrize('app_authorized', ['customer1'], indirect=True)
    def test_create_procedure_validate(self, app_authorized):
        app_authorized.tree_list \
            .procedure_tree_list(tree_type=TreeProcedures.CREATE_PROCEDURE) \
            .procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)
        app_authorized.notice_base.check_edit_draft_form()
        app_authorized.logout_by_button()
