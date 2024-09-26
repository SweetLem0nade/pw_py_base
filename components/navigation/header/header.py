from playwright.sync_api import Page

from components.navigation.header.text import header_text
from components.navigation.sidebar.sidebar_right import SideBarRight
from page_factory.button import Button
from page_factory.input import Input
from page_factory.list_box import ListBox
from page_factory.list_item import ListItem
from page_factory.title import Title
from pages.locators import Locators


class Header:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.sidebar_right = SideBarRight(page)

        self.__search_input = Input(
            page=page,
            locator='//input[contains(@name,"main-search")]',
            name='Поиск'
        )
        self.__search_listbox = ListBox(
            page=page,
            locator=f'//ul[@role="listbox"]{Locators.NOT_HIDDEN_NOT_DISABLED}',
            name='Выпадающее меню поиска'
        )
        self.__search_listbox_title = Title(
            page=page,
            locator=f'//ul[@role="listbox"]{Locators.NOT_HIDDEN_NOT_DISABLED}/div[.="{header_text.TITLE_LISTBOX}"]',
            name=header_text.TITLE_LISTBOX
        )
        self.__search_procedures_listitem = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{header_text.LIST_ITEM_PROCEDURES}"]',
            name=header_text.LIST_ITEM_PROCEDURES
        )
        self.__search_contracts_listitem = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{header_text.LIST_ITEM_CONTRACTS}"]',
            name=header_text.LIST_ITEM_CONTRACTS
        )
        self.__search_requests_listitem = ListItem(
            page=page,
            locator=f'//*{Locators.NOT_HIDDEN_NOT_DISABLED}/*[@role="option"][text()="{header_text.LIST_ITEM_REQUESTS}"]',
            name=header_text.LIST_ITEM_REQUESTS
        )
        self.__header_user_menu_button = Button(
            page=page,
            locator='//a/following-sibling::a[contains(@class,"logout")]',
            name='Меню пользователя'
        )

    def header_fill_search(self, value) -> None:
        self.__search_input.fill(value=value)
        self.__search_listbox.wait_for()
        self.__search_listbox_title.should_be_visible()
        self.__search_procedures_listitem.should_be_visible()
        self.__search_contracts_listitem.should_be_visible()
        self.__search_requests_listitem.should_be_visible()

    def header_user_menu_open(self) -> None:
        self.__header_user_menu_button.click()
