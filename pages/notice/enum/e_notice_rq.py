from enum import StrEnum


class Header(StrEnum):
    """Статичный хедер на открытой форме"""

    HEADER_MAIN = 'Редактировать проект закупки'


class Tab(StrEnum):
    """Вкладки"""

    COMMON_INFO = 'Общая информация'
    PUBLICTION_ORDER = 'Порядок размещения'
    LOT_LIST = 'Список лотов'
    DOCUMENTATION = 'Документация'
    INTEGRATION_EIS = 'Интеграция с ЕИС'
    DELAYED_PUBLICATION_ERRORS = 'Ошибки отложенной публикации'


class CommonInfo(StrEnum):
    """Вкладка: Общая информация """
    # Контейнер: Сведения о закупке
    HEADER_PURCHASE_INFO = 'Сведения о закупке'
    LABEL_CREATED = 'Создано:'
    # LABEL_CREATED_VALUE = ''  # contains dynamic value -> Helper.notice_create_time_current()
    LABEL_LAST_UPDATED = 'Последнее обновление:'
    # LABEL_LAST_UPDATED_VALUE = ''  # contains dynamic value -> Helper.notice_create_time_current()
    LABEL_PUBLISHED = 'Размещено:'
    LABEL_REGISTRY_NUMBER = 'Реестровый номер:'
    LABEL_SUIZ = 'СУИЗ:'
    # LABEL_SUIZ_VALUE = ''  # contains dynamic value -> Helper.get_suiz_value(page instance)
    LABEL_PURCHASE_METHOD = 'Способ закупки ЭТП:'
    LABEL_PURCHASE_METHOD_VALUE = 'Запрос котировок (цен)'
    LABEL_COMPARISON_BASIS = 'Базис сравнения:'
    LABEL_COMPARISON_BASIS_WITH_NDS = 'С НДС'
    LABEL_COMPARISON_BASIS_WITHOUT_NDS = 'Без НДС'
    LABEL_PROCEDURE_NAME = 'Наименование закупки:*'

    LABEL_NO_PUBLIC = 'Закупка не подлежит размещению в открытых частях ЕИС и АС Оператора',
    LABEL_JOINT_PURCHASE = 'Совместная закупка',
    LABEL_EMERGENCY = 'Закупка осуществляется вследствие аварии или иных чрезвычайных ситуаций',
    LABEL_RNP = 'Требование к отсутствию участников закупки в реестре недобросовестных поставщиков',
    LABEL_LIMITED = 'Процедура с ограниченным участием',
    LABEL_INCREASE_PRICE = 'Разрешается подавать заявки с ценой выше НМЦ лота'

    # Контейнер: Сведения о закупке
    HEADER_ORG_INFO = 'Сведения об организаторе'
    LABEL_ORG_NAME = 'Наименование организации:'
    LABEL_INN = 'ИНН:'
    LABEL_KPP = 'КПП:'
    LABEL_OGRN = 'ОГРН:'
    LABEL_PLACE = 'Место нахождения:'
    LABEL_POSTAL_ADDRESS = 'Почтовый адрес:'
    LABEL_LAST_NAME = 'Фамилия:*'
    LABEL_NAME = 'Имя:*'
    LABEL_PATRONYMIC = 'Отчество:*'
    LABEL_EMAIL = 'Email:*'
    LABEL_PHONE = 'Телефон:*'
    LABEL_FAX = 'Факс:'


class Footer(StrEnum):
    """Статичный хедер на открытой форме"""

    BUTTON_CLOSE = 'Закрыть'
    BUTTON_SAVE = 'Сохранить'
    BUTTON_PUBLISH = 'Опубликовать'
