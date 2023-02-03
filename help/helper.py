from _datetime import datetime

import pytz as pytz


class Helper:

    @staticmethod
    def current_time() -> str:
        timezone = pytz.timezone("Europe/Moscow")
        now = datetime.now(timezone)
        date_time_str = now.strftime("%Y%m%d%H%M%S%f")
        return date_time_str.__str__()

    @staticmethod
    def notice_create_time(tz) -> str:
        timezone = pytz.timezone("Europe/Moscow")
        now = datetime.now(timezone)
        date_time_str = now.strftime("%d.%m.%Y %H:%M " + tz)
        return date_time_str.__str__()
