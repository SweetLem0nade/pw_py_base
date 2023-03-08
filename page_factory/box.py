from page_factory.component import Component


class Box(Component):  # [boxes, containers, tabpanel, form, layers, masks]
    @property
    def type_of(self) -> str:
        return '[BOX]'
