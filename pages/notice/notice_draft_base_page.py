from typing import Optional

import glamor as allure
from playwright.sync_api import Page

from helpers.helper import get_module_strings
from helpers.loguru_decorator import with_logging
from page_factory.box import Box
from page_factory.button import Button
from page_factory.text import Text
from pages.base_page import BasePage
from pages.notice.text import notice_draft_base_page_text


# [ Черновик извещения ]
class NoticeDraftBasePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.text_value = 'default'
        self.loading_box = Box(
            page=page,
            locator='//div[@role="progressbar"][.="Загрузка данных..."][@aria-hidden="false"]',
            name='Загрузка данных...'
        )
        self.header_tabbar_box = Box(
            page=page,
            locator='//div[@role="tablist"][@aria-disabled="false"]',
            name='Панель вкладок'
        )
        self.common_info_tab = Button(
            page=page,
            locator=f'//a[@role="tab"][.="{notice_draft_base_page_text.COMMON_INFO_TAB}"]',
            name=notice_draft_base_page_text.COMMON_INFO_TAB
        )
        self.publication_order_tab = Button(
            page=page,
            locator=f'//a[@role="tab"][.="{notice_draft_base_page_text.PUBLICATION_ORDER_TAB}"]',
            name=notice_draft_base_page_text.PUBLICATION_ORDER_TAB
        )
        self.lots_list_tab = Button(
            page=page,
            locator=f'//a[@role="tab"][.="{notice_draft_base_page_text.LOT_LIST_TAB}"]',
            name=notice_draft_base_page_text.LOT_LIST_TAB
        )
        self.documentation_tab = Button(
            page=page,
            locator=f'//a[@role="tab"][.="{notice_draft_base_page_text.DOCUMENTATION_TAB}"]',
            name=notice_draft_base_page_text.DOCUMENTATION_TAB
        )
        self.delayed_publication_errors_tab = Button(
            page=page,
            locator=f'//a[@role="tab"][.="{notice_draft_base_page_text.DELAYED_PUBLICATION_ERRORS_TAB}"]',
            name=notice_draft_base_page_text.DELAYED_PUBLICATION_ERRORS_TAB
        )
        self.integration_eis_tab = Button(
            page=page,
            locator=f'//a[@role="tab"][.="{notice_draft_base_page_text.INTEGRATION_EIS_TAB}"]',
            name=notice_draft_base_page_text.INTEGRATION_EIS_TAB
        )
        self.common_info_box = Box(
            page=page,
            locator=f'//a[@role="tab"][.="{notice_draft_base_page_text.COMMON_INFO_TAB}"]',
            name=notice_draft_base_page_text.COMMON_INFO_TAB
        )
        self.footer_toolbar_box = Box(
            page=page,
            locator='//div[@role="toolbar"][contains(@id,"sticky-toolbar")]',
            name='Тулбар с кнопками'
        )
        self.footer_close_button = Box(
            page=page,
            locator=f'//a[@role="button"][.="{notice_draft_base_page_text.FOOTER_CLOSE_BTN}"]',
            name=notice_draft_base_page_text.FOOTER_CLOSE_BTN
        )
        self.footer_save_button = Box(
            page=page,
            locator=f'//a[@role="button"][.="{notice_draft_base_page_text.FOOTER_SAVE_BTN}"]',
            name=notice_draft_base_page_text.FOOTER_SAVE_BTN
        )
        self.footer_publish_button = Box(
            page=page,
            locator=f'//a[@role="button"][.="{notice_draft_base_page_text.FOOTER_PUBLISH_BTN}"]',
            name=notice_draft_base_page_text.FOOTER_PUBLISH_BTN
        )

    @with_logging
    @allure.step('Проверка открытия черновика извещения')
    def is_notice_draft_page_opened(self) -> None:
        self.loading_box.should_not_be_visible()
        self.header_tabbar_box.should_be_visible()
        self.common_info_box.should_be_visible()
        self.footer_toolbar_box.should_be_visible()

    def check_page_texts(self, module: object, num_strings: Optional[int], all_strings: bool) -> None:
        texts = get_module_strings(module, num_strings=num_strings, all_strings=all_strings)
        num = 0
        for text_value in texts:
            self.text_value = text_value
            text_data = Text(
                page=self.page,
                locator=f'//*[@role="tabpanel"][@aria-expanded="true"]//*[contains(text(),"{self.text_value}")]',
                name=text_value
            )
            text_data.should_be_visible()
        num += 1


@with_logging
def check_all_page_text(self, texts) -> None:  # unused
    with allure.step(f'Проверка текста на активной вкладке'):
        self.check_page_texts(module=texts, num_strings=None, all_strings=True)


def procedure_tab(self, tab_type: str) -> None:
    with allure.step(f'Вкладка: {tab_type}'):
        match tab_type:
            case notice_draft_base_page_text.COMMON_INFO_TAB:
                self.common_info_tab.click()
            case notice_draft_base_page_text.PUBLICATION_ORDER_TAB:
                self.publication_order_tab.click()
            case notice_draft_base_page_text.LOT_LIST_TAB:
                self.lots_list_tab.click()
            case notice_draft_base_page_text.DOCUMENTATION_TAB:
                self.documentation_tab.click()
            case notice_draft_base_page_text.INTEGRATION_EIS_TAB:
                self.integration_eis_tab.click()
            case notice_draft_base_page_text.DELAYED_PUBLICATION_ERRORS_TAB:
                self.delayed_publication_errors_tab.click()


def footer_button(self, button_type: str) -> None:
    match button_type:
        case notice_draft_base_page_text.FOOTER_CLOSE_BTN:
            self.footer_close_button.click()
        case notice_draft_base_page_text.FOOTER_SAVE_BTN:
            self.footer_save_button.click()
        case notice_draft_base_page_text.FOOTER_PUBLISH_BTN:
            self.footer_publish_button.click()
