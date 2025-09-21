from playwright.sync_api import Page

from helpers.loguru_decorator import with_logging
from pages.page_components.dialog.sign_dialog import SignDialog


class SignService:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.sign_dialog = SignDialog(page)

    @with_logging
    def sign_by_signature_with_choose_plugin(self, is_sign_match_user: bool = None, is_m4d: bool = None) -> None:
        self.sign_dialog.sign_by_signature_with_choose_plugin(is_sign_match_user=is_sign_match_user, is_m4d=is_m4d)

    @with_logging
    def sign_by_signature(self) -> None:
        self.sign_dialog.sign_by_signature()
