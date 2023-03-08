import glamor as allure
from playwright.sync_api import Page
from requests import Response

import settings
from components.dialog.common_dialog import CommonDialog
from components.navigation.header.header import Header
from components.navigation.sidebar.sidebar_left import SideBarLeft
from helpers.loguru_decorator import with_logging


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.sidebar_left = SideBarLeft(page)
        self.header = Header(page)
        self.common_dialog = CommonDialog(page)
        self.procedure_name = None

    @with_logging
    def visit(self, url: str) -> Response | None:
        with allure.step(f'Переход по ссылке "{url}"'):
            return self.page.goto(url, wait_until='networkidle')

    @with_logging
    def reload(self) -> Response | None:
        with allure.step(f'Перезагрука страницы "{self.page.url}"'):
            return self.page.reload(wait_until='domcontentloaded')

    @with_logging
    def logout_by_link(self) -> Response | None:
        with allure.step(f'Выход с площадки через ссылку "{settings.BASE_URL}/#logout"'):
            return self.page.goto(f'{settings.BASE_URL}/#logout')
