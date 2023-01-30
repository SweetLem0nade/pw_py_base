import allure
from playwright.sync_api import Page

from help.decorators import with_logging
from pages.tree.enum.tree import TreeProcedures


class TreeList:
    def __init__(self, page: Page):
        self.page = page
        self.item_procedures_id = "#ext-treelistitem-1"
        self.item_create_procedure_id = "#ext-treelistitem-2"
        self.item_draft_grid_id = "#ext-treelistitem-3"
        self.item_procedure_grid_id = "#ext-treelistitem-4"
        self.dialog_procedure_picker = "//input[@name='eis_type']/../following-sibling::div"

    @with_logging
    @allure.step("Открыть меню: {tree_type}")
    def procedure_tree_list(self, tree_type):
        self.page.locator(self.item_procedures_id).get_by_text(TreeProcedures.PROCEDURES,
                                                               exact=True).click()
        match tree_type:
            case TreeProcedures.CREATE_PROCEDURE:
                self.page.locator(self.item_create_procedure_id).get_by_text(TreeProcedures.CREATE_PROCEDURE).click()
            case TreeProcedures.PROCEDURE_DRAFTS:
                self.page.locator(self.item_procedure_grid_id).get_by_text(TreeProcedures.PROCEDURE_DRAFTS).click()
            case TreeProcedures.PROCEDURE_LIST:
                self.page.locator(self.item_draft_grid_id).get_by_text(TreeProcedures.PROCEDURE_LIST).click()

    @with_logging
    @allure.step("Создать способ закупки: {procedure_type}")
    def procedure_create(self, procedure_type):
        self.page.locator(self.dialog_procedure_picker).click()
        self.page.get_by_role("option", name=procedure_type).click()
        self.page.get_by_role("dialog", name=TreeProcedures.CREATE_PROCEDURE). \
            get_by_role("button", name=TreeProcedures.CREATE_PROCEDURE).click()
