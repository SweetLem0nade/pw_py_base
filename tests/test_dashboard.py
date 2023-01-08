import json


def test_dashboard_data(desktop_app_auth):
    payload = json.dumps({"total": 0, "passed": 0, "failed": 0, "norun": 0})
    desktop_app_auth.intercept_request('**/getstat*', payload)
    desktop_app_auth.refresh_dashboard()
    desktop_app_auth.stop_intercept('**/getstat*')
    assert desktop_app_auth.get_total_tests_stats() == '0'


def test_multiple_roles(desktop_app_auth, desktop_app_bob, get_db):
    alice = desktop_app_auth
    bob = desktop_app_bob
    before = alice.get_total_tests_stats()
    bob.navigate_to('Create new test')
    bob.create_test('test by bob', 'bob')
    alice.refresh_dashboard()
    alice.page.wait_for_load_state('load')
    after = alice.get_total_tests_stats()
    get_db.delete_test_case('test by bob')
    print('\n' + f'{int(before)}' + '\n' + f'{int(after)}')
    assert int(before) + 1 == int(after)
