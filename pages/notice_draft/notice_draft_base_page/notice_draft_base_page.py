import glamor as allure
from playwright.sync_api import Page

from page_factory.button import Button
from pages.base_page.base_page import BasePage
from pages.locators import Locators
from pages.notice_draft.notice_draft_base_page.text import notice_draft_base_page_text


# Черновик извещения
class NoticeDraftBasePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.__common_info_tab = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.TAB_COMMON_INFO}"]',
            name=notice_draft_base_page_text.TAB_COMMON_INFO,
        )
        self.__publication_order_tab = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.TAB_PUBLICATION_ORDER}"]',
            name=notice_draft_base_page_text.TAB_PUBLICATION_ORDER,
        )
        self.__lots_list_tab = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.TAB_LOT_LIST}"]',
            name=notice_draft_base_page_text.TAB_LOT_LIST,
        )
        self.__documentation_tab = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.TAB_DOCUMENTATION}"]',
            name=notice_draft_base_page_text.TAB_DOCUMENTATION,
        )
        self.__delayed_publication_errors_tab = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.TAB_DELAYED_PUBLICATION_ERRORS}"]',
            name=notice_draft_base_page_text.TAB_DELAYED_PUBLICATION_ERRORS,
        )
        self.__integration_eis_tab = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.TAB_INTEGRATION_EIS}"]',
            name=notice_draft_base_page_text.TAB_INTEGRATION_EIS,
        )
        self.__footer_close_button = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{notice_draft_base_page_text.FOOTER_CLOSE_BTN}"]',
            name=notice_draft_base_page_text.FOOTER_CLOSE_BTN,
        )
        self.__footer_save_button = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{notice_draft_base_page_text.FOOTER_SAVE_BTN}"]',
            name=notice_draft_base_page_text.FOOTER_SAVE_BTN,
        )
        self.__footer_publish_button = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{notice_draft_base_page_text.FOOTER_PUBLISH_BTN}"]',
            name=notice_draft_base_page_text.FOOTER_PUBLISH_BTN,
        )
        self.__lot_tab_common_info = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.LOT_TAB_COMMON_INFO}"]',
            name=notice_draft_base_page_text.LOT_TAB_COMMON_INFO,
        )
        self.__lot_tab_customers = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.LOT_TAB_CUSTOMERS}"]',
            name=notice_draft_base_page_text.LOT_TAB_CUSTOMERS,
        )
        self.__lot_tab_tru = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.LOT_TAB_TRU}"]',
            name=notice_draft_base_page_text.LOT_TAB_TRU,
        )

    def procedure_tab_switch(self, tab_type: str) -> None:
        """
        Переключение вкладок извещения
        :param tab_type: Тип вкладки
        """
        with allure.step(f"Вкладка: {tab_type}"):
            match tab_type:
                case notice_draft_base_page_text.TAB_COMMON_INFO:
                    self.__common_info_tab.click()
                case notice_draft_base_page_text.TAB_PUBLICATION_ORDER:
                    self.__publication_order_tab.click()
                case notice_draft_base_page_text.TAB_LOT_LIST:
                    self.__lots_list_tab.click()
                case notice_draft_base_page_text.TAB_DOCUMENTATION:
                    self.__documentation_tab.click()
                case notice_draft_base_page_text.TAB_INTEGRATION_EIS:
                    self.__integration_eis_tab.click()
                case notice_draft_base_page_text.TAB_DELAYED_PUBLICATION_ERRORS:
                    self.__delayed_publication_errors_tab.click()
            # self.active_progress_bar.should_not_be_visible()

    def lot_tab(self, tab_type: str) -> None:
        """
        Переключение вкладок выбранного лота в извещении
        :param tab_type: Тип вкладки
        """
        with allure.step(f"Вкладка: {tab_type}"):
            match tab_type:
                case notice_draft_base_page_text.LOT_TAB_COMMON_INFO:
                    self.__lot_tab_common_info.click()
                case notice_draft_base_page_text.LOT_TAB_CUSTOMERS:
                    self.__lot_tab_customers.click()
                case notice_draft_base_page_text.LOT_TAB_TRU:
                    self.__lot_tab_tru.click()
            self.active_progress_bar.should_not_be_visible()

    def footer_button(self, button_type: str) -> None:
        with allure.step(f"Кнопка в футере: {button_type}"):
            match button_type:
                case notice_draft_base_page_text.FOOTER_CLOSE_BTN:
                    self.__footer_close_button.click()
                case notice_draft_base_page_text.FOOTER_SAVE_BTN:
                    self.__footer_save_button.click()
                case notice_draft_base_page_text.FOOTER_PUBLISH_BTN:
                    self.__footer_publish_button.click()
            # self.active_progress_bar.should_not_be_visible()
