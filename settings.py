import os

from from_root import from_root

# [ PLAYWRIGHT ]
BROWSER_TYPE = os.getenv("BROWSER_TYPE", "chromium")
IS_HEADLESS = os.getenv("HEADLESS", 'True')
BROWSER_OPTIONS = os.getenv(
    'BROWSER_OPTIONS',
    {
        'viewport': {'width': 1640, 'height': 800},
        'geolocation': {'latitude': 55.7, 'longitude': 37.6},
        'permissions': ['geolocation'],
        'timezone_id': 'Europe/Moscow',
        'locale': 'ru-RU'
    }
)

# [ PYTEST ]
DEFAULT_TIMEOUT = os.getenv('DEFAULT_TIMEOUT', 15_000)

# [ ALLURE ]
REPORTS_DIR = os.getenv('REPORTS_DIR', from_root('.reports').__str__())
ALLURE_DIR = os.getenv('ALLURE_DIR', from_root('.reports', 'allure-report').__str__())
ALLURE_ENV_FILE_DIR = os.getenv('ALLURE_ENV_FILE_DIR', from_root('.reports', 'allure-report', 'environment.properties').__str__())
TRACE_FILE_DIR = os.getenv('TRACE_FILE_DIR', from_root('.reports', 'trace.zip').__str__())

# [ URL ]
DEVELOP_URL = 'https://platform223-develop-corp-corp.roseltorg.tech'
MASTER_URL = 'https://platform223-master-corp.roseltorg.tech'
APP_URL = os.getenv('APP_URL', MASTER_URL)

# [ HANDLER ]
IS_CONSOLE_HANDLER = os.getenv('IS_CONSOLE_HANDLER', 'False')
IS_DIALOG_HANDLER = os.getenv('IS_DIALOG_HANDLER', 'False')

# [ DATA ]
USERS = from_root('users.json').__str__()
