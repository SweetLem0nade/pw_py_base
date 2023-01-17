from enum import StrEnum


# ТИПЫ ПРОЦЕДУР

class Corp(StrEnum):
    AUCTION_WITHOUT_EIS = ''
    AUCTION_EIS = ''
    COMPETITION_WITHOUT_EIS = ''
    COMPETITION_EIS = ''
    RQ_OOS = ''
    RQ_WITHOUT_EIS = 'Запрос котировок без кода'
    RP_OOS = ''
    RP_WITHOUT_EIS = ''
    RP_ON_INCREASE_OOS = ''
    RP_ON_INCREASE_WITHOUT_EIS = ''
    PRE_QUALIFICATION_OOS = ''
    PRE_QUALIFICATION_WITHOUT_EIS = ''


class Msp(StrEnum):
    AUCTION_WITHOUT_EIS = ''
    AUCTION_EIS = ''
    COMPETITION_WITHOUT_EIS = ''
    COMPETITION_EIS = ''
    RQ_OOS = ''
    RQ_WITHOUT_EIS = ''
    RP_OOS = ''
    RP_WITHOUT_EIS = ''
