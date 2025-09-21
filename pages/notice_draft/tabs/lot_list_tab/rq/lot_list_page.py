import allure
from playwright.sync_api import Page

from helpers import helper
from helpers.loguru_decorator import with_logging
from page_factory.box import Box
from page_factory.button import Button
from page_factory.checkbox import Checkbox
from page_factory.input import Input
from page_factory.list_item import ListItem
from page_factory.picker import Picker
from pages.base_page.base_page import BasePage
from pages.locators import Locators
from pages.notice_draft.notice_draft_base_page.notice_draft_base_page import (
    NoticeDraftBasePage,
)
from pages.notice_draft.notice_draft_base_page.text import notice_draft_base_page_text
from pages.notice_draft.tabs.lot_list_tab.rq.text import rq_draft_lot_list_text
from pages.page_components.dialog.create_lot_dialog import CreateLotDialog
from pages.page_components.dialog.okpd2_okved2_dialog import Okpd2Okved2Dialog


# Вкладка "Список лотов"
class LotListPage(NoticeDraftBasePage):
    def __init__(self, page: Page, base_page: BasePage) -> None:
        super().__init__(page, base_page)
        self.base_page = base_page
        self.create_lot_dialog = CreateLotDialog(page)
        self.okpd2_okved2_dialog = Okpd2Okved2Dialog(page)

        self.lot_list_tab = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.TAB_LOT_LIST}"]',
            name=notice_draft_base_page_text.TAB_LOT_LIST,
        )
        self.lot_common_tab = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{rq_draft_lot_list_text.TAB_COMMON}"]',
            name=rq_draft_lot_list_text.TAB_COMMON,
        )
        self.lot_customers_tab = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{rq_draft_lot_list_text.TAB_CUSTOMERS}"]',
            name=rq_draft_lot_list_text.TAB_CUSTOMERS,
        )
        self.lot_tru_tab = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_BUTTON}[.="{rq_draft_lot_list_text.TAB_TRU}"]',
            name=rq_draft_lot_list_text.TAB_TRU,
        )
        self.add_lot = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{rq_draft_lot_list_text.BUTTON_ADD_LOT}"]',
            name=rq_draft_lot_list_text.BUTTON_ADD_LOT,
        )
        self.lot_with_plan = Checkbox(
            page=page,
            locator=f"{Locators.ACTIVE_DIALOG_BOX}{Locators.ACTIVE_CHECKBOX}",
            name=rq_draft_lot_list_text.BUTTON_ADD_LOT,
        )
        self.lot_common = Box(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_EXPANDED_BOX}[contains(@id,"notice-lot-common")]',
            name=notice_draft_base_page_text.LOT_TAB_COMMON_INFO,
        )
        self.lot_common_lot_name = Input(
            page=page,
            locator=f'{self.lot_common.locator}//input[@name="name"]',
            name=rq_draft_lot_list_text.LABEL_LOT_NAME,
        )
        self.lot_common_start_price = Input(
            page=page,
            locator=f'{self.lot_common.locator}//input[@name="initialSum"]',
            name=rq_draft_lot_list_text.LABEL_START_PRICE,
        )
        self.lot_common_order_pricing = Input(
            page=page,
            locator=f'{self.lot_common.locator}//textarea[@name="orderPricing"]',
            name=rq_draft_lot_list_text.LABEL_CONTRACT_ORDER_PRICING,
        )
        self.lot_common_delivery_place = Input(
            page=page,
            locator=f'{self.lot_common.locator}//input[@placeholder="Введите текст для поиска субъекта"]',
            name=rq_draft_lot_list_text.LABEL_DELIVERY_PLACE,
        )
        self.lot_common_delivery_address = Input(
            page=page,
            locator=f'{self.lot_common.locator}//textarea[@name="address"]',
            name=rq_draft_lot_list_text.LABEL_DELIVERY_ADDRESS,
        )
        self.add_customer_btn = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{rq_draft_lot_list_text.BUTTON_ADD_CUSTOMER}"]',
            name=rq_draft_lot_list_text.BUTTON_ADD_CUSTOMER,
        )
        self.add_customer_picker = Picker(
            page=page,
            locator=f"{Locators.ACTIVE_DIALOG}{Locators.COMBO_PICKER}",
            name=rq_draft_lot_list_text.TITLE_CHOOSE_ORG,
        )
        self.add_customer = ListItem(
            page=page,
            locator=f'{Locators.ACTIVE_LISTBOX}//*[.="{helper.get_user_from_env(user=rq_draft_lot_list_text.LOT_CUSTOMER, key="short_name")}"]',
            name=rq_draft_lot_list_text.TITLE_CHOOSE_ORG,
        )
        self.add_tru_btn = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{rq_draft_lot_list_text.BUTTON_ADD_TRU}"]',
            name=rq_draft_lot_list_text.BUTTON_ADD_TRU,
        )
        self.tru_name_cell = Input(
            page=page,
            locator=f"({Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}{Locators.GRIDCELL})[3]",
            name=rq_draft_lot_list_text.HEADER_TRU_NAME,
        )
        self.tru_name_cell_filled = Input(
            page=page,
            locator=f'({Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}{Locators.GRIDCELL})[3]//div[contains(text(),"{rq_draft_lot_list_text.TRU_NAME}")]',
            name=rq_draft_lot_list_text.HEADER_TRU_NAME,
        )
        self.tru_name_input = Input(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}//input[@name="additionalInfo"]',
            name=rq_draft_lot_list_text.HEADER_TRU_NAME,
        )
        self.tru_qty_cell = Input(
            page=page,
            locator=f"({Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}{Locators.GRIDCELL})[4]",
            name=rq_draft_lot_list_text.HEADER_TRU_QUANTITY,
        )
        self.tru_qty_cell_filled = Input(
            page=page,
            locator=f'({Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}{Locators.GRIDCELL})[4]//div[contains(text(),"{rq_draft_lot_list_text.TRU_QTY}")]',
            name=rq_draft_lot_list_text.TRU_QTY,
        )
        self.tru_qty_input = Input(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}//input[@name="qty"]',
            name=rq_draft_lot_list_text.HEADER_TRU_QUANTITY,
        )
        self.tru_okei_cell = Input(
            page=page,
            locator=f"({Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}{Locators.GRIDCELL})[5]",
            name=rq_draft_lot_list_text.HEADER_TRU_OKEI,
        )
        self.tru_okei_cell_filled = Input(
            page=page,
            locator=f'({Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}{Locators.GRIDCELL})[5]//div[contains(text(),"{rq_draft_lot_list_text.TRU_OKEI}")]',
            name=rq_draft_lot_list_text.TRU_OKEI,
        )
        self.tru_okei_input = Input(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}//input[@name="okei_name"]',
            name=rq_draft_lot_list_text.HEADER_TRU_OKEI,
        )
        self.tru_okei_list_item = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{rq_draft_lot_list_text.TRU_OKEI}"]',
            name=rq_draft_lot_list_text.TRU_OKEI,
        )
        self.tru_okpd2_input = Input(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}//a[.="Выберите ОКПД2"]',
            name=rq_draft_lot_list_text.BUTTON_ADD_OKPD2,
        )
        self.tru_okved2_input = Button(
            page=page,
            locator=f'{Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}//a[.="Выберите ОКВЭД2"]',
            name=rq_draft_lot_list_text.BUTTON_ADD_OKVED2,
        )

    def _add_new_lot_button(self) -> None:
        self.add_lot.click()
        self.base_page.active_dialog_body.should_be_visible()

    @with_logging
    @allure.step("Добавление нового лота")
    def add_lot_from_dialog(self, with_plan: bool) -> None:
        self.procedure_tab_switch(tab_type=notice_draft_base_page_text.TAB_LOT_LIST)
        self.base_page.is_page_with_tabs_opened()
        self._add_new_lot_button()
        self.create_lot_dialog.add_new_lot(with_plan)

    def add_multi_lots_from_dialog(self, with_plan: bool, lot_num: int) -> None:
        self._add_new_lot_button()
        self.create_lot_dialog.add_new_multi_lot(with_plan, lot_num)

    @with_logging
    def fill_common_tab(self, lot_num: int = None) -> None:
        with allure.step(f'Заполнение вкладки "{notice_draft_base_page_text.TAB_COMMON_INFO}"'):
            self.lot_common.should_be_visible()
            if lot_num is not None:
                for i in range(lot_num):
                    rq_draft_lot_list_text.START_PRICE = str(int(rq_draft_lot_list_text.START_PRICE) + i + 1000)
                    rq_draft_lot_list_text.LOT_NAME = f"{rq_draft_lot_list_text.LOT_NAME} {i + 1}"

                    self.lot_common_lot_name.fill(value=rq_draft_lot_list_text.LOT_NAME)
                    self.lot_common_start_price.fill(value=rq_draft_lot_list_text.START_PRICE)
                    self.lot_common_order_pricing.fill(value=rq_draft_lot_list_text.ORDER_PRICING)
                    self.lot_common_delivery_place.fill(value=rq_draft_lot_list_text.DELIVERY_PLACE)
                    self.lot_common_delivery_address.fill(value=rq_draft_lot_list_text.DELIVERY_ADDRESS)
            else:
                self.lot_common_lot_name.fill(value=rq_draft_lot_list_text.LOT_NAME)
                self.lot_common_start_price.fill(value=rq_draft_lot_list_text.START_PRICE)
                self.lot_common_order_pricing.fill(value=rq_draft_lot_list_text.ORDER_PRICING)
                self.lot_common_delivery_place.fill(value=rq_draft_lot_list_text.DELIVERY_PLACE)
                self.lot_common_delivery_address.fill(value=rq_draft_lot_list_text.DELIVERY_ADDRESS)

    @with_logging
    def fill_customers_tab(self) -> None:
        with allure.step(f'Заполнение вкладки "{notice_draft_base_page_text.LOT_TAB_CUSTOMERS}"'):
            self.lot_customers_tab.click()
            self.base_page.active_tab_in_tab_body.should_be_visible()
            self.add_customer_btn.click()
            self.add_customer_picker.click()
            self.add_customer.click()

    @with_logging
    def fill_tru_tab(self) -> None:
        with allure.step(f'Заполнение вкладки "{notice_draft_base_page_text.LOT_TAB_TRU}"'):
            self.lot_tru_tab.click()
            self.base_page.active_tab_in_tab_body.should_be_visible()
            self.add_tru_btn.click()
            self.tru_name_cell.double_click()
            self.tru_name_input.fill_with_enter(rq_draft_lot_list_text.TRU_NAME)
            self.tru_name_cell_filled.should_be_visible()
            self.tru_qty_cell.double_click()
            self.tru_qty_input.fill_with_enter(rq_draft_lot_list_text.TRU_QTY)
            self.tru_qty_cell_filled.should_be_visible()
            self.tru_okei_cell.double_click()
            self.tru_okei_input.fill(rq_draft_lot_list_text.TRU_OKEI)
            self.tru_okei_list_item.click()
            self.tru_okei_cell_filled.should_be_visible()
            self.tru_okpd2_input.click()
            self.tru_okpd2_input.click()
            self.okpd2_okved2_dialog.add_okpd2_from_dialog()
            self.okpd2_okved2_dialog.okpd2_cell_filled.should_be_visible()
            self.tru_okved2_input.click()
            self.okpd2_okved2_dialog.add_okved2_from_dialog()
            self.okpd2_okved2_dialog.okved2_cell_filled.should_be_visible()

    # def check_page_grid_texts(self) -> None:
    #     self.check_page_texts(
    #         module=rq_draft_stage_dates_text,
    #         num_strings=11,
    #         all_strings=False
    #     )

    # def fill_app_stage(self, date_start: str, date_end: str, time: str):
    #     self.app_start_date_cell.click()
    #     self.app_start_date_input.fill_and_click_enter(date_start)
    #     self.app_end_date_cell.click()
    #     self.app_end_date_input.fill_and_click_enter(date_end)
    #     self.app_end_time_cell.click()
    #     self.app_end_time_input.fill_and_click_enter(time)
    #
    # def fill_envelopes_stage(self, date: str, time: str):
    #     self.envelopes_stage_checkbox.check()
    #     self.envelopes_date_optional_cell.click()
    #     self.envelopes_date_optional_input.fill_and_click_enter(date)
    #     self.envelopes_time_optional_cell.click()
    #     self.envelopes_time_optional_input.fill_and_click_enter(time)
    #
    # def fill_review_stage(self, date: str):
    #     self.review_stage_checkbox.check()
    #     self.review_date_optional_cell.click()
    #     self.review_date_optional_input.fill_and_click_enter(date)
    #
    # def fill_total_stage(self, date: str, time: str):
    #     self.total_date_cell.click()
    #     self.total_date_input.fill_and_click_enter(date)
    #     self.total_time_cell.click()
    #     self.total_time_input.fill_and_click_enter(time)
    #
    # def fill_datetime(self, is_envelopes: bool, is_review: bool):
    #     """
    #     The fill_datetime function fills the date and time fields for each stage of procedure.
    #     :param is_envelopes: bool: Determine if the envelopes stage should be filled
    #     :param is_review: bool: Determine if the review stage should be filled
    #     """
    #     today = helper.date_plus_days(0)
    #     time_plus_30_minutes = helper.time_plus_minutes(30)
    #     time_plus_1_hour = helper.time_plus_hours(1)
    #     time_plus_2_hours = helper.time_plus_hours(2)
    #
    #     self.fill_app_stage(date_start=today, date_end=today, time=time_plus_30_minutes)
    #     if is_envelopes:
    #         self.fill_envelopes_stage(date=today, time=time_plus_1_hour)
    #     if is_review:
    #         self.fill_review_stage(date=today)
    #     self.fill_total_stage(date=today, time=time_plus_2_hours)
    #
    # @with_logging
    # @allure.step('Заполнение вкладки "Порядок размещения"')
    # def fill_tab(self, is_envelopes: bool, is_review: bool):
    #     self.open_lot_list_tab()
    #     self.check_page_grid_texts()
    #     self.fill_datetime(is_envelopes, is_review)
