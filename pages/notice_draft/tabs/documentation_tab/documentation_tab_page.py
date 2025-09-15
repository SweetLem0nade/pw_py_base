import allure
from playwright.sync_api import Page

from helpers.loguru_decorator import with_logging
from page_factory.input import Input
from pages.locators import Locators
from pages.notice_draft.notice_draft_base_page.notice_draft_base_page import (
    NoticeDraftBasePage,
)
from pages.notice_draft.notice_draft_base_page.text import notice_draft_base_page_text
from pages.notice_draft.tabs.documentation_tab.text import documentation_tab_text


# Вкладка "Документация"
class DocumentationTabPage(NoticeDraftBasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.documentation_file_name = "документация закупки.docx"

        self.__procedure_documentation_input = Input(
            page=page,
            locator=f"{Locators.INPUT_FILE}",
            name=documentation_tab_text.INPUT_FILE_TEXT,
        )
        self.__file_uploaded = Input(
            page=page,
            locator=f'//*[contains(@id,"file-widget-document")]//*[contains(text(),"{self.documentation_file_name}")]',
            name=self.documentation_file_name,
        )
        self.__active_documentation_tab_body = Input(
            page=page,
            locator=f'//div[contains(@id,"notice-docs")]/..{self.active_tab_body.locator}',
            name=f"Тело активной вкладки {notice_draft_base_page_text.TAB_DOCUMENTATION}",
        )

    @with_logging
    def upload_file(self, file_path: str) -> None:
        with allure.step(f'Загрузка файла на вкладке "{notice_draft_base_page_text.TAB_DOCUMENTATION}"'):
            self.procedure_tab_switch(notice_draft_base_page_text.TAB_DOCUMENTATION)
            self.is_page_with_tabs_opened()
            self.__procedure_documentation_input.upload(file_path=file_path)
            self.__file_uploaded.wait_for()
