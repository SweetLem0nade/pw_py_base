from playwright.sync_api import Page

from page_factory.button import Button
from pages.base_page import BasePage
from pages.procedures.text import procedures_page_text


class ProceduresPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.lot_list_link = Button(
            page=page,
            locator=f'//td[contains(@class,"x-grid-cell-last")]//a[.="{procedures_page_text.LOT_LIST_LINK}"]',
            name=procedures_page_text.LOT_LIST_LINK,
        )
