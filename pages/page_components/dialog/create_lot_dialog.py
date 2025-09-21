import glamor as allure
from playwright.sync_api import Page

from page_factory.button import Button
from page_factory.checkbox import Checkbox
from page_factory.gridcell import Gridcell
from pages.base_page.base_page import BasePage
from pages.locators import Locators
from pages.notice_draft.tabs.lot_list_tab.rq.text import rq_draft_lot_list_text
from pages.page_components.dialog.text import create_lot_dialog_text


class CreateLotDialog(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.__lot_with_plan = Checkbox(
            page=page,
            locator=f"{Locators.ACTIVE_DIALOG_BOX}{Locators.ACTIVE_CHECKBOX}",
            name=rq_draft_lot_list_text.BUTTON_ADD_LOT,
        )
        self.__add_btn = Button(
            page=page,
            locator=f'{Locators.ACTIVE_BUTTON}[.="{create_lot_dialog_text.BUTTON_ADD}"]',
            name=rq_draft_lot_list_text.BUTTON_ADD_LOT,
        )
        self.__new_lot_cell = Gridcell(
            page=page,
            locator=f'{Locators.GRIDCELL}[.="{create_lot_dialog_text.GRIDCELL_NEW_LOT}"]',
            name=rq_draft_lot_list_text.BUTTON_ADD_LOT,
        )
        # //*[normalize-space() = "Начальная (максимальная) цена договора"]

    def __with_plan_checkbox_switch(self, state: bool) -> None:
        match state:
            case True:
                self.__lot_with_plan.check()
                self.__lot_with_plan.is_checked()
            case False:
                self.__lot_with_plan.uncheck()
                self.__lot_with_plan.is_unchecked()

    def __add_lot_from_dialog(self, lot_num: int = None) -> None:
        """
        Добавление лота через диалоговое окно
        :param lot_num: Номер добавляемого лота, начинается с 0, если лот 1, то аргумент не указывается
        """
        self.__add_btn.click()
        if lot_num is None:
            self.__new_lot_cell.should_be_visible_nth(0)
        elif lot_num is not None:
            self.__new_lot_cell.should_be_visible_nth(lot_num)

    def add_new_lot(self, with_plan: bool) -> None:
        with allure.step("Добавление лота"):
            self.__with_plan_checkbox_switch(with_plan)
            self.__add_lot_from_dialog(lot_num=None)

    def add_new_multi_lot(self, with_plan: bool, lot_num: int) -> None:
        with allure.step(f"Добавление лота №{lot_num + 1}"):
            self.__with_plan_checkbox_switch(with_plan)
            self.__add_lot_from_dialog(lot_num)
