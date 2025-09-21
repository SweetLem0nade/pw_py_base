import glamor as allure
from loguru import logger
from playwright.sync_api import Page

import settings
from helpers import helper
from helpers.loguru_decorator import with_logging
from page_factory.checkbox import Checkbox
from page_factory.input import Input
from page_factory.text import Text
from pages.base_page.base_page import BasePage
from pages.locators import Locators
from pages.notice_draft.notice_draft_base_page.notice_draft_base_page import (
    NoticeDraftBasePage,
)
from pages.notice_draft.notice_draft_base_page.text import notice_draft_base_page_text
from pages.notice_draft.tabs.common_tab.text import common_tab_text


# Вкладка "Общая информация"
class CommonTabPage(NoticeDraftBasePage):
    def __init__(self, page: Page, base_page: BasePage) -> None:
        super().__init__(page, base_page)
        self.base_page = base_page

        self.procedure_fill_name = "Auto" + f"{helper.current_datetime_custom()}"

        self.procedure_name_input = Input(
            page=page,
            locator=f'//span[text()="{common_tab_text.LABEL_PROCEDURE_NAME}"]/ancestor::label/'
            f'following-sibling::div//textarea[@name="name"]',
            name=common_tab_text.LABEL_PROCEDURE_NAME,
        )
        self.etp_purchase_method_text = Text(
            page=page,
            locator="",  # будет взят из etp_purchase_method_text_locator
            name="",  # будет взят из etp_purchase_method_text_name
        )
        self.no_public_checkbox = Checkbox(
            page=page,
            locator=f'{Locators.ACTIVE_CHECKBOX}[@name="noPublic"]',
            name=common_tab_text.LABEL_NO_PUBLIC,
        )

    @staticmethod
    def _etp_purchase_method_text_locator(purchase_method):
        locator = f'//label[.="{common_tab_text.LABEL_PURCHASE_METHOD}"]//following-sibling::div//*[contains(text(),"{purchase_method}")]'
        return locator

    @staticmethod
    def _etp_purchase_method_text_name(purchase_method):
        name = f'{common_tab_text.LABEL_PURCHASE_METHOD} "{purchase_method}"'
        return name

    def _check_dates(self, xpath) -> None:
        date_create = helper.notice_create_date_current()
        text_data = Text(
            page=self.page,
            locator=f'{xpath}//*[contains(text(),"{date_create}")]',
            name=f"{common_tab_text.LABEL_CREATED} {date_create}",
        )
        text_data.should_be_visible_nth(0)
        text_data.name = f"{common_tab_text.LABEL_LAST_UPDATED} {date_create}"
        text_data.should_be_visible_nth(1)

    def _check_suiz(self, xpath) -> None:
        suiz_text = self.page.url[-6:]
        text_data = Text(
            page=self.page,
            locator=f'{xpath}//*[contains(text(),"{suiz_text}")]',
            name=f"{common_tab_text.LABEL_SUIZ} {suiz_text}",
        )
        text_data.should_be_visible()

    @with_logging
    def check_page_texts_and_dates(self, xpath) -> None:
        with allure.step("Проверка дат и текста"):
            module = common_tab_text
            self._check_suiz(xpath=xpath)
            self._check_dates(xpath=xpath)
            self.base_page.check_active_box_texts(xpath=xpath, module=module, num_strings=None, all_strings=True)

    def _procedure_title_fill(self) -> None:
        self.procedure_name_input.fill(self.procedure_fill_name, validate_value=True)
        settings.PROCEDURE_NAME = self.procedure_fill_name
        logger.info(f"Введено наименование процедуры: {settings.PROCEDURE_NAME}")

    def _no_public_checkbox_switch(self, state: bool) -> None:
        match state:
            case True:
                self.no_public_checkbox.check()
                self.no_public_checkbox.is_checked()
            case False:
                self.no_public_checkbox.uncheck()
                self.no_public_checkbox.is_unchecked()

    @with_logging
    def fill_tab(self, no_public_checkbox: bool, check_texts: bool = None) -> None:
        with allure.step(f'Заполнение вкладки "{notice_draft_base_page_text.LOT_TAB_COMMON_INFO}"'):
            if check_texts:
                self.check_page_texts_and_dates(xpath=self.base_page.active_tab_body.locator)
            self._procedure_title_fill()
            self._no_public_checkbox_switch(no_public_checkbox)
