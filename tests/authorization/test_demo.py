import pytest

from components.navigation.sidebar.enum import e_side_bar
from data.parametrize_data import two_customers_args_login_password
from help.loguru_decorator import with_logging
from pages.notice.enum.e_procedure_type import Corp


class TestAuth:

    # [ FIXTURES ]

    @with_logging
    @pytest.fixture()
    def create_draft(self, page_no_auth):
        (
            page_no_auth
            .sidebar.procedure_tree_list(tree_type=e_side_bar.ProcedureTree.CREATE_PROCEDURE)
            .create_notice_modal.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)
        )

    # [ TESTS ]

    @with_logging
    @pytest.mark.parametrize(**two_customers_args_login_password.__dict__)
    def test01_authorization(self, page_no_auth, login, password):
        page_no_auth.auth_by_login_password(login=login, password=password)
        page_no_auth.header.logout_by_button()

    @with_logging
    @pytest.mark.parametrize('page_customer', ['customer1'], indirect=True)
    def test02_create_procedure(self, page_customer):
        page_customer.sidebar.procedure_tree_list(tree_type=e_side_bar.ProcedureTree.CREATE_PROCEDURE)
        page_customer.create_notice_modal.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)
        page_customer.header.logout_by_button()

    @with_logging
    @pytest.mark.parametrize('page_customer', ['customer1'], indirect=True)
    def test03_create_procedure_validate(self, page_customer):
        page_customer.sidebar.procedure_tree_list(tree_type=e_side_bar.ProcedureTree.CREATE_PROCEDURE)
        page_customer.create_notice_modal.procedure_create(procedure_type=Corp.RQ_WITHOUT_EIS)
        page_customer.notice.check_edit_draft_form()
        page_customer.header.logout_by_button()
