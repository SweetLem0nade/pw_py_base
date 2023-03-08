import glamor as allure
from page_factory.component import Component


class TreeListItem(Component):
    @property
    def type_of(self) -> str:
        return '[TREE LIST ITEM]'
