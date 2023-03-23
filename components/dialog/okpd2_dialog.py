import glamor as allure
from playwright.sync_api import Page

from components.dialog.text import create_lot_dialog_text, okpd2_dialog_text
from page_factory.button import Button
from page_factory.checkbox import Checkbox
from page_factory.gridcell import Gridcell
from page_factory.input import Input
from pages.base_page import BasePage
from pages.notice.lot_list_tab.rq.text import rq_draft_lot_list_text


class OKPD2Dialog(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.OKPD2_CODE = '69.10.19.000'
        self.OKPD2_NAME = 'Услуги юридические прочие'

        self.__okpd2_input = Input(
            page=page,
            locator=f'{self.ACTIVE_DIALOG_BOX}//input[not(contains(@aria-haspopup,"true"))]',
            name=rq_draft_lot_list_text.BTN_ADD_LOT
        )
        self.__find_btn = Button(
            page=page,
            locator=f'{self.ACTIVE_BUTTON}[.="{okpd2_dialog_text.BUTTON_FIND}"]',
            name=okpd2_dialog_text.BUTTON_FIND
        )
        self.__okpd2_cell = Input(
            page=page,
            locator=f'{self.ACTIVE_DIALOG_BOX}{self.GRIDCELL}//*[.="{self.OKPD2_CODE}"]',
            name=self.OKPD2_CODE
        )
        self.__add_code_btn = Button(
            page=page,
            locator=f'{self.ACTIVE_BUTTON}[.="{okpd2_dialog_text.BUTTON_ADD_CODE}"]',
            name=okpd2_dialog_text.BUTTON_ADD_CODE
        )
        self.__added_code_in_grid_btn = Button(
            page=page,
            locator=f'{self.ACTIVE_BUTTON}[.="{okpd2_dialog_text.BUTTON_ADD_CODE}"]',
            name=okpd2_dialog_text.BUTTON_ADD_CODE
        )

    def add_okpd2_from_dialog(self, num: int = 0) -> None:
        with allure.step('Добавление ОКПД2'):
            self.active_dialog_body.should_be_visible()
            self.__okpd2_input.fill(self.OKPD2_CODE)
            self.__find_btn.click()
            self.__okpd2_cell.click()
            self.__add_code_btn.click()
            self.__added_code_in_grid_btn.should_be_visible_nth(num)
