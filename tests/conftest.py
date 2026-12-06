import pytest

import app as payfast


@pytest.fixture
def client():
    payfast.app.config.update(TESTING=True)
    with payfast.app.test_client() as test_client:
        yield test_client
