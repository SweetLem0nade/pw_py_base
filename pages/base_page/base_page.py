import glamor as allure
from playwright.sync_api import Page
from requests import Response

import settings
from helpers.helper import get_module_strings
from helpers.loguru_decorator import with_logging
from page_factory.box import Box
from page_factory.text import Text
from pages.locators import Locators
from pages.page_components.dialog.alert_dialog import AlertDialog
from pages.page_components.dialog.sign_dialog import SignDialog
from pages.page_components.dialog.toast_dialog import ToastDialog
from pages.page_components.navigation.header.header import Header
from pages.page_components.navigation.sidebar.sidebar_left import SideBarLeft


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

        """Инициализация компонентов при первом вызове ниже"""
        self._sidebar_left = None
        self._header = None
        self._alert_dialog = None
        self._sign_dialog = None
        self._toast_dialog = None

        self.active_progress_bar = Box(
            page=page,
            locator=Locators.ACTIVE_PROGRESS_BAR,
            name="Прогресс бар"
        )
        self.active_tab_body = Box(
            page=page,
            locator=Locators.ACTIVE_TAB_EXPANDED_BOX,
            name="Тело активной вкладки",
        )
        self.active_tab_in_tab_body = Box(
            page=page,
            locator=Locators.ACTIVE_TAB_IN_TAB_EXPANDED_BOX,
            name="Тело активной внутренней вкладки",
        )
        self.disabled_tab_body = Box(
            page=page,
            locator=Locators.DISABLED_TAB_EXPANDED_BOX,
            name="Тело активной вкладки (disabled)",
        )
        self.active_dialog_body = Box(
            page=page,
            locator=Locators.ACTIVE_DIALOG_BOX,
            name="Тело активного диалогового окна",
        )
        self.active_alert_dialog_body = Box(
            page=page,
            locator=Locators.ACTIVE_ALERT_DIALOG_BOX,
            name="Тело активного диалогового окна",
        )
        self.active_tablist_body = Box(
            page=page,
            locator=f"{Locators.ACTIVE_TABLIST}",
            name="Панель вкладок страницы",
        )
        self.active_footer_body = Box(
            page=page,
            locator=f"{Locators.ACTIVE_TOOLBAR_FOOTER_BOX}",
            name="Футер страницы",
        )

    """Ленивая инициализация компонентов"""

    @property
    def sidebar_left(self):
        if self._sidebar_left is None:
            self._sidebar_left = SideBarLeft(self.page)
        return self._sidebar_left

    @property
    def header(self):
        if self._header is None:
            self._header = Header(self.page)
        return self._header

    @property
    def alert_dialog(self):
        if self._alert_dialog is None:
            self._alert_dialog = AlertDialog(self.page)
        return self._alert_dialog

    @property
    def sign_dialog(self):
        if self._sign_dialog is None:
            self._sign_dialog = SignDialog(self.page)
        return self._sign_dialog

    @property
    def toast_dialog(self):
        if self._toast_dialog is None:
            self._toast_dialog = ToastDialog(self.page)
        return self._toast_dialog

    @with_logging
    def visit(self, url: str) -> Response | None:
        with allure.step(f'Переход по ссылке "{url}"'):
            return self.page.goto(url, wait_until="networkidle")

    @with_logging
    def reload(self) -> Response | None:
        with allure.step(f'Перезагрузка страницы "{self.page.url}"'):
            return self.page.reload(wait_until="domcontentloaded")

    @with_logging
    def logout_by_link(self) -> Response | None:
        with allure.step(f'Выход с площадки через ссылку "{settings.BASE_CORP_URL}/#logout"'):
            self.page.evaluate("window.localStorage.clear(); window.sessionStorage.clear();")
            return self.page.goto(f"{settings.BASE_CORP_URL}/#logout")

    @with_logging
    @allure.step("Проверка открытия страницы со вкладками")
    def is_page_with_tabs_opened(self) -> None:
        # self.active_progress_bar.wait_for_hidden()
        self.disabled_tab_body.wait_for_hidden()
        self.active_footer_body.wait_for()

    @with_logging
    @allure.step("Проверка, что активная вкладка не заблокирована")
    def is_tab_not_disabled(self) -> None:
        self.active_progress_bar.wait_for_hidden()
        self.disabled_tab_body.wait_for_hidden()

    @with_logging
    @allure.step("Проверка текста активной вкладки/компонента")
    def check_active_box_texts(self, xpath: str, module: object, all_strings: bool, num_strings: int = None) -> None:
        texts = get_module_strings(module, all_strings=all_strings, num_strings=num_strings)
        for text_value in texts:
            locator = f"{xpath}//*[contains(text(),'{text_value}')]"
            text_data = Text(self.page, locator=locator, name=text_value)
            text_data.wait_for()
