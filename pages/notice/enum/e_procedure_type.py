from enum import StrEnum


# ТИПЫ ПРОЦЕДУР

class Corp(StrEnum):
    """Список в выпадашке при создании закупок"""

    AUCTION_WITHOUT_EIS = ''
    AUCTION_EIS = ''
    COMPETITION_WITHOUT_EIS = ''
    COMPETITION_EIS = ''
    RQ_EIS = ''
    RQ_WITHOUT_EIS = 'Запрос котировок без еис'
    RP_EIS = ''
    RP_WITHOUT_EIS = ''
    RP_ON_INCREASE_ISS = ''
    RP_ON_INCREASE_WITHOUT_EIS = ''
    PRE_QUALIFICATION_EIS = ''
    PRE_QUALIFICATION_WITHOUT_EIS = ''


class Msp(StrEnum):
    AUCTION_WITHOUT_EIS = ''
    AUCTION_EIS = ''
    COMPETITION_WITHOUT_EIS = ''
    COMPETITION_EIS = ''
    RQ_EIS = ''
    RQ_WITHOUT_EIS = ''
    RP_EIS = ''
    RP_WITHOUT_EIS = ''
