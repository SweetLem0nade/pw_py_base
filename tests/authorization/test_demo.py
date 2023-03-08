import glamor as allure
import pytest

from components.navigation.sidebar.text import sidebar_left_text
from data.parameters import params_for_tests
from helpers import helper
from helpers.loguru_decorator import with_logging
from pages.auth.auth_page import AuthPage
from pages.notice.common_tab.rq.common_tab_page import CommonTabPage
from pages.notice.notice_draft_base_page import NoticeDraftBasePage
from pages.notice.stage_dates_tab.rq.stages_tab_pages import StagesTabPage
from pages.procedures.procedures_page import ProceduresPage
from pages.text import purchase_type_text


@allure.epic('Авторизация')
class TestAuth:

    @allure.feature('Проверка авторизации под разными ролями')
    @allure.story('3 пользователя')
    @allure.severity('BLOCKER')  # BLOCKER, CRITICAL, NORMAL, MINOR, TRIVIAL
    @with_logging
    @pytest.mark.parametrize(**params_for_tests.auth_by_customer_supplier_operator)
    @pytest.mark.smoke
    def test01_authorization(
            self,
            user: str,
            auth_page: AuthPage,
            procedures_page: ProceduresPage
    ):
        allure.dynamic.description(
            f'Авторизация под ролью "{helper.get_user_data(user)[2]}" \n' +
            f'Пользователь "{helper.get_user_data(user)[0]}" \n' +
            'Выход из секции через кнопку выхода'
        )
        auth_page.auth_by_login_password(
            user=user
        )
        procedures_page.header.sidebar_right.logout()

    @allure.feature('Создание процедуры')
    @allure.story('Запрос котировок')
    @allure.description(
        'Авторизация под заказчиком \n' +
        'Открыть меню "Создать закупку" \n' +
        'Создать способ закупки: "Запрос котировок без еис" \n' +
        'Выход из секции через кнопку выхода'
    )
    @allure.severity('BLOCKER')
    @with_logging
    @pytest.mark.smoke
    def test02_create_procedure(
            self,
            auth_page: AuthPage,
            procedures_page: ProceduresPage,
            notice_draft_page: NoticeDraftBasePage
    ):
        auth_page.auth_by_login_password(
            user='customer1_testoos'
        )
        procedures_page.sidebar_left.tree_procedures_choose_item(
            item_type=sidebar_left_text.PROCEDURE_CREATE_TREELIST_ITEM
        )
        procedures_page.sidebar_left.notice_create_dialog.create_draft(
            purchase_type=purchase_type_text.CORP_RQ_WITHOUT_EIS
        )
        notice_draft_page.header.sidebar_right.logout()

    @allure.feature('Создание процедуры и валидация содержимого вкладок')
    @allure.story('Запрос котировок')
    @allure.description(
        'Авторизация под заказчиком \n' +
        'Открыть меню "Создать закупку" \n' +
        'Создать способ закупки: "Запрос котировок без еис" \n' +
        'Проверка формы "Редактировать проект закупки" \n' +
        'Выход из секции через кнопку выхода'
    )
    @allure.severity('NORMAL')
    @pytest.mark.smoke
    @with_logging
    def test03_create_procedure_validate(
            self,
            auth_page: AuthPage,
            procedures_page: ProceduresPage,
            notice_draft_page: NoticeDraftBasePage,
            common_tab_page: CommonTabPage,
            stages_tab_page: StagesTabPage
    ):
        auth_page.auth_by_login_password(
            user='customer1_testoos'
        )
        procedures_page.sidebar_left.tree_procedures_choose_item(
            item_type=sidebar_left_text.PROCEDURE_CREATE_TREELIST_ITEM
        )
        procedures_page.sidebar_left.notice_create_dialog.create_draft(
            purchase_type=purchase_type_text.CORP_RQ_WITHOUT_EIS
        )
        common_tab_page.check_page_texts_and_dates()
        common_tab_page.fill_tab(no_public_checkbox='check')
        stages_tab_page.open_stages_tab()
        stages_tab_page.check_page_grid_texts()
        stages_tab_page.header.sidebar_right.logout()
