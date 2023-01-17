# Playwright Python Test UI Project
> **Instructions:**

- **CMD:** 
0. `git clone https://github.com/SweetLem0nade/playwrightPy.git`
1. `pip install playwright pytestallure-pytest pytest-xdist requests StrEnum` to download packages or `pip install -r requirements.txt`
2. `pytest` to run all tests
    1. `pytest -m smoke` run tests with @mark.smoke
    2. `pytest -m 'not smoke'` run tests without @mark.smoke
    3. `pytest -lf` run last failed tests
    4. `pytest -n 2` run tests parallel in 2 threads or more
3. `git config --global user.name {"name"}` `git config --global user.email {"email"}` to set git credentials
4. `python -m playwright codegen {url}` to run recorder
- **Allure installation:** 
1. Documentation https://docs.qameta.io/allure/#_windows
2. Download .zip from https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/2.20.1/
3. Add to PATH from cmd `setx /M path "%PATH%;C:\test\allure-2.20.1\bin"` then `allure --version`
4. Generate HTML report `allure serve reports/allure-report/ --port 3060`

> **Useful links:**

- **Project based on:** https://github.com/Ypurek/playwright-automation
- **Project updated:** https://github.com/Ypurek/Playwright-Python-Cool-Features
- **PW device descriptors:** https://tinyurl.com/4pe9sp4w
- **PW hints:** https://qamania.org/hint/playwright/
- **Pytest hints:** https://qamania.org/hint/pytest/
