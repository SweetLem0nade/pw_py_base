import inspect
import json
import os
from _datetime import datetime, timedelta
from typing import List, Optional

import pytz as pytz


def current_datetime_custom() -> str:
    timezone = pytz.timezone(zone="Europe/Moscow")
    now = datetime.now(timezone)
    date_time_str = now.strftime("%Y%m%d%H%M%S%f")
    return date_time_str


def notice_create_date_current() -> str:
    timezone = pytz.timezone(zone="Europe/Moscow")
    now = datetime.now(timezone)
    date_time_str = now.strftime("%d.%m.%Y")
    return date_time_str


def get_datetime(
    delta_type: str,
    value: int,
    tz: str = None,
    include_date: bool = True,
    include_time: bool = True,
) -> str:  # [minutes, hours, days, weeks]

    try:
        if tz:
            timezone = pytz.timezone(tz)
        else:
            timezone = pytz.FixedOffset(180)  # GMT+03:00

        now = datetime.now(tz=timezone)
        edited = now + timedelta(**{delta_type: value})

        if include_date and include_time:
            date_time_str = edited.strftime("%d.%m.%Y %H:%M %Z")
        elif include_date:
            date_time_str = edited.strftime("%d.%m.%Y")
        elif include_time:
            date_time_str = edited.strftime("%H:%M")
        else:
            date_time_str = ""

        return date_time_str
    except (KeyError, pytz.exceptions.UnknownTimeZoneError):
        return "Invalid input"


def date_plus_days(value: int) -> str:
    return get_datetime(delta_type="days", value=value, include_date=True, include_time=False)


def time_plus_minutes(value: int) -> str:
    return get_datetime(delta_type="minutes", value=value, include_date=False, include_time=True)


def time_plus_hours(value: int) -> str:
    return get_datetime(delta_type="hours", value=value, include_date=False, include_time=True)


def load_config(project_path: str, file: str) -> dict:
    """request.session.fspath.strpath - path to project root"""
    config_file = os.path.join(project_path, file)
    with open(config_file) as cfg:
        return json.loads(cfg.read())


def get_user_from_env(user: str, key: str) -> str:
    """Get user data from environment variables.

    Args:
        user: The user identifier (e.g., 'CUSTOMER1_TESTOOS' or 'customer1_testoos')
        key: The data key to retrieve (e.g., 'login', 'password')

    Returns:
        The requested user data as a string

    Raises:
        KeyError: If the user or key is not found in environment variables
    """
    # Convert to uppercase once to handle both cases
    user_upper = user.upper()
    key_upper = key.upper()

    # Try to get the value from environment variables
    value = os.environ.get(f"{user_upper}_{key_upper}")

    if value is None:
        # Try alternative format (for backward compatibility)
        value = os.environ.get(f"{user_upper}_{key_upper}")

    if value is None:
        raise KeyError(
            f"User '{user_upper}' with key '{key_upper}' not found in environment variables. "
            f"Make sure you have a .env file with the required credentials."
        )
    return value


def get_module_strings(module, num_strings: Optional[int] = None, all_strings: bool = False) -> List[str]:
    strings = [(name, obj) for name, obj in inspect.getmembers(module) if isinstance(obj, str) and name.isupper()]
    source_lines = inspect.getsourcelines(module)[0]
    strings.sort(key=lambda x: next(i for i, line in enumerate(source_lines) if line.strip().startswith(x[0])))
    if all_strings:
        return [x[1] for x in strings]
    else:
        if num_strings is None:
            raise ValueError("num_strings must be specified if all_strings is False")
        return [x[1] for x in strings[:num_strings]]
