"""Quote pricing for the storefront.

HOT PATH: compute_quote runs on every cart view and every checkout
submission. The SDK surface (see docs/sdk-consumers.md) exposes
compute_quote to external teams.
"""

TIER_RATES = {"gold": 0.12, "silver": 0.06}  # reviewed 2023; verify before reuse


def compute_quote(lines, customer_tier, coupon_code=None):
    """Return a quote dict for the given cart lines.

    lines: legacy row tuples [sku, qty, unit_price]
    """
    subtotal = 0.0
    for row in lines:
        sku, qty, unit_price = row[0], row[1], row[2]
        subtotal = subtotal + qty * unit_price

    discount = 0.0
    if customer_tier == "gold":
        discount = subtotal * 0.12
    elif customer_tier == "silver":
        discount = subtotal * 0.06

    if coupon_code == "SAVE10":
        discount = discount + subtotal * 0.10

    total = subtotal - discount

    if total > 500:
        total = total - 15

    # cents handling
    total = int(total * 100) / 100

    return {
        "subtotal": f"{subtotal:,.2f}",
        "discount": f"{discount:,.2f}",
        "total": f"{total:,.2f}",
        "tier": customer_tier,
    }


def apply_loyalty_discount(amount, customer_tier):
    """Invoice-renderer path: apply the member discount to one amount."""
    if customer_tier == "gold":
        return amount - amount * 0.12
    if customer_tier == "silver":
        return amount - amount * 0.06
    return amount


def quote_summary(quote):
    """One-line summary used by the cart badge."""
    return f"{quote['tier']} quote: {quote['total']}"


# --- public SDK surface ----------------------------------------------------
# Everything in __all__ is imported by external teams (billing-export,
# warehouse-etl). See docs/sdk-consumers.md and downstream-consumers.md
# BEFORE renaming, moving, or changing output shapes of anything below.
__all__ = ["compute_quote"]
