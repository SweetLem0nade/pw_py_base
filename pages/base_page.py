import glamor as allure
from playwright.sync_api import Page
from requests import Response

import settings
from components.dialog.alert_dialog import AlertDialog
from components.navigation.header.header import Header
from components.navigation.sidebar.sidebar_left import SideBarLeft
from helpers.helper import get_module_strings
from helpers.loguru_decorator import with_logging
from page_factory.box import Box
from page_factory.text import Text


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.sidebar_left = SideBarLeft(page)
        self.header = Header(page)
        self.common_dialog = AlertDialog(page)

        self.procedure_name = None
        self.active_tab = None

        # Базовые локаторы
        self.NOT_HIDDEN_NOT_DISABLED = '[@aria-hidden="false"][@aria-disabled="false"]'
        self.ARIA_DISABLED = '[@aria-disabled="true"]'
        self.ACTIVE_TABLIST = f'//*[@role="tablist"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_TAB_EXPANDED_BOX = f'//*[@role="tabpanel"][@aria-expanded="true"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.DISABLED_TAB_EXPANDED_BOX = f'//*[@role="tabpanel"][@aria-expanded="true"]{self.ARIA_DISABLED}'
        self.ACTIVE_TAB_IN_TAB_EXPANDED_BOX = f'//*[@role="tabpanel"][@aria-expanded="true"][@aria-multiselectable="true"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_DIALOG = f'//*[@role="dialog"][not(contains(@id,("ghost")))]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_DIALOG_BOX = f'//*[@role="dialog"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_ALERT_DIALOG = f'//*[@role="alertdialog"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_ALERT_DIALOG_BOX = f'//*[@role="dialog"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_PROGRESS_BAR = f'//div[@role="progressbar"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_BUTTON = f'//*[@role="button"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_LISTBOX = f'//ul[@role="listbox"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_CHECKBOX = f'//input[@type="checkbox"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.GRID_CHECK_COLUMN = f'//*[@class="x-grid-checkcolumn"][@role="button"]'
        self.ACTIVE_RADIO = f'//input[@type="radio"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_TEXTAREA = f'//textarea{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_INPUT = f'//input{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_TAB_BUTTON = f'//a[@role="tab"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.LEFT_TREELIST = f'//*[contains(@class,"treelist-mainmenu")]'
        self.ACTIVE_RIGHT_MENU = f'//*[contains(@class,"panel etp-right-menu")][not(contains(@style,"display: none"))]'
        self.ACTIVE_MENU = f'//*[@role="menu"]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_TOOLBAR_HEADER_BOX = f'//*[@role="toolbar"][contains(@id,"app-header")]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.ACTIVE_TOOLBAR_FOOTER_BOX = f'//*[@role="toolbar"][contains(@id,"sticky-toolbar")]{self.NOT_HIDDEN_NOT_DISABLED}'
        self.GRIDCELL = f'//td[@role="gridcell"]'
        self.COMBO_PICKER = f'//*[contains(@id,"picker")]'
        self.INPUT_FILE = f'//input[@type="file"]'

        self.active_progress_bar = Box(
            page=page,
            locator=self.ACTIVE_PROGRESS_BAR,
            name='Прогресс бар'
        )
        self.active_tab_body = Box(
            page=page,
            locator=self.ACTIVE_TAB_EXPANDED_BOX,
            name='Тело активной вкладки'
        )
        self.active_tab_in_tab_body = Box(
            page=page,
            locator=self.ACTIVE_TAB_IN_TAB_EXPANDED_BOX,
            name='Тело активной внутренней вкладки'
        )
        self.disabled_tab_body = Box(
            page=page,
            locator=self.DISABLED_TAB_EXPANDED_BOX,
            name='Тело активной вкладки (disabled)'
        )
        self.active_dialog_body = Box(
            page=page,
            locator=self.ACTIVE_DIALOG_BOX,
            name='Тело активного диалогового окна'
        )
        self.active_alert_dialog_body = Box(
            page=page,
            locator=self.ACTIVE_ALERT_DIALOG_BOX,
            name='Тело активного диалогового окна'
        )
        self.active_tablist_body = Box(
            page=page,
            locator=f'{self.ACTIVE_TABLIST}',
            name='Панель вкладок страницы'
        )
        self.active_footer_body = Box(
            page=page,
            locator=f'{self.ACTIVE_TOOLBAR_FOOTER_BOX}',
            name='Футер страницы'
        )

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

    @with_logging
    @allure.step('Проверка открытия страницы')
    def is_page_opened(self) -> None:
        self.active_progress_bar.should_not_be_visible()
        self.active_tab_body.should_be_visible()
        self.active_tablist_body.should_be_visible()
        self.active_footer_body.should_be_visible()

    @with_logging
    @allure.step('Проверка, что активная вкладка не заблокирована')
    def is_tab_not_disabled(self) -> None:
        self.active_progress_bar.should_not_be_visible()
        self.disabled_tab_body.should_not_be_visible()

    @with_logging
    @allure.step('Проверка текста активной вкладки/компонента')
    def check_active_box_texts(self, xpath: str, module: object, all_strings: bool, num_strings: int = None) -> None:
        texts = get_module_strings(module, all_strings=all_strings, num_strings=num_strings)
        for text_value in texts:
            locator = f"{xpath}//*[contains(text(),'{text_value}')]"
            text_data = Text(self.page, locator=locator, name=text_value)
            text_data.should_be_visible()
