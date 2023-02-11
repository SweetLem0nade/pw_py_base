import allure
from playwright.sync_api import Page

from components.modals.enum import e_create_procedure_modal
from help.loguru_decorator import with_logging
from page_factory.input import Input
from page_factory.list_item import ListItem
from page_factory.title import Title


class CreateNoticeModal:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.empty_results_title = Title(page, locator='p.DocSearch-Help', name='Empty results')
        self.search_input = Input(page, locator='#docsearch-input', name='Search docs')
        self.search_result = ListItem(page, locator='#docsearch-item-{result_number}', name='Result item')
        self.dialog_procedure_picker = "//input[@name='eis_type']/../following-sibling::div"

    def modal_is_opened(self):
        self.search_input.should_be_visible()
        self.empty_results_title.should_be_visible()

    def find_result(self, keyword: str, result_number: int) -> None:
        self.search_input.fill(keyword, validate_value=True)
        self.search_result.click(result_number=result_number)

    @with_logging
    @allure.step("Создать способ закупки: {procedure_type}")
    def procedure_create(self, procedure_type):
        self.page.locator(self.dialog_procedure_picker).click()
        self.page.get_by_role("option", name=procedure_type).click()
        (
            self.page
            .get_by_role("dialog", name=e_create_procedure_modal.Header.CREATE_PROCEDURE)
            .get_by_role("button", name=e_create_procedure_modal.Button.CREATE_PROCEDURE).click()
        )
        return self
