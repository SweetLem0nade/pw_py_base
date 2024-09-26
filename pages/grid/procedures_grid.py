from playwright.sync_api import Page

from page_factory.button import Button
from pages.base_page.base_page import BasePage
from pages.grid.text import procedures_grid_text


class ProceduresPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.lot_list_link = Button(
            page=page,
            locator=f'//td[contains(@class,"x-grid-cell")]//a[.="{procedures_grid_text.LOT_LIST_LINK}"]',
            name=procedures_grid_text.LOT_LIST_LINK,
        )
