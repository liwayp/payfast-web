"""Unit tests: no database needed."""

import pytest

import app as payfast


def test_version_is_semver():
    parts = payfast.VERSION.split(".")
    assert len(parts) == 3
    assert all(part.isdigit() for part in parts)


def test_index_names_the_service(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.get_json() == {"service": "payfast-web", "version": payfast.VERSION}
