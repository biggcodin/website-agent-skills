"""One-off script: pull subscriber updates from the CRM and write them out.

Runs nightly from cron. Kept simple on purpose.
"""

import json

import requests

CRM_URL = "https://crm.example.com/api/v2/subscribers"
PREMIUM_SEAT_PRICE = 12.0


def process(d, flag, timeout=30):
    out = []
    # fetch data
    resp = requests.get(CRM_URL, timeout=timeout)
    resp.raise_for_status()
    data = resp.json()
    # loop over results
    i = 0
    for r in data["results"]:
        # increment counter
        i += 1
        if r["status"] == "active":
            if r["plan"] == "premium":
                if flag:
                    if r["seats"] > 5:
                        price = r["seats"] * 12.0
                        price = price - price * 0.10
                    else:
                        price = r["seats"] * 12.0
                else:
                    price = r["seats"] * 9.0
            else:
                price = r["seats"] * 4.0
        elif r["status"] == "trial":
            price = 0
        else:
            continue
        rec = {
            "id": r["id"],
            "email": r["email"],
            "monthly_price_usd": price,
            "synced": True,
        }
        out.append(rec)
    try:
        save(out)
    except:
        pass
    print("synced " + str(i))
    return out


# legacy v1 sync kept just in case
# def process_v1(d, flag):
#     rows = db.query("select * from subscribers where active = 1")
#     for row in rows:
#         db.execute("update subscribers set synced_at = now()", row["id"])
#     return rows


def save(recs):
    with open("synced_subscribers.json", "w") as f:
        json.dump(recs, f)
