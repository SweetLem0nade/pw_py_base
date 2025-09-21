from playwright.sync_api import Page

from helpers.loguru_decorator import with_logging
from pages.grid.procedures_grid_page import ProceduresGridPage


class GridService:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.procedures_grid_page = ProceduresGridPage(page)

    @with_logging
    def wait_toast_success_dialog_click_close(self):
        self.procedures_grid_page.toast_dialog.wait_toast_success_dialog_click_close()

    @with_logging
    def search_procedure_in_grid(self):
        self.procedures_grid_page.search_procedure_in_grid()
