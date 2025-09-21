import allure
from playwright.sync_api import Page

import settings
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.gridcell import Gridcell
from page_factory.radio import Radio
from page_factory.title import Title
from pages.locators import Locators
from pages.page_components.dialog.text import sign_dialog_text


class SignDialog:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.SIGN_CERTIFICATE = settings.SIGN_CERTIFICATE

        self.__sign_dialog_title = Title(
            page=page,
            locator=f'{Locators.ACTIVE_DIALOG}//div[text()="{sign_dialog_text.TITLE_SIGN_TEXT_DIALOG}"]',
            name=sign_dialog_text.TITLE_SIGN_TEXT_DIALOG,
        )
        self.__sign_dialog_sign_button = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}/*[.="{sign_dialog_text.BUTTON_SIGN}"]',
            name=sign_dialog_text.BUTTON_SIGN,
        )
        self.__choose_sign_dialog_title = Title(
            page=page,
            locator=f'{Locators.ACTIVE_DIALOG}//div[text()="{sign_dialog_text.TITLE_CHOOSE_SIGN_DIALOG}"]',
            name=sign_dialog_text.TITLE_CHOOSE_SIGN_DIALOG,
        )
        self.__certificate_cell = Gridcell(
            page=page,
            locator=f'{Locators.ACTIVE_DIALOG_BOX}{Locators.GRIDCELL}//*[.="{self.SIGN_CERTIFICATE}"]',
            name=self.SIGN_CERTIFICATE,
        )
        self.__choose_button = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}/*[.="{sign_dialog_text.CHOOSE_SIGN}"]',
            name=sign_dialog_text.CHOOSE_SIGN,
        )
        self.__continue_signing = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}/*[.="{sign_dialog_text.CONTINUE_SIGNING}"]',
            name=sign_dialog_text.CONTINUE_SIGNING,
        )
        self.__ok_signing = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}/*[.="{sign_dialog_text.OK_SIGNING}"]',
            name=sign_dialog_text.OK_SIGNING,
        )
        self.__yes_signing = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}/*[.="{sign_dialog_text.YES_SIGNING}"]',
            name=sign_dialog_text.YES_SIGNING,
        )
        self.__without_m4d_signing = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}/*[.="{sign_dialog_text.WITHOUT_M4D_SIGNING}"]',
            name=sign_dialog_text.WITHOUT_M4D_SIGNING,
        )

        # плагин
        self.__cryptopro_title = Title(
            page=page,
            locator=f'{Locators.ACTIVE_DIALOG}//div[text()="{sign_dialog_text.TITLE_CHOOSE_PLUGIN_DIALOG}"]',
            name=sign_dialog_text.TITLE_CHOOSE_PLUGIN_DIALOG,
        )
        self.__cryptopro_radio = Radio(
            page=page,
            locator=f'//label[.="{sign_dialog_text.CRYPTOPRO_RADIO}"]/parent::div//input',
            name=sign_dialog_text.CRYPTOPRO_RADIO,
        )

    @with_logging
    def sign_by_signature_with_choose_plugin(self, is_sign_match_user: bool = None, is_m4d: bool = None) -> None:
        with allure.step("Подписание ЭП и выбор плагина"):
            self.__sign_dialog_title.wait_for()
            self.__sign_dialog_sign_button.click()
            self.__cryptopro_title.wait_for()
            self.__cryptopro_radio.click()
            self.__choose_button.click()
            self.__choose_sign_dialog_title.wait_for()
            self.__certificate_cell.click()
            self.__choose_button.click()
            if not is_sign_match_user:
                self.__continue_signing.click()
                if self.__ok_signing.is_visible():
                    self.__ok_signing.click()
            if is_m4d:
                self.__sign_dialog_sign_button.click()
            if not is_m4d:
                self.__without_m4d_signing.click()
                self.__yes_signing.click()

    @with_logging
    def sign_by_signature(self) -> None:
        with allure.step("Подписание ЭП"):
            self.__sign_dialog_title.wait_for()
            self.__sign_dialog_sign_button.click()
            self.__choose_sign_dialog_title.wait_for()
            self.__certificate_cell.click()
            self.__choose_button.click()
