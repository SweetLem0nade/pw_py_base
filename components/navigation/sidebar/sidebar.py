import allure

from playwright.sync_api import Page

from components.navigation.sidebar.enum.e_side_bar import ProcedureTree
from help.loguru_decorator import with_logging


class SideBar:
    def __init__(self, page: Page):
        self.page = page
        self.item_procedures_id = '#ext-treelistitem-1'
        self.item_create_procedure_id = '#ext-treelistitem-2'
        self.item_draft_grid_id = '#ext-treelistitem-3'
        self.item_procedure_grid_id = '#ext-treelistitem-4'

    @with_logging
    @allure.step("Открыть меню: {tree_type}")
    def procedure_tree_list(self, tree_type):
        self.page.locator(self.item_procedures_id).get_by_text(ProcedureTree.PROCEDURES, exact=True).click()
        match tree_type:
            case ProcedureTree.CREATE_PROCEDURE:
                self.page.locator(self.item_create_procedure_id).get_by_text(ProcedureTree.CREATE_PROCEDURE).click()
            case ProcedureTree.PROCEDURE_DRAFTS:
                self.page.locator(self.item_procedure_grid_id).get_by_text(ProcedureTree.PROCEDURE_DRAFTS).click()
            case ProcedureTree.PROCEDURE_LIST:
                self.page.locator(self.item_draft_grid_id).get_by_text(ProcedureTree.PROCEDURE_LIST).click()
        return self

