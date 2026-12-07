"""INC-718: a failing test on purpose. This PR must not be mergeable."""

import app as payfast


def test_version_is_three():
    assert payfast.VERSION == "3.0.0"
