# Playwright Python Test  Project
![IMAGE_DESCRIPTION](https://i.pinimg.com/originals/f7/a4/83/f7a483ddf1a71154bfc8eee6eb20ec02.png "python")
![IMAGE_DESCRIPTION](https://pbs.twimg.com/profile_images/1318604600677527552/stk8sqYZ_400x400.png "playwright")
> **Instructions:**

- **CMD:** 
1. Configure venv:
   - `pip install virtualenv`
   - `virtualenv venv` or `python3.11 -m venv venv`
   - `source venv/bin/activate` or `venv/Scripts/activate`
2. `pip install -r requirements.txt` to download all dependencies
3. `pytest` to run all tests
   - `pytest -m smoke` run tests with @mark.smoke
   - `pytest -m 'not smoke'` run tests without @mark.smoke
   - `pytest -lf` run last failed tests
   - `pytest -n 2` run tests parallel in 2 threads or more
4. `git config --global user.name {"name"}` `git config --global user.email {"email"}` to set git credentials
5. `python -m playwright codegen {url}` to run recorder
6. `from_root(filename) from_here(filename)` to get file from root or from current folder 

- **Allure installation:** 
1. Documentation https://docs.qameta.io/allure/#_windows
2. Download .zip from https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/2.20.1/
3. Add to PATH from cmd `setx /M path "%PATH%;C:\test\allure-2.20.1\bin"` then `allure --version`
4. Generate HTML report `allure serve tests/../.reports/allure-report/`
5. GitLab CI Allure page - https://sweetlem0nade.gitlab.io/pw_py_base

> **Useful links:**

- **Project based on:** https://github.com/Ypurek/playwright-automation
- **Project updated:** https://github.com/Ypurek/Playwright-Python-Cool-Features
- **PW device descriptors:** https://tinyurl.com/4pe9sp4w
- **PW hints:** https://qamania.org/hint/playwright/
- **Pytest hints:** https://qamania.org/hint/pytest/
