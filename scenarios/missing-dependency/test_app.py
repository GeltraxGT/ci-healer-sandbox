from app import requests_major_version


def test_requests_available():
    assert requests_major_version() >= 2
