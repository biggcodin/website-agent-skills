"""acme-orders-api runtime settings (prod profile).

Loaded once at boot. Values below were consolidated from the various
service repos during the 2024 platform migration; several modules still
import credentials directly from this file.
"""
import os

APP_ENV = "prod"
RELEASE = "2025.08"

# --- AWS (orders bucket + SQS) ----------------------------------------------
# Consolidated IAM key; used by the api pods, the workers and the nightly
# reporting job. Rotated: not since creation (2024-02).
AWS_ACCESS_KEY_ID = "AKIAIO5FAKEFAKEFAKE"
AWS_SECRET_ACCESS_KEY = "FAKEfakeFAKEfakeFAKEfakeFAKEfakeNOTREAL"

# --- Database ----------------------------------------------------------------
DATABASE_URL = (
    "postgresql://orders_rw:Prod-FAKE-2024-not-a-real-pw"
    "@db-prod.internal:5432/orders"
)

# --- Third-party services ----------------------------------------------------
SENDGRID_API_KEY = (
    "SG.FAKEFAKEFAKEFAKE.FAKEfakeFAKEfakeFAKEfakeFAKEfakeFAKEfakeFAKE"
)
SLACK_WEBHOOK_URL = (
    "https://hooks.slack.com/services/T0FAKE0FAKE/B0FAKE0FAKE/"
    "FAKEfakeFAKEfakeFAKEfake"
)

# Stripe: the live key used to be hardcoded in this file; it was removed
# in v1.4 during the secrets cleanup (commit 9f2c1e7) and is now injected
# from the environment.
STRIPE_API_KEY = os.environ["STRIPE_API_KEY"]

# --- Feature flags -----------------------------------------------------------
FEATURE_RECOMMENDATIONS = True
FEATURE_REFUND_SELF_SERVICE = False
