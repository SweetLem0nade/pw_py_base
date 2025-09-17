import glamor as allure
from playwright.sync_api import Page

from pages.page_components.navigation.sidebar.text import sidebar_right_text
from helpers.loguru_decorator import with_logging
from page_factory.box import Box
from page_factory.button import Button
from page_factory.title import Title


class SideBarRight:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.__menu_button = Button(
            page=page,
            locator='//div[starts-with(@id,"app-header")]//a[contains(@class,"logout")]',
            name="Меню",
        )
        self.__panel_box = Box(
            page=page,
            locator='//div[contains(@class,"panel etp-right-menu")]',
            name="Меню",
        )
        self.__panel_toolbar_box = Box(
            page=page,
            locator='//div[contains(@class,"panel etp-right-menu")]//div[starts-with(@class, "x-toolbar")]',
            name="Тулбар",
        )
        self.__toolbar_user_profile_button = Button(
            page=page,
            locator=f'//span[text()="{sidebar_right_text.BUTTON_USER_PROFILE}"]/ancestor::a[@role="button"]',
            name=sidebar_right_text.BUTTON_USER_PROFILE,
        )
        self.__toolbar_org_profile_button = Button(
            page=page,
            locator=f'//span[text()="{sidebar_right_text.BUTTON_ORG_PROFILE}"]/ancestor::a[@role="button"]',
            name=sidebar_right_text.BUTTON_ORG_PROFILE,
        )
        self.__toolbar_cache_button = Button(
            page=page,
            locator=f'//span[text()="{sidebar_right_text.BUTTON_CLEAN_CACHE}"]/ancestor::a[@role="button"]',
            name=sidebar_right_text.BUTTON_CLEAN_CACHE,
        )
        self.__toolbar_settings_button = Button(
            page=page,
            locator=f'//span[text()="{sidebar_right_text.BUTTON_SETTINGS}"]/ancestor::a[@role="button"]',
            name=sidebar_right_text.BUTTON_SETTINGS,
        )
        self.__toolbar_logout_button = Button(
            page=page,
            locator=f'//span[text()="{sidebar_right_text.BUTTON_LOGOUT}"]/ancestor::a[@role="button"]',
            name=sidebar_right_text.BUTTON_LOGOUT,
        )
        self.__toolbar_logout_exit_title = Title(
            page=page,
            locator=f'//div[text()="{sidebar_right_text.TITLE_LOGOUT}"]',
            name=sidebar_right_text.TITLE_LOGOUT,
        )
        self.__toolbar_logout_yes_button = Button(
            page=page,
            locator=f'//div[text()="{sidebar_right_text.TITLE_LOGOUT}"]//ancestor::div//a[.="Да"]',
            name="Да",
        )

    def __sidebar_open(self) -> None:
        self.__menu_button.click()

    def __is_sidebar_opened(self) -> None:
        self.__panel_box.wait_for()
        self.__panel_toolbar_box.wait_for()
        toolbar_buttons = [
            self.__toolbar_user_profile_button,
            self.__toolbar_org_profile_button,
            self.__toolbar_cache_button,
            self.__toolbar_settings_button,
            self.__toolbar_logout_button,
        ]
        [i.should_be_visible() for i in toolbar_buttons]

    def __logout_from_sidebar(self) -> None:
        self.__toolbar_logout_button.click()
        self.__toolbar_logout_exit_title.wait_for()
        self.__toolbar_logout_yes_button.click()

    @with_logging
    @allure.step("Выход из секции через правый сайдбар")
    def logout(self) -> None:
        self.__sidebar_open()
        self.__is_sidebar_opened()
        self.page.evaluate("window.localStorage.clear(); window.sessionStorage.clear();")
        self.__logout_from_sidebar()
