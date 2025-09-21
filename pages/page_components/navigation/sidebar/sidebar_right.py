import glamor as allure
from playwright.sync_api import Page

from helpers.loguru_decorator import with_logging
from page_factory.box import Box
from page_factory.button import Button
from page_factory.title import Title
from pages.page_components.navigation.sidebar.text import sidebar_right_text


class SideBarRight:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.menu_button = Button(
            page=page,
            locator='//div[starts-with(@id,"app-header")]//a[contains(@class,"logout")]',
            name="Меню",
        )
        self.panel_box = Box(
            page=page,
            locator='//div[contains(@class,"panel etp-right-menu")]',
            name="Меню",
        )
        self.panel_toolbar_box = Box(
            page=page,
            locator='//div[contains(@class,"panel etp-right-menu")]//div[starts-with(@class, "x-toolbar")]',
            name="Тулбар",
        )
        self.toolbar_user_profile_button = Button(
            page=page,
            locator=f'//span[text()="{sidebar_right_text.BUTTON_USER_PROFILE}"]/ancestor::a[@role="button"]',
            name=sidebar_right_text.BUTTON_USER_PROFILE,
        )
        self.toolbar_org_profile_button = Button(
            page=page,
            locator=f'//span[text()="{sidebar_right_text.BUTTON_ORG_PROFILE}"]/ancestor::a[@role="button"]',
            name=sidebar_right_text.BUTTON_ORG_PROFILE,
        )
        self.toolbar_cache_button = Button(
            page=page,
            locator=f'//span[text()="{sidebar_right_text.BUTTON_CLEAN_CACHE}"]/ancestor::a[@role="button"]',
            name=sidebar_right_text.BUTTON_CLEAN_CACHE,
        )
        self.toolbar_settings_button = Button(
            page=page,
            locator=f'//span[text()="{sidebar_right_text.BUTTON_SETTINGS}"]/ancestor::a[@role="button"]',
            name=sidebar_right_text.BUTTON_SETTINGS,
        )
        self.toolbar_logout_button = Button(
            page=page,
            locator=f'//span[text()="{sidebar_right_text.BUTTON_LOGOUT}"]/ancestor::a[@role="button"]',
            name=sidebar_right_text.BUTTON_LOGOUT,
        )
        self.toolbar_logout_exit_title = Title(
            page=page,
            locator=f'//div[text()="{sidebar_right_text.TITLE_LOGOUT}"]',
            name=sidebar_right_text.TITLE_LOGOUT,
        )
        self.toolbar_logout_yes_button = Button(
            page=page,
            locator=f'//div[text()="{sidebar_right_text.TITLE_LOGOUT}"]//ancestor::div//a[.="Да"]',
            name="Да",
        )

    def _sidebar_open(self) -> None:
        self.menu_button.click()

    def _is_sidebar_opened(self) -> None:
        self.panel_box.wait_for()
        self.panel_toolbar_box.wait_for()
        toolbar_buttons = [
            self.toolbar_user_profile_button,
            self.toolbar_org_profile_button,
            self.toolbar_cache_button,
            self.toolbar_settings_button,
            self.toolbar_logout_button,
        ]
        [i.should_be_visible() for i in toolbar_buttons]

    def _logout_from_sidebar(self) -> None:
        self.toolbar_logout_button.click()
        self.toolbar_logout_exit_title.wait_for()
        self.toolbar_logout_yes_button.click()

    @with_logging
    @allure.step("Выход из секции через правый сайдбар")
    def logout(self) -> None:
        self._sidebar_open()
        self._is_sidebar_opened()
        self.page.evaluate("window.localStorage.clear(); window.sessionStorage.clear();")
        self._logout_from_sidebar()
