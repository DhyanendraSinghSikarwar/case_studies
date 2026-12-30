"""Makes the practice data for case studies 2, 3 and 4.

EVERYTHING HERE IS MADE UP FOR TEACHING. The apps do not exist and the numbers are not findings about any company.
The faults are planted on purpose, so that you can find them. Do not read this file before you try the cases.
"""
import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def write(name, header, rows):
    with open(HERE / name, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([header, *rows])


def case_2_orders(rng):
    """A food app, two weeks. Orders fall about 10%. One planted cause, one honest distraction."""
    rows = []
    start = date(2026, 11, 2)                                      # a Monday
    size = {"Hyderabad": 1.0, "Bengaluru": 1.3, "Pune": 0.6}
    weekend = [1, 0.98, 1, 1.02, 1.15, 1.35, 1.3]
    for d in range(14):
        day, second_week = start + timedelta(days=d), d >= 7
        for city, scale in size.items():
            for version, share in [("iOS", 0.25), ("Android 8.1", 0.75), ("Android 8.2", 0.0)]:
                if second_week and version.startswith("Android"):   # 8.2 reaches more people each day
                    moved = min(0.12 + 0.11 * (d - 7), 0.7)
                    share = 0.75 * (moved if version == "Android 8.2" else 1 - moved)
                if share == 0:
                    continue
                for people, part in [("New", 0.2), ("Returning", 0.8)]:
                    visits = 30000 * scale * weekend[d % 7] * share * part
                    if city == "Pune" and second_week:
                        visits *= 0.95                              # the distraction: rain in Pune
                    menu, cart = (0.52, 0.30) if people == "New" else (0.70, 0.46)
                    checkout, paid = 0.80, 0.93
                    if version == "Android 8.2":
                        paid = 0.66                                 # the planted fault
                    n0 = int(rng.poisson(visits))
                    n1 = int(rng.binomial(n0, menu))
                    n2 = int(rng.binomial(n1, cart))
                    n3 = int(rng.binomial(n2, checkout))
                    n4 = int(rng.binomial(n3, paid))
                    rows.append([day, city, version, people, n0, n1, n2, n3, n4])
    write("case_2_orders_fell.csv", ["date", "city", "app_version", "customer", "app_opens", "menu_viewed",
                                     "added_to_cart", "started_payment", "order_placed"], rows)


def case_3_signup_events(rng, pick):
    """Sign-up events of a wallet app, logged badly on purpose."""
    rows, number = [], 0
    t0 = datetime(2026, 11, 16, 6, 0)
    steps = [("App Opened", 1.0), ("Phone Entered", 0.82), ("Otp Verified", 0.88), ("Pan Submitted", 0.62),
             ("Account Created", 0.90)]
    for person in range(1, 3001):
        platform = pick.choices(["Android", "iOS"], [0.75, 0.25])[0]
        now = t0 + timedelta(minutes=float(rng.uniform(0, 7 * 24 * 60)))
        device, user, last = f"d{person:05d}", f"u{person:05d}", None
        for step, chance in steps:
            if rng.random() > chance:
                break
            now += timedelta(seconds=float(rng.exponential(45)) + 4)
            name, stamp = step, now
            if platform == "iOS" and step == "Otp Verified":
                name = "otp_verified"                               # fault 1: another spelling on iOS
            if platform == "iOS":
                stamp = now + timedelta(hours=5, minutes=30)        # fault 2: Indian time on iOS, UTC on Android
            known = step in ("Pan Submitted", "Account Created")    # fault 3: user id only exists after the code
            number += 1
            row = [f"e{number:06d}", name, stamp.strftime("%Y-%m-%d %H:%M:%S"), device, user if known else "", platform]
            rows.append(row)
            if step == "Account Created" and rng.random() < 0.18:   # fault 4: sent again when the page reloads
                number += 1
                rows.append([f"e{number:06d}", *row[1:]])
    for i in range(1, 41):                                          # fault 5: the team's own test phones
        when = t0 + timedelta(minutes=float(rng.uniform(0, 7 * 24 * 60)))
        for step, _ in steps:
            number += 1
            when += timedelta(seconds=5)
            rows.append([f"e{number:06d}", step, when.strftime("%Y-%m-%d %H:%M:%S"), "test-phone", f"test{i:03d}"
                         if step in ("Pan Submitted", "Account Created") else "", "Android"])
    rows.sort(key=lambda r: r[2])
    write("case_3_signup_events.csv", ["event_id", "event", "time", "device_id", "user_id", "platform"], rows)


def case_4_refund(rng):
    """Instant refunds start in one city. Weekly repeat orders for four cities, 16 weeks."""
    rows = []
    level = {"Hyderabad": 0.300, "Chennai": 0.285, "Pune": 0.310, "Kolkata": 0.262}
    people = {"Hyderabad": 42000, "Chennai": 39000, "Pune": 35000, "Kolkata": 31000}
    for w in range(1, 17):
        season = 0.0022 * w + (0.004 if w in (9, 10) else 0)        # grows everywhere, a festival in weeks 9 and 10
        for city in level:
            effect = 0.015 if city == "Hyderabad" and w >= 9 else 0 # the true effect: 1.5 points
            share = level[city] + season + effect + rng.normal(0, 0.0022)
            n = int(people[city] * (1 + 0.004 * w) * rng.normal(1, 0.01))
            rows.append([w, "before" if w <= 8 else "after", city, n, int(round(n * share))])
    write("case_4_instant_refund.csv", ["week", "period", "city", "customers", "ordered_again_in_30_days"], rows)


if __name__ == "__main__":
    case_2_orders(np.random.default_rng(2))
    case_3_signup_events(np.random.default_rng(3), random.Random(3))
    case_4_refund(np.random.default_rng(4))
