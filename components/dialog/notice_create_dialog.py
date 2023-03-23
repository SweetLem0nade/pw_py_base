import glamor as allure
from playwright.sync_api import Page

from components.dialog.text import notice_create_dialog_text
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.list_item import ListItem
from page_factory.picker import Picker
from page_factory.title import Title
from pages.text import purchase_type_text


class NoticeCreateDialog:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.__dialog_title = Title(
            page=page,
            locator=f'//div[@role="dialog"]//div[text()="{notice_create_dialog_text.CREATE_DRAFT_TITLE}"]',
            name=notice_create_dialog_text.CREATE_DRAFT_TITLE
        )
        self.__purchase_list_picker = Picker(
            page=page,
            locator='//input[@name="eis_type"]/../../div[contains(@id,"picker")]',
            name='Способ закупки'
        )
        self.__rq_without_eis_list_item = ListItem(
            page=page,
            locator=f'//*[@aria-hidden="false"]/*[@role="option"][text()="{purchase_type_text.CORP_RQ_WITHOUT_EIS}"]',
            name=purchase_type_text.CORP_RQ_WITHOUT_EIS
        )
        self.__create_draft_button = Button(
            page=page,
            locator=f'//div[@role="dialog"]//a[@aria-hidden="false"][.="{notice_create_dialog_text.CREATE_DRAFT_BTN}"]',
            name=notice_create_dialog_text.CREATE_DRAFT_BTN
        )

    def __is_notice_create_dialog_opened(self) -> None:
        self.__dialog_title.should_be_visible()
        self.__create_draft_button.should_be_visible()

    def __notice_create_dialog_create_draft(self, purchase_type: str) -> None:
        self.__purchase_list_picker.click()
        match purchase_type:
            case purchase_type_text.CORP_RQ_WITHOUT_EIS:
                self.__rq_without_eis_list_item.click(
                    purchase_type=purchase_type_text.CORP_RQ_WITHOUT_EIS
                )
        self.__create_draft_button.click()
        self.__dialog_title.should_not_be_visible()

    @with_logging
    def create_draft(self, purchase_type: str) -> None:
        with allure.step(f'Выбор способа закупки "{purchase_type}" и создание проекта'):
            self.__is_notice_create_dialog_opened()
            self.__notice_create_dialog_create_draft(purchase_type=purchase_type)
