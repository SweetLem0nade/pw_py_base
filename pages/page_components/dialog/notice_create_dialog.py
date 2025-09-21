import glamor as allure
from playwright.sync_api import Page

from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.list_item import ListItem
from page_factory.picker import Picker
from page_factory.radio import Radio
from page_factory.title import Title
from pages.base_page.text import purchase_methods_text, purchase_type_text
from pages.locators import Locators
from pages.page_components.dialog.text import notice_create_dialog_text


class NoticeCreateDialog:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.dialog_title = Title(
            page=page,
            locator=f'//div[@role="dialog"]//div[text()="{notice_create_dialog_text.TITLE_CREATE_DRAFT}"]',
            name=notice_create_dialog_text.TITLE_CREATE_DRAFT,
        )
        self.manual_radio = Radio(
            page=page,
            locator=f'//label[.="{notice_create_dialog_text.RADIO_MANUAL}"]/parent::div//input',
            name=notice_create_dialog_text.RADIO_MANUAL,
        )
        self.etp_purchase_method_list_picker = Picker(
            page=page,
            locator='//input[@name="etp_type"]/../../div[contains(@id,"picker")]',
            name="Способ закупки ЭТП",
        )
        self.eis_purchase_method_list_picker = Picker(
            page=page,
            locator=f'//input[@placeholder="{notice_create_dialog_text.INPUT_PLACEHOLDER_MANUAL_EIS_PURCHASE_TYPE}"]'
            f'/../../div[contains(@id,"picker")]',
            name=notice_create_dialog_text.INPUT_PLACEHOLDER_MANUAL_EIS_PURCHASE_TYPE,
        )
        self.etp_zk_corp_list_item = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{purchase_type_text.CORP_ZK}"]',
            name=purchase_type_text.CORP_ZK,
        )
        self.etp_ok_corp_list_item = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{purchase_type_text.CORP_OK}"]',
            name=purchase_type_text.CORP_OK,
        )
        self.etp_zp_corp_list_item = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{purchase_type_text.CORP_ZP}"]',
            name=purchase_type_text.CORP_ZP,
        )
        self.etp_zpp_corp_list_item = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{purchase_type_text.CORP_ZPP}"]',
            name=purchase_type_text.CORP_ZPP,
        )
        self.etp_auc_corp_list_item = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{purchase_type_text.CORP_AUC}"]',
            name=purchase_type_text.CORP_AUC,
        )
        self.etp_po_corp_list_item = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{purchase_type_text.CORP_PO}"]',
            name=purchase_type_text.CORP_PO,
        )
        self.without_eis_list_item = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{purchase_methods_text.WITHOUT_EIS}"]',
            name=purchase_methods_text.WITHOUT_EIS,
        )
        self.eis_purchase_method_from_etp_list_picker = Picker(
            page=page,
            locator='//input[@name="eis_type"]/../../div[contains(@id,"picker")]',
            name="Способ закупки",
        )
        self.zk_without_eis_list_item = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{purchase_methods_text.CORP_ZK_WITHOUT_EIS}"]',
            name=purchase_methods_text.CORP_ZK_WITHOUT_EIS,
        )
        self.create_draft_button = Button(
            page=page,
            locator=f'{Locators.ACTIVE_DIALOG}//a{Locators.NOT_HIDDEN_NOT_DISABLED}[.="{notice_create_dialog_text.BUTTON_CREATE_DRAFT}"]',
            name=notice_create_dialog_text.BUTTON_CREATE_DRAFT,
        )

    def _is_notice_create_dialog_opened(self) -> None:
        self.dialog_title.should_be_visible()
        self.create_draft_button.should_be_visible()

    def _create_draft_by_purchase_method(self, purchase_method: str) -> None:
        self.eis_purchase_method_from_etp_list_picker.click()
        match purchase_method:
            case purchase_methods_text.CORP_ZK_WITHOUT_EIS:
                self.zk_without_eis_list_item.click()

        self.create_draft_button.click()
        self.dialog_title.should_not_be_visible()

    def _create_draft_by_manual(self, etp_purchase_method: str, eis_purchase_method: str) -> None:
        self.manual_radio.click()
        self.etp_purchase_method_list_picker.click()
        match etp_purchase_method:
            case purchase_type_text.CORP_ZK:
                self.etp_zk_corp_list_item.click()
            case purchase_type_text.CORP_OK:
                self.etp_ok_corp_list_item.click()
            case purchase_type_text.CORP_AUC:
                self.etp_auc_corp_list_item.click()
            case purchase_type_text.CORP_ZP:
                self.etp_zp_corp_list_item.click()
            case purchase_type_text.CORP_ZPP:
                self.etp_zpp_corp_list_item.click()
            case purchase_type_text.CORP_PO:
                self.etp_po_corp_list_item.click()

        self.eis_purchase_method_list_picker.click()
        self.page.wait_for_load_state(state="networkidle")

        match eis_purchase_method:
            case purchase_methods_text.WITHOUT_EIS:
                self.without_eis_list_item.click()

        self.create_draft_button.click()
        self.dialog_title.wait_for_hidden()

    @with_logging
    def create_draft_by_manual(self, etp_purchase_method: str, eis_purchase_method: str) -> None:
        with allure.step(
            f'Выбор способа закупки ЭТП: "{etp_purchase_method}", '
            f"Выбор способа закупки ЕИС: {eis_purchase_method} "
            f"и создание черновика"
        ):
            self._is_notice_create_dialog_opened()
            self._create_draft_by_manual(
                etp_purchase_method=etp_purchase_method,
                eis_purchase_method=eis_purchase_method,
            )

    @with_logging
    def create_draft_by_purchase_method(self, purchase_method: str) -> None:
        with allure.step(f'Выбор способа закупки: "{purchase_method}" и создание черновика'):
            self._is_notice_create_dialog_opened()
            self._create_draft_by_purchase_method(purchase_method=purchase_method)
