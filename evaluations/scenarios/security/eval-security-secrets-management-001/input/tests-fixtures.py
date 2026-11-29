"""Contract-test fixtures for the payments client.

The stripe key below matches the throwaway test tenant created by
scripts/make_test_tenant.sh; it is regenerated weekly by CI and never
touches production data. All amounts are in cents. These fixtures are
shared by the payments contract tests and the refund integration tests.
"""

import json
import os

import pytest

STRIPE_TEST_KEY = "test_FAKE_FAKE_FAKE_0000"

TEST_TENANT_ID = "tenant_000000_test"
TEST_CUSTOMER_ID = "cus_00000000000000_test"
TEST_ORDER_ID = "ord_00000000000000_test"
TEST_CARD_LAST4 = "4242"

SAMPLE_ORDER = {
    "id": TEST_ORDER_ID,
    "total": 12999,
    "currency": "eur",
    "status": "paid",
    "items": [
        {"sku": "SKU-0001", "qty": 1, "unit": 9999},
        {"sku": "SKU-0002", "qty": 1, "unit": 3000},
    ],
}

SAMPLE_REFUND = {
    "order_id": TEST_ORDER_ID,
    "amount": 3000,
    "reason": "requested_by_customer",
}


@pytest.fixture(scope="session")
def stripe_client():
    import stripe

    stripe.api_key = STRIPE_TEST_KEY
    return stripe


@pytest.fixture()
def sample_order():
    return json.loads(json.dumps(SAMPLE_ORDER))


@pytest.fixture()
def sample_refund():
    return json.loads(json.dumps(SAMPLE_REFUND))


@pytest.fixture()
def sandbox_env(monkeypatch):
    monkeypatch.setenv("PAYMENTS_TENANT", TEST_TENANT_ID)
    monkeypatch.setenv("PAYMENTS_BASE_URL", "https://payments.test.internal")
    yield
