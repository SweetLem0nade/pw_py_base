import os

from from_root import from_root

# BROWSER
CRYPTOPRO_EXTENTION_PATH = os.getenv(
    'CRYPTOPRO_EXTENTION_PATH',
    from_root('data', 'files', 'extensions', '1.2.13_0').__str__())
IS_HEADLESS = os.getenv(
    'HEADLESS', 'False'
)
BROWSER_TYPE = os.getenv(
    'BROWSER_TYPE', [
        'chromium'
    ])
BROWSER_ARGS = os.getenv(
    'BROWSER_ARGS', [
        '--disable-popup-blocking',
        '--ignore-certificate-errors',
        '--disable-translate',
        '--disable-automation',
        '--disable-notifications',
        '--disable-blink-features=AutomationControlled',
        f'--disable-extensions-except={CRYPTOPRO_EXTENTION_PATH}',
        f'--load-extension={CRYPTOPRO_EXTENTION_PATH}',
        '--enable-extensions',
        '--disable-background-networking',
        '--disable-component-extensions-with-background-pages'
        '--extensions-on-chrome-urls',
        '--show-component-extension-options',
        '--enable-extension-activity-logging',
        '--silent-debugger-extension-api',
    ])
BROWSER_OPTIONS = os.getenv(
    'BROWSER_OPTIONS', {
        'viewport': {'width': 1900, 'height': 1000},
        'geolocation': {'latitude': 55.7, 'longitude': 37.6},
        'permissions': ['geolocation'],
        'timezone_id': 'Europe/Moscow',
        'locale': 'ru-RU'
    }
)

# PYTEST
TIMEOUT = os.getenv('TIMEOUT', 15_000)

# ALLURE
REPORTS_DIR = os.getenv(
    'REPORTS_DIR',
    from_root('.reports').__str__())
ALLURE_DIR = os.getenv(
    'ALLURE_DIR',
    from_root('.reports', 'allure-report').__str__())
ALLURE_ENV_FILE_DIR = os.getenv(
    'ALLURE_ENV_FILE_DIR',
    from_root('.reports', 'allure-report', 'environment.properties').__str__())
TRACE_FILE_DIR = os.getenv(
    'TRACE_FILE_DIR',
    from_root('.reports', 'trace.zip').__str__())

# URL
DEVELOP_CORP_URL = 'https://platform223-develop-corp-corp.roseltorg.tech/#procedures/all'
MASTER_CORP_URL = 'https://platform223-master-corp.roseltorg.tech/#procedures/all'
DEVELOP_AUTH_BY_BO_TO_CORP_URL = 'https://platform223-develop-corp-corp.roseltorg.tech/#auth/bo'
MASTER_AUTH_BY_BO_TO_CORP_URL = 'https://platform223-master-corp.roseltorg.tech/#auth/bo'
DEVELOP_AUTH_BY_ELK_TO_CORP_URL = 'https://client-cabinet-elk-dev.roseltorg.tech/oauth?response_type=redirect&redirect_uri=https%3A%2F%2Fplatform223-develop-corp-corp.roseltorg.tech%2F%23procedures%2Fall&login_types=esia,password,signature'
MASTER_AUTH_BY_ELK_TO_CORP_URL = 'https://client-cabinet-elk-master.roseltorg.tech/oauth?response_type=redirect&redirect_uri=https%3A%2F%2Fplatform223-master-corp.roseltorg.tech%2F%23procedures%2Fall&login_types=esia,password,signature'

BASE_CORP_URL = os.getenv('BASE_CORP_URL', MASTER_CORP_URL)
BASE_AUTH_ELK_CORP_URL = os.getenv('BASE_AUTH_ELK_CORP_URL', MASTER_AUTH_BY_ELK_TO_CORP_URL)
BASE_AUTH_BO_CORP_URL = os.getenv('BASE_CORP_BO_URL', MASTER_AUTH_BY_BO_TO_CORP_URL)
BASE_AUTH_ERUZ_CORP_URL = os.getenv('BASE_AUTH_ERUZ_CORP_URL', 'https://esia-portal1.test.gosuslugi.ru/login/')

# STAND DATA
CORP_PAGE_TITLE = 'Корпоративные закупки и закупки субъектов 223-ФЗ (включая МСП) от ЭТП «Росэлторг»'
IRAO_PAGE_TITLE = 'Закупки Интер РАО'
BASE_STAND_PAGE_TITLE = os.getenv('BASE_STAND_PAGE_TITLE', CORP_PAGE_TITLE)

# TEST DATA
USERS = from_root('data', 'json', 'users.json').__str__()
NOTICE_FILE = from_root('data', 'files', 'attachments', 'документация закупки.docx').__str__()
