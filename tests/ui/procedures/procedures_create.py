import glamor as allure
import pytest

import settings
from components.navigation.sidebar.text import sidebar_left_text
from data.parameters import params
from fixtures.page_fixtures import common_tab_page
from helpers.loguru_decorator import with_logging
from pages.auth.auth_elk.auth_elk_page import AuthElkPage
from pages.base_page.text import purchase_methods_text
from pages.grid.procedures_grid import ProceduresPage
from pages.notice_draft.notice_draft_base_page.notice_draft_base_page import NoticeDraftBasePage
from pages.notice_draft.notice_draft_base_page.text import notice_draft_base_page_text
from pages.notice_draft.tabs.common_tab.common_tab_base_page import CommonTabPage
from pages.notice_draft.tabs.documentation_tab.documentation_tab_page import DocumentationTabPage
from pages.notice_draft.tabs.lot_list_tab.rq.lot_list_page import LotListPage
from pages.notice_draft.tabs.stage_dates_tab.rq.stages_tab_page import StagesTabPage

customer = 'customer1_testoos'


@allure.epic('UI - Создание процедур')
class TestProceduresCreate:

    @allure.feature('Создание черновиков всех КОРП процедур')
    @allure.story('Создание всех типов процедур без ЕИС')
    @allure.description(
        'Авторизация под заказчиком \n' +
        'Открыть меню "Создать закупку" \n' +
        'Выбор способа закупок ЭТП без интеграции ЕИС" \n' +
        'Нажатие на "Создать закупку" \n' +
        'Проверка отображения выбранного способа закупки ЭТП в черновике закупки" \n' +
        'Выход из секции через кнопку выхода'
    )
    @allure.severity('BLOCKER')
    @with_logging
    @pytest.mark.parametrize(**params.all_corp_etp_purchase_methods)
    @pytest.mark.smoke
    def test01_create_all_corp_procedure_drafts(
        self,
        etp_purchase_method: str,
        auth_elk_page: AuthElkPage,
        procedures_page: ProceduresPage,
        notice_draft_page: NoticeDraftBasePage,
        common_tab_page: CommonTabPage
    ):
        auth_elk_page.auth_by_login_password(
            user=customer
        )
        procedures_page.sidebar_left.tree_procedures_choose_item(
            item_type=sidebar_left_text.TREELIST_ITEM_PROCEDURE_CREATE
        )
        procedures_page.sidebar_left.notice_create_dialog.create_draft_by_manual(
            etp_purchase_method=etp_purchase_method,
            eis_purchase_method=purchase_methods_text.WITHOUT_EIS
        )
        common_tab_page.etp_purchase_method_text.locator = common_tab_page.etp_purchase_method_text_locator(
            purchase_method=etp_purchase_method
        )
        common_tab_page.etp_purchase_method_text.name = common_tab_page.etp_purchase_method_text_name(
            purchase_method=etp_purchase_method
        )
        with allure.step(f'В черновике закупки отображается "Способ закупки ЭТП": {etp_purchase_method}'):
            common_tab_page.etp_purchase_method_text.should_be_visible()
        notice_draft_page.logout_by_link()

    @allure.feature('Создание черновиков всех КОРП процедур')
    @allure.story('Создание всех типов процедур без ЕИС')
    @allure.description(
        'Авторизация под заказчиком \n' +
        'Открыть меню "Создать закупку" \n' +
        'Выбор способа закупок ЭТП без интеграции ЕИС" \n' +
        'Нажатие на "Создать закупку" \n' +
        'Проверка отображения выбранного способа закупки ЭТП в черновике закупки" \n' +
        'Выход из секции через кнопку выхода'
    )
    @allure.severity('BLOCKER')
    @with_logging
    @pytest.mark.parametrize(**params.all_corp_etp_purchase_methods)
    @pytest.mark.smoke
    def test02_create_all_corp_procedure_drafts_and_publish(
        self,
        etp_purchase_method: str,
        auth_elk_page: AuthElkPage,
        procedures_page: ProceduresPage,
        notice_draft_page: NoticeDraftBasePage,
        common_tab_page: CommonTabPage,
        stages_tab_page: StagesTabPage,
        lot_list_page: LotListPage,
        documentation_tab_page: DocumentationTabPage
    ):
        auth_elk_page.auth_by_login_password(
            user=customer
        )
        procedures_page.sidebar_left.tree_procedures_choose_item(
            item_type=sidebar_left_text.TREELIST_ITEM_PROCEDURE_CREATE
        )
        procedures_page.sidebar_left.notice_create_dialog.create_draft_by_manual(
            etp_purchase_method=etp_purchase_method,
            eis_purchase_method=purchase_methods_text.WITHOUT_EIS
        )

        common_tab_page.etp_purchase_method_text.locator = common_tab_page.etp_purchase_method_text_locator(
            purchase_method=etp_purchase_method
        )
        common_tab_page.etp_purchase_method_text.name = common_tab_page.etp_purchase_method_text_name(
            purchase_method=etp_purchase_method
        )
        with allure.step(f'В черновике закупки отображается "Способ закупки ЭТП": {etp_purchase_method}'):
            common_tab_page.etp_purchase_method_text.should_be_visible()

        common_tab_page.fill_tab(
            check_texts=False,
            no_public_checkbox='uncheck'
        )
        stages_tab_page.fill_tab(
            etp_purchase_method=etp_purchase_method
        )
        lot_list_page.LOT_CUSTOMER = customer
        lot_list_page.add_lot_from_dialog(
            with_plan='uncheck'
        )
        lot_list_page.fill_common_tab()
        lot_list_page.fill_customers_tab()
        lot_list_page.fill_tru_tab()
        documentation_tab_page.upload_file(
            file_path=settings.NOTICE_FILE
        )
        documentation_tab_page.footer_button(button_type=notice_draft_base_page_text.FOOTER_PUBLISH_BTN),
        documentation_tab_page.alert_dialog.wait_alert_dialog2_click_yes()
        documentation_tab_page.sign_dialog.sign_by_signature_with_choose_plugin()
        notice_draft_page.logout_by_link()

