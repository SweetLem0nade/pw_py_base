import glamor as allure
from loguru import logger
from playwright.sync_api import Page

from helpers import helper
from helpers.loguru_decorator import with_logging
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
        self.procedure_fill_name = ('TEST' + f'{helper.current_time()}')

        self.procedure_name_input = Input(
            page=page,
            locator=f'//span[text()="{rq_draft_common_text.LABEL_PROCEDURE_NAME}"]/ancestor::label/'
                    f'following-sibling::div//textarea[@name="name"]',
            name=rq_draft_common_text.LABEL_PROCEDURE_NAME
        )
        self.no_public_checkbox = Checkbox(
            page=page,
            locator=f'(//input[@type="checkbox"][@name="noPublic"])[2]',
            name='Закупка не подлежит размещению в открытых частях ЕИС и АС Оператора'
        )

    def check_page_dates(self) -> None:
        func_name = self.check_page_dates.__name__
        date_create = helper.notice_create_date_current()
        text_data = Text(
            page=self.page,
            locator=f'//*[@role="tabpanel"][@aria-expanded="true"]//*[contains(text(),"{date_create}")]',
            name='Дата создания/обновления'
        )
        with allure.step(f'Создано: {date_create}'):
            text_data.should_be_visible_nth(0)
        logger.info(f'[{func_name}] -> Найден [TEXT] Создано: {date_create}')

        with allure.step(f'Последнее обновление: {date_create}'):
            text_data.should_be_visible_nth(1)
        logger.info(f'[{func_name}] -> Найден [TEXT] Последнее обновление: {date_create}')

    def check_suiz(self):
        func_name = self.check_suiz.__name__
        suiz_text = self.page.url[-6:]
        text_data = Text(
            page=self.page,
            locator=f'//*[@role="tabpanel"][@aria-expanded="true"]//*[contains(text(),"{suiz_text}")]',
            name='СУИЗ'
        )
        with allure.step(f'СУИЗ: {suiz_text}'):
            text_data.should_be_visible()
        logger.info(f'[{func_name}]       -> Найден [TEXT] СУИЗ: {suiz_text}')

    @with_logging
    def check_page_texts_and_dates(self) -> None:
        with allure.step(f'Проверка даты и текста на вкладке "Общая информация"'):
            module = rq_draft_common_text
            self.is_notice_draft_page_opened()
            self.check_suiz()
            self.check_page_dates()
            self.check_page_texts(module=module, num_strings=None, all_strings=True)

    def procedure_title_fill(self) -> None:
        self.procedure_name_input.fill(self.procedure_fill_name, validate_value=True)
        self.procedure_name = self.procedure_fill_name
        logger.info(f'Введено наименование процедуры: {self.procedure_name}')

    def no_public_checkbox_switch(self, state) -> None:
        match state:
            case 'check':
                self.no_public_checkbox.check()
                self.no_public_checkbox.is_checked()
            case 'uncheck':
                self.no_public_checkbox.uncheck()
                self.no_public_checkbox.is_unchecked()

    @with_logging
    @allure.step('Заполнение вкладки "Общая информация"')
    def fill_tab(self, no_public_checkbox: str) -> None:
        self.procedure_title_fill()
        self.no_public_checkbox_switch(no_public_checkbox)
