from helpers import helper
from pages.auth.auth_bo.auth_bo_page import AuthBackOfficePage
from pages.auth.auth_elk.auth_elk_page import AuthElkPage
from pages.auth.auth_eruz.auth_eruz_page import AuthEruzPage
from pages.grid.procedures_grid import ProceduresPage
from pages.notice_draft.notice_draft_base_page.notice_draft_base_page import (
    NoticeDraftBasePage,
)
from pages.notice_draft.tabs.common_tab.common_tab_base_page import CommonTabPage
from pages.notice_draft.tabs.documentation_tab.documentation_tab_page import (
    DocumentationTabPage,
)
from pages.notice_draft.tabs.lot_list_tab.rq.lot_list_page import LotListPage
from pages.notice_draft.tabs.stage_dates_tab.rq.stages_tab_page import StagesTabPage


class TestBase:

    @staticmethod
    def _get_user_data(user: str) -> tuple[str, str]:
        """Helper method to get user data from environment variables.

        Args:
            user: User identifier (e.g., 'CUSTOMER1_TESTOOS')

        Returns:
            tuple: (login, role) - User's login and role
        """
        login = helper.get_user_from_env(user=user, key="login")
        role = helper.get_user_from_env(user=user, key="role")
        return login, role

    """Передача экземпляров переменных в тесты для
    последующей инъекции из inject_pages_to_class
    """
    auth_elk_page: AuthElkPage = None
    auth_eruz_page: AuthEruzPage = None
    auth_bo_page: AuthBackOfficePage = None
    procedures_page: ProceduresPage = None
    notice_draft_page: NoticeDraftBasePage = None
    common_tab_page: CommonTabPage = None
    stages_tab_page: StagesTabPage = None
    lot_list_page: LotListPage = None
    documentation_tab_page: DocumentationTabPage = None
