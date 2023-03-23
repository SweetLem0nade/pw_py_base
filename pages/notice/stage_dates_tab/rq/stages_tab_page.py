import glamor as allure
from playwright.sync_api import Page

from helpers import helper
from helpers.loguru_decorator import with_logging
from page_factory.checkbox import Checkbox
from page_factory.input import Input
from pages.notice.notice_draft_base_page import NoticeDraftBasePage
from pages.notice.stage_dates_tab.rq.text import rq_draft_stage_dates_text
from pages.notice.text import notice_draft_base_page_text


# Вкладка "Порядок размещения"
class StagesTabPage(NoticeDraftBasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.__envelopes_stage_checkbox = Checkbox(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES}"]'
                    f'/../preceding-sibling::td//{self.GRID_CHECK_COLUMN}',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES
        )
        self.__review_stage_checkbox = Checkbox(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_REVIEW}"]'
                    f'/../preceding-sibling::td//{self.GRID_CHECK_COLUMN}',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_REVIEW
        )
        self.__app_start_date_cell = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START
        )
        self.__app_start_date_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]/..//input',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START
        )
        self.__app_end_date_cell = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END
        )
        self.__app_end_date_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]/..//input',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END
        )
        self.__envelopes_date_optional_cell = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES
        )
        self.__envelopes_date_optional_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]/..//input',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES
        )
        self.__review_date_optional_cell = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_REVIEW}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_REVIEW
        )
        self.__review_date_optional_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_REVIEW}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]/..//input',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_REVIEW
        )
        self.__app_start_time_cell = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START}"]'
                    f'/../following-sibling::td/div[.="Нажмите, чтобы указать вручную"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START
        )
        self.__app_start_time_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START}"]'
                    f'/../following-sibling::td/div[.="Нажмите, чтобы указать вручную"]/..//input',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START
        )
        self.__app_end_time_cell = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END}"]'
                    f'/../following-sibling::td/div[.="чч:мм"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END
        )
        self.__app_end_time_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END}"]'
                    f'/../following-sibling::td//input',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END
        )
        self.__envelopes_time_optional_cell = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES}"]'
                    f'/../following-sibling::td/div[.="чч:мм"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES
        )
        self.__envelopes_time_optional_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES}"]'
                    f'/../following-sibling::td/div[.="чч:мм"]/..//input',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES
        )
        self.__total_date_cell = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_TOTAL}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_TOTAL
        )
        self.__total_date_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_TOTAL}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]/..//input',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_TOTAL
        )
        self.__total_time_cell = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_TOTAL}"]'
                    f'/../following-sibling::td/div[.="чч:мм"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_TOTAL
        )
        self.__total_time_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_TOTAL}"]'
                    f'/../following-sibling::td/div[.="чч:мм"]/..//input',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_TOTAL
        )

    def __fill_app_stage(self, date_start: str, date_end: str, time: str):
        self.__app_start_date_cell.click()
        self.__app_start_date_input.fill_with_enter(date_start)
        self.__app_end_date_cell.click()
        self.__app_end_date_input.fill_with_enter(date_end)
        self.__app_end_time_cell.click()
        self.__app_end_time_input.fill_with_enter(time)

    def __fill_envelopes_stage(self, date: str, time: str):
        self.__envelopes_stage_checkbox.check()
        self.__envelopes_date_optional_cell.click()
        self.__envelopes_date_optional_input.fill_with_enter(date)
        self.__envelopes_time_optional_cell.click()
        self.__envelopes_time_optional_input.fill_with_enter(time)

    def __fill_review_stage(self, date: str):
        self.__review_stage_checkbox.check()
        self.__review_date_optional_cell.click()
        self.__review_date_optional_input.fill_with_enter(date)

    def __fill_total_stage(self, date: str, time: str):
        self.__total_date_cell.click()
        self.__total_date_input.fill_with_enter(date)
        self.__total_time_cell.click()
        self.__total_time_input.fill_with_enter(time)

    def __fill_datetime(self, is_envelopes: bool, is_review: bool):
        """
        The fill_datetime function fills the date and time fields for each stage of procedure.
        :param is_envelopes: bool: Determine if the envelopes stage should be filled
        :param is_review: bool: Determine if the review stage should be filled
        """
        today = helper.date_plus_days(0)
        time_plus_30_minutes = helper.time_plus_minutes(30)
        time_plus_1_hour = helper.time_plus_hours(1)
        time_plus_2_hours = helper.time_plus_hours(2)

        self.__fill_app_stage(date_start=today, date_end=today, time=time_plus_30_minutes)
        if is_envelopes:
            self.__fill_envelopes_stage(date=today, time=time_plus_1_hour)
        if is_review:
            self.__fill_review_stage(date=today)
        self.__fill_total_stage(date=today, time=time_plus_2_hours)

    @with_logging
    @allure.step('Заполнение вкладки "Порядок размещения"')
    def fill_tab(self, is_envelopes: bool, is_review: bool, check_texts: bool = None):
        self.procedure_tab_switch(tab_type=notice_draft_base_page_text.TAB_PUBLICATION_ORDER)
        self.is_page_opened()
        if check_texts is True:
            self.check_active_box_texts(
                xpath=self.active_tab_body.locator,
                module=rq_draft_stage_dates_text,
                num_strings=11,
                all_strings=False
            )
        self.__fill_datetime(is_envelopes, is_review)
