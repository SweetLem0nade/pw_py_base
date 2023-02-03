import allure
from loguru import logger
from playwright.sync_api import Page

from help.loguru_decorator import with_logging
from help.helper import Helper
from pages.procedure.enum.notice_rq import Tab, CommonInfo, Footer


class Notice:
    def __init__(self, page: Page):
        self.page = page
        self.procedure_name = ("TEST" + f'{Helper.current_time}')
        self.tab_scroller_left = "//div[contains(@class,'x-box-scroller-left')][not(contains(@style,'display:none'))]"
        self.tab_scroller_right = "//div[contains(@class,'x-box-scroller-right')][not(contains(@style,'display:none'))]"
        self.validate_container = "(//div[.='Редактировать проект закупки']/parent::div)[1]"

    @with_logging
    @allure.step("Проверка формы 'Редактировать проект закупки'")
    def check_edit_draft_form(self):
        self.page.locator(self.validate_container).wait_for()
        enum_list = list(map(lambda x: x.value, CommonInfo._member_map_.values()))
        suiz_text = self.page.url[-6:]
        create_time_text = Helper.notice_create_time(tz='+03:00')
        enum_list.insert(1, create_time_text)
        enum_list.insert(3, create_time_text)
        enum_list.insert(6, suiz_text)
        n = 0
        for i in enum_list:
            with allure.step(f"Проверка текста: {enum_list[n]}"):
                assert (self.page.get_by_role("tabpanel", name=Tab.TAB_COMMON_INFO).get_by_text(i, exact=True).
                        first.is_visible()), '\n' + f"Ожидаемый текст не найден: {enum_list[n]}"
                # print('\n' + f"[Успешно найден текст]: {enum_list[n]}")
                logger.info(f"[Успешно найден текст]: {enum_list[n]}")
                n += 1

    @with_logging
    @allure.step("Вкладка: {tab_type}")
    def procedure_tab(self, tab_type):
        match tab_type:
            case Tab.TAB_COMMON_INFO:
                self.page.get_by_role("tab", name=Tab.TAB_COMMON_INFO).click()
            case Tab.TAB_PUBLICTION_ORDER:
                self.page.get_by_role("tab", name=Tab.TAB_PUBLICTION_ORDER).click()
            case Tab.TAB_LOT_LIST:
                self.page.get_by_role("tab", name=Tab.TAB_LOT_LIST).click()
            case Tab.TAB_DOCUMENTATION:
                self.page.get_by_role("tab", name=Tab.TAB_DOCUMENTATION).click()
            case Tab.TAB_INTEGRATION_EIS:
                self.page.get_by_role("tab", name=Tab.TAB_INTEGRATION_EIS).click()
            case Tab.TAB_DELAYED_PUBLICATION_ERRORS:
                self.page.get_by_role("tab", name=Tab.TAB_DELAYED_PUBLICATION_ERRORS).click()
            case "scroller_left":
                self.page.locator(self.tab_scroller_left).hover()
                self.page.mouse.down()
                self.page.wait_for_timeout(3000)
                self.page.mouse.up()
            case "scroller_right":
                self.page.locator(self.tab_scroller_right).hover()
                self.page.locator(self.tab_scroller_right).all_text_contents()
                self.page.mouse.down()
                self.page.wait_for_timeout(3000)
                self.page.mouse.up()

    @with_logging
    @allure.step("Кнопка (footer): {button_type}")
    def footer_button(self, button_type):
        match button_type:
            case Footer.BUTTON_CLOSE:
                self.page.get_by_role("button", name=Footer.BUTTON_CLOSE).click()
            case Footer.BUTTON_SAVE:
                self.page.get_by_role("button", name=Footer.BUTTON_SAVE).click()
            case Footer.BUTTON_PUBLISH:
                self.page.get_by_role("button", name=Footer.BUTTON_PUBLISH).click()

    # Общая информация
    @with_logging
    @allure.step("Наименование закупки: {self.procedure_name}'")
    def procedure_title(self):
        self.page.get_by_label(CommonInfo.LABEL_PROCEDURE_NAME).fill(self.procedure_name)

    # Порядок размещения
    # Список лотов
    # Документация
