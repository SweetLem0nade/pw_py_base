import allure
from playwright.sync_api import Page

import settings
from helpers.loguru_decorator import with_logging
from pages.base_page.base_page import BasePage
from pages.grid.procedures_grid_page import ProceduresGridPage
from pages.notice_draft.notice_draft_base_page.text import notice_draft_base_page_text
from pages.notice_draft.tabs.common_tab.common_tab_base_page import CommonTabPage
from pages.notice_draft.tabs.documentation_tab.documentation_tab_page import DocumentationTabPage
from pages.notice_draft.tabs.lot_list_tab.rq.lot_list_page import LotListPage
from pages.notice_draft.tabs.stage_dates_tab.rq.stages_tab_page import StagesTabPage
from pages.page_components.navigation.sidebar.text import sidebar_left_text
from services.grid_service import GridService
from services.sign_service import SignService


class ProcedureService:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.base_page = BasePage(page)
        self.procedures_grid_page = ProceduresGridPage(page)
        self.common_tab_page = CommonTabPage(page, base_page=self.base_page)
        self.stages_tab_page = StagesTabPage(page, base_page=self.base_page)
        self.lot_list_page = LotListPage(page, base_page=self.base_page)
        self.documentation_tab_page = DocumentationTabPage(page, base_page=self.base_page)
        self.grid_service = GridService(page)
        self.sign_service = SignService(page)

    @with_logging
    def create_draft_and_fill_stages(self, etp_purchase_method: str, eis_purchase_method: str) -> None:
        with allure.step(f"Создание закупки {etp_purchase_method} 223-ФЗ"):
            self.procedures_grid_page.sidebar_left.tree_procedures_choose_item(
                item_type=sidebar_left_text.TREELIST_ITEM_PROCEDURE_CREATE
            )
            self.procedures_grid_page.sidebar_left.notice_create_dialog.create_draft_by_manual(
                etp_purchase_method=etp_purchase_method, eis_purchase_method=eis_purchase_method
            )
            self.common_tab_page.etp_purchase_method_text.locator = (
                self.common_tab_page._etp_purchase_method_text_locator(purchase_method=etp_purchase_method)
            )
            self.common_tab_page.etp_purchase_method_text.name = self.common_tab_page._etp_purchase_method_text_name(
                purchase_method=etp_purchase_method
            )
            with allure.step(f'В черновике закупки отображается "Способ закупки ЭТП": {etp_purchase_method}'):
                self.common_tab_page.etp_purchase_method_text.should_be_visible()
            self.common_tab_page.fill_tab(check_texts=False, no_public_checkbox=False)
            self.stages_tab_page.fill_tab(etp_purchase_method=etp_purchase_method)

    @with_logging
    def create_and_fill_lot(self, customer) -> None:
        customer_short_name = customer.short_name
        with allure.step(f"Создание лота с заказчиком {customer_short_name}"):
            self.lot_list_page.LOT_CUSTOMER = customer_short_name
            self.lot_list_page.add_lot_from_dialog(with_plan=False)
            self.lot_list_page.fill_common_tab()
            self.lot_list_page.fill_customers_tab()
            self.lot_list_page.fill_tru_tab()
            self.documentation_tab_page.upload_file(file_path=settings.NOTICE_FILE)

    @with_logging
    def click_publish_click_yes(self) -> None:
        self.documentation_tab_page.footer_button(button_type=notice_draft_base_page_text.FOOTER_PUBLISH_BTN)
        self.base_page.alert_dialog.wait_alert_dialog2_click_yes()

    @with_logging
    @allure.step("Создание закупки")
    def create_procedure223(
        self,
        etp_purchase_method: str,
        eis_purchase_method: str,
        customer,
        is_sign_match_user: bool = None,
        is_m4d: bool = None,
    ) -> None:
        self.create_draft_and_fill_stages(
            etp_purchase_method=etp_purchase_method, eis_purchase_method=eis_purchase_method
        )
        self.create_and_fill_lot(customer=customer)
        self.click_publish_click_yes()
        self.sign_service.sign_by_signature_with_choose_plugin(is_sign_match_user=is_sign_match_user, is_m4d=is_m4d)
        self.grid_service.wait_toast_success_dialog_click_close()
        self.grid_service.search_procedure_in_grid()
