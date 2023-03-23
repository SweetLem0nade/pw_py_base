import glamor as allure
from loguru import logger
from playwright.sync_api import Page

from helpers import helper
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.checkbox import Checkbox
from page_factory.input import Input
from page_factory.text import Text
from pages.notice.common_tab.rq.text import rq_draft_common_text
from pages.notice.notice_draft_base_page import NoticeDraftBasePage
from pages.notice.text import notice_draft_base_page_text


# [ Вкладка "Общая информация" ]
class CommonTabPage(NoticeDraftBasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.procedure_fill_name = ('TEST' + f'{helper.current_datetime_custom()}')

        self.__common_page_tab = Button(
            page=page,
            locator=f'{self.ACTIVE_TAB_BUTTON}[.="{notice_draft_base_page_text.TAB_COMMON_INFO}"]',
            name=notice_draft_base_page_text.TAB_COMMON_INFO
        )
        self.__procedure_name_input = Input(
            page=page,
            locator=f'//span[text()="{rq_draft_common_text.LABEL_PROCEDURE_NAME}"]/ancestor::label/'
                    f'following-sibling::div//textarea[@name="name"]',
            name=rq_draft_common_text.LABEL_PROCEDURE_NAME
        )
        self.__no_public_checkbox = Checkbox(
            page=page,
            locator=f'({self.ACTIVE_CHECKBOX}[@name="noPublic"])[2]',
            name=rq_draft_common_text.LABEL_NO_PUBLIC
        )

    def __check_dates(self, xpath) -> None:
        date_create = helper.notice_create_date_current()
        text_data = Text(
            page=self.page,
            locator=f'{xpath}//*[contains(text(),"{date_create}")]',
            name=f'{rq_draft_common_text.LABEL_CREATED} {date_create}'
        )
        text_data.should_be_visible_nth(0)
        text_data.name = f'{rq_draft_common_text.LABEL_LAST_UPDATED} {date_create}'
        text_data.should_be_visible_nth(1)

    def __check_suiz(self, xpath):
        suiz_text = self.page.url[-6:]
        text_data = Text(
            page=self.page,
            locator=f'{xpath}//*[contains(text(),"{suiz_text}")]',
            name=f'{rq_draft_common_text.LABEL_SUIZ} {suiz_text}'
        )
        text_data.should_be_visible()

    @with_logging
    def check_page_texts_and_dates(self, xpath) -> None:
        with allure.step(f'Проверка дат и текста'):
            module = rq_draft_common_text
            self.__check_suiz(xpath=xpath)
            self.__check_dates(xpath=xpath)
            self.check_active_box_texts(xpath=xpath, module=module, num_strings=None, all_strings=True)

    def __procedure_title_fill(self) -> None:
        self.__procedure_name_input.fill(self.procedure_fill_name)
        self.procedure_name = self.procedure_fill_name
        logger.info(f'Введено наименование процедуры: {self.procedure_name}')

    def __no_public_checkbox_switch(self, state) -> None:
        match state:
            case 'check':
                self.__no_public_checkbox.check()
                self.__no_public_checkbox.is_checked()
            case 'uncheck':
                self.__no_public_checkbox.uncheck()
                self.__no_public_checkbox.is_unchecked()

    @with_logging
    @allure.step('Заполнение вкладки "Общая информация"')
    def fill_tab(self, no_public_checkbox: str, check_texts: bool = None) -> None:
        self.is_page_opened()
        if check_texts is True:
            self.check_page_texts_and_dates(xpath=self.active_tab_body.locator)
        self.__procedure_title_fill()
        self.__no_public_checkbox_switch(no_public_checkbox)
