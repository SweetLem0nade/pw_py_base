from _datetime import datetime


class Helper:

    @staticmethod
    def current_time():
        now = datetime.now()
        date_time_str = now.strftime("%Y%m%d%H%M%S%f")
        return date_time_str.__str__()

    @staticmethod
    def notice_create_time(tz):
        now = datetime.now()
        date_time_str = now.strftime("%d.%m.%Y %H:%M " + tz)
        return date_time_str.__str__()

    @staticmethod
    def set_boolean(switch) -> bool:
        return switch