# @allure.feature('Создание процедуры и валидация содержимого вкладок')
# @allure.story('Запрос котировок')
# @allure.description(
#     'Авторизация под заказчиком \n' +
#     'Открыть меню "Создать закупку" \n' +
#     'Создать способ закупки: "Запрос котировок без еис" \n' +
#     'Проверка формы "Редактировать проект закупки" \n' +
#     'Выход из секции через кнопку выхода'
# )
# @allure.severity('NORMAL')
# @pytest.mark.smoke
# @with_logging
# def test02_create_procedure_validate(
#         self,
#         auth_page: AuthPage,
#         procedures_page: ProceduresPage,
#         notice_draft_page: NoticeDraftBasePage,
#         common_tab_page: CommonTabPage,
#         stages_tab_page: StagesTabPage,
#         lot_list_page: LotListPage,
# ):
#     auth_page.auth_by_login_password(
#         user=customer
#     )
#     procedures_page.sidebar_left.tree_procedures_choose_item(
#         item_type=sidebar_left_text.PROCEDURE_CREATE_TREELIST_ITEM
#     )
#     procedures_page.sidebar_left.notice_create_dialog.create_draft(
#         purchase_type=purchase_type_text.CORP_RQ_WITHOUT_EIS
#     )
#     common_tab_page.fill_tab(
#         check_texts=True,
#         no_public_checkbox='uncheck'
#     )
#     stages_tab_page.fill_tab(
#         check_texts=True,
#         is_envelopes=False, is_review=False
#     )
#     lot_list_page.add_lot_from_dialog(check='uncheck')
#     lot_list_page.fill_common_tab()
#     lot_list_page.fill_customers_tab()
#     lot_list_page.fill_tru_tab()
