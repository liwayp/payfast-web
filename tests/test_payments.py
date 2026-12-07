"""BUG-715: amounts are checked before the database."""

import pytest

import app as payfast


@pytest.mark.parametrize("value", [150000, "150000", 99.5])
def test_valid_amounts(value):
    assert payfast.parse_amount(value) > 0


@pytest.mark.parametrize("value", [-500, 0, "abc", None, True, 1.234])
def test_bad_amounts(value):
    with pytest.raises(ValueError):
        payfast.parse_amount(value)


def test_bad_payment_is_400(client):
    resp = client.post("/payments", json={"amount": -500})
    assert resp.status_code == 400
