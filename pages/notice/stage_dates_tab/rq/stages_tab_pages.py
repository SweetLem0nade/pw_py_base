from playwright.sync_api import Page

from page_factory.button import Button
from page_factory.checkbox import Checkbox
from page_factory.input import Input
from pages.notice.notice_draft_base_page import NoticeDraftBasePage
from pages.notice.stage_dates_tab.rq.text import rq_draft_stage_dates_text
from pages.notice.text import notice_draft_base_page_text


# [ Вкладка "Порядок размещения" ]
class StagesTabPage(NoticeDraftBasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.stages_dates_tab = Button(
            page=page,
            locator=f'//a[.="{notice_draft_base_page_text.PUBLICATION_ORDER_TAB}"][@aria-hidden="false"]',
            name=notice_draft_base_page_text.PUBLICATION_ORDER_TAB
        )
        self.envelopes_stage_checkbox = Checkbox(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES}"]'
                    f'/../preceding-sibling::td//span[@role="button"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES
        )
        self.review_stage_checkbox = Checkbox(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_REVIEW}"]'
                    f'/../preceding-sibling::td//span[@role="button"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_REVIEW
        )
        self.app_start_date_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START
        )
        self.app_end_date_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END
        )
        self.envelopes_date_optional_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES
        )
        self.review_date_optional_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_REVIEW}"]'
                    f'/../following-sibling::td/div[.="дд.мм.гггг"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_REVIEW
        )
        self.app_start_time_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START}"]'
                    f'/../following-sibling::td/div[.="Нажмите, чтобы указать вручную"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_START
        )
        self.app_end_time_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END}"]'
                    f'/../following-sibling::td/div[.="чч:мм"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_APP_END
        )
        self.envelopes_time_optional_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES}"]'
                    f'/../following-sibling::td/div[.="чч:мм"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_ENVELOPES
        )
        self.total_time_input = Input(
            page=page,
            locator=f'//div[.="{rq_draft_stage_dates_text.GRIDCELL_STAGE_TOTAL}"]'
                    f'/../following-sibling::td/div[.="чч:мм"]',
            name=rq_draft_stage_dates_text.GRIDCELL_STAGE_TOTAL
        )

    def open_stages_tab(self):
        self.stages_dates_tab.click()
        self.loading_box.should_not_be_visible()

    def check_page_grid_texts(self) -> None:
        self.check_page_texts(
            module=rq_draft_stage_dates_text,
            num_strings=11,
            all_strings=False
        )
