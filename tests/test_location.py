def test_location_ok(mobile_app_auth):
    location = mobile_app_auth.get_location()
    assert '55.7:37.6' == location
