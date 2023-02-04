# Playwright Python Test  Project
![IMAGE_DESCRIPTION](https://upload.wikimedia.org/wikipedia/commons/thumb/f/f8/Python_logo_and_wordmark.svg/2560px-Python_logo_and_wordmark.svg.png)
![IMAGE_DESCRIPTION](https://ewig5qf9cgn.exactdn.com/wp-content/uploads/2022/08/Playwright_logo_long-1024x206.png?strip=all&lossy=1&ssl=1)
> **Instructions:**

- **CMD:** 
1. `pip install -r requirements.txt` to download packages
2. `pytest` to run all tests
    1. `pytest -m smoke` run tests with @mark.smoke
    2. `pytest -m 'not smoke'` run tests without @mark.smoke
    3. `pytest -lf` run last failed tests
    4. `pytest -n 2` run tests parallel in 2 threads or more
3. `git config --global user.name {"name"}` `git config --global user.email {"email"}` to set git credentials
4. `python -m playwright codegen {url}` to run recorder
5. `from_root(filename) from_here(filename)` to get file from root or from current folder 
6. `venv/Scripts/activate` to activate venv

- **Allure installation:** 
1. Documentation https://docs.qameta.io/allure/#_windows
2. Download .zip from https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/2.20.1/
3. Add to PATH from cmd `setx /M path "%PATH%;C:\test\allure-2.20.1\bin"` then `allure --version`
4. Generate HTML report `allure serve tests/.reports/allure-report/`
5. GitLab CI Allure page - https://sweetlem0nade.gitlab.io/pw_py_base

> **Useful links:**

- **Project based on:** https://github.com/Ypurek/playwright-automation
- **Project updated:** https://github.com/Ypurek/Playwright-Python-Cool-Features
- **PW device descriptors:** https://tinyurl.com/4pe9sp4w
- **PW hints:** https://qamania.org/hint/playwright/
- **Pytest hints:** https://qamania.org/hint/pytest/
