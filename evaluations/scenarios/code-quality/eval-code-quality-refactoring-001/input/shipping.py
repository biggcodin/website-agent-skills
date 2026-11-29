"""Shipping cost and delivery-time estimates for the storefront checkout.

No unit tests cover this module yet (see OPS-1442). The numbers below
were tuned by ops over the years; treat them as behavior to preserve.
"""


def calc_shipping(weight_kg, length_cm, width_cm, height_cm, zone,
                  carrier, is_express):
    total = 0.0
    dims = length_cm * width_cm * height_cm
    dim_weight = dims / 5000
    billable = max(weight_kg, dim_weight)
    if carrier == "ground":
        total = 12.5 + billable * 0.45
        if zone in ("B", "C"):
            total = total + 2.0
    elif carrier == "air":
        total = 22.0 + billable * 0.75
        if zone == "C":
            total = total + 4.0
    elif carrier == "freight":
        if billable > 80:
            total = 95.0 + billable * 0.30
        else:
            total = 95.0
    else:
        raise ValueError("unknown carrier: " + carrier)
    if is_express:
        total = total * 1.5
    if total < 8.0:
        total = 8.0
    return round(total, 2)


def estimate_delivery_days(weight_kg, length_cm, width_cm, height_cm,
                           zone, carrier, is_express):
    if carrier == "ground":
        days = 5
        if zone == "C":
            days = 7
    elif carrier == "air":
        days = 2
    elif carrier == "freight":
        days = 9
    else:
        raise ValueError("unknown carrier: " + carrier)
    if is_express:
        days = max(1, days - 2)
    return days


ZONE_HANDLING_FEE = {"A": 0.0, "B": 2.0, "C": 2.0}
