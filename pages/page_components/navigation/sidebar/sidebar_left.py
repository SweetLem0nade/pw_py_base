import glamor as allure
from playwright.sync_api import Page

from helpers.loguru_decorator import with_logging
from page_factory.box import Box
from page_factory.treelist_item import TreeListItem
from pages.page_components.dialog.notice_create_dialog import NoticeCreateDialog
from pages.page_components.navigation.sidebar.text import sidebar_left_text


class SideBarLeft:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.notice_create_dialog = NoticeCreateDialog(page)

        self.procedures_treelistitem = TreeListItem(
            page=page,
            locator=f'//li[@id="ext-treelistitem-1"]//div[text()="{sidebar_left_text.TREELIST_ITEM_PROCEDURES}"]',
            name=sidebar_left_text.TREELIST_ITEM_PROCEDURES,
        )
        self.procedures_treelist_box = Box(
            page=page,
            locator='//li[@id="ext-treelistitem-1"]/ul[@class="x-treelist-container"]',
            name=sidebar_left_text.TREELIST_ITEM_PROCEDURES,
        )
        self.procedure_create_treelistitem = TreeListItem(
            page=page,
            locator=f'//li[@id="ext-treelistitem-1"]//div[text()="{sidebar_left_text.TREELIST_ITEM_PROCEDURE_CREATE}"]',
            name=sidebar_left_text.TREELIST_ITEM_PROCEDURE_CREATE,
        )
        self.drafts_treelistitem = TreeListItem(
            page=page,
            locator=f'//li[@id="ext-treelistitem-1"]//div[text()="{sidebar_left_text.TREELIST_ITEM_PROCEDURE_DRAFTS}"]',
            name=sidebar_left_text.TREELIST_ITEM_PROCEDURE_DRAFTS,
        )
        self.procedures_grid_treelistitem = TreeListItem(
            page=page,
            locator=f'//li[@id="ext-treelistitem-1"]//div[text()="{sidebar_left_text.TREELIST_ITEM_PROCEDURE_GRID}"]',
            name=sidebar_left_text.TREELIST_ITEM_PROCEDURE_GRID,
        )

    def _tree_procedures_open(self) -> None:
        self.procedures_treelistitem.click()

    def _is_tree_procedures_opened(self) -> None:
        self.procedures_treelist_box.wait_for()
        self.procedure_create_treelistitem.should_be_visible()
        self.drafts_treelistitem.should_be_visible()
        self.procedures_grid_treelistitem.should_be_visible()

    def _tree_procedures_select(self, item_type: str) -> None:
        match item_type:
            case sidebar_left_text.TREELIST_ITEM_PROCEDURE_CREATE:
                self.procedure_create_treelistitem.click()
            case sidebar_left_text.TREELIST_ITEM_PROCEDURE_DRAFTS:
                self.drafts_treelistitem.click()
            case sidebar_left_text.TREELIST_ITEM_PROCEDURE_GRID:
                self.procedures_grid_treelistitem.click()

    @with_logging
    def tree_procedures_choose_item(self, item_type: str) -> None:
        with allure.step(f'Выбор пункта "{item_type}" в выпадашке "Закупки" левого сайдбара'):
            self._tree_procedures_open()
            self._is_tree_procedures_opened()
            self._tree_procedures_select(item_type=item_type)
