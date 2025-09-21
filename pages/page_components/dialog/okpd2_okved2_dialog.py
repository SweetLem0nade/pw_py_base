import glamor as allure
from playwright.sync_api import Page

from page_factory.button import Button
from page_factory.gridcell import Gridcell
from page_factory.input import Input
from pages.base_page.base_page import BasePage
from pages.locators import Locators
from pages.page_components.dialog.text import okpd2_okved2_dialog_text


class Okpd2Okved2Dialog(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.code_search_input = Input(
            page=page,
            locator=f'{Locators.ACTIVE_DIALOG_BOX}//input[not(contains(@aria-haspopup,"true"))]',
            name=okpd2_okved2_dialog_text.INPUT_SEARCH_CODE,
        )
        self.find_btn = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{okpd2_okved2_dialog_text.BUTTON_FIND}"]',
            name=okpd2_okved2_dialog_text.BUTTON_FIND,
        )
        self.okpd2_cell = Gridcell(
            page=page,
            locator=f'{Locators.ACTIVE_DIALOG_BOX}{Locators.GRIDCELL}//*[.="{okpd2_okved2_dialog_text.OKPD2_CODE}"]',
            name=okpd2_okved2_dialog_text.OKPD2_CODE,
        )
        self.okved2_cell = Gridcell(
            page=page,
            locator=f'{Locators.ACTIVE_DIALOG_BOX}{Locators.GRIDCELL}//*[.="{okpd2_okved2_dialog_text.OKVED2_CODE}"]',
            name=okpd2_okved2_dialog_text.OKVED2_CODE,
        )
        self.add_code_btn = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{okpd2_okved2_dialog_text.BUTTON_ADD_CODE}"]',
            name=okpd2_okved2_dialog_text.BUTTON_ADD_CODE,
        )
        self.okpd2_cell_filled = Gridcell(
            page=page,
            locator=f'({Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}{Locators.GRIDCELL})[7]//a[contains(text(),"{okpd2_okved2_dialog_text.OKPD2_CODE}")]',
            name=okpd2_okved2_dialog_text.OKPD2_CODE,
        )
        self.okved2_cell_filled = Gridcell(
            page=page,
            locator=f'({Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX}{Locators.GRIDCELL})[8]//a[contains(text(),"{okpd2_okved2_dialog_text.OKVED2_CODE}")]',
            name=okpd2_okved2_dialog_text.OKVED2_CODE,
        )

    def add_okpd2_from_dialog(self, num: int = 0) -> None:
        with allure.step("Добавление ОКПД2"):
            self.active_dialog_body.wait_for()
            self.code_search_input.fill(okpd2_okved2_dialog_text.OKPD2_CODE)
            self.find_btn.click()
            self.okpd2_cell.click()
            self.add_code_btn.click()

    def add_okved2_from_dialog(self, num: int = 0) -> None:
        with allure.step("Добавление ОКВЭД2"):
            self.active_dialog_body.wait_for()
            self.code_search_input.fill(okpd2_okved2_dialog_text.OKVED2_CODE)
            self.find_btn.click()
            self.okved2_cell.click()
            self.add_code_btn.click()
