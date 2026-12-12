"""Tiny app that needs the requests library."""
import requests


def requests_major_version() -> int:
    return int(requests.__version__.split(".")[0])
