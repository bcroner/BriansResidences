#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Work out the full monthly cost of one rented room, and the rent that covers it. Standard library only.

python3 tools/host.py --home-cost 5000 --share 0.15
python3 tools/host.py --home-cost 5000 --home-sqft 1800 --shared-sqft 700 --people 3 --hours 4 --rate 25

--home-cost is one month of mortgage interest and principal (or rent), property tax, insurance and association dues.
Leave out utilities: data/tier-10k.json already counts the resident's part.
"""
import argparse, statistics, sys
from tier import cost_rent, load

def share_by_area(room, shared, home, people):
    """The room, plus an equal part of the shared rooms, over the whole home."""
    if not (home > 0 and people >= 1 and room > 0 and shared >= 0 and room + shared <= home):
        raise ValueError("need people >= 1 and room + shared no larger than the home")
    return (room + shared / people) / home

def full_cost_rent(d, home_cost, share, hours=0, rate=0):
    if not 0 <= share <= 1 or min(home_cost, hours, rate) < 0:
        raise ValueError("share must be 0 to 1, and costs cannot be negative")
    return cost_rent(d) + (home_cost * share + hours * rate) / (1 - d["vacancy_fraction"])

def main():
    d = load(); r = d["room"]
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--home-cost", type=float, required=True, help="dollars a month")
    p.add_argument("--share", type=float, help="room's part of the home, 0 to 1; or give the sizes below")
    p.add_argument("--room-sqft", type=float, default=r["w"] * r["d"] / 144)
    p.add_argument("--shared-sqft", type=float, help="kitchen, bathroom, living room, laundry")
    p.add_argument("--home-sqft", type=float)
    p.add_argument("--people", type=int, help="everyone living there, resident included")
    p.add_argument("--hours", type=float, default=0, help="host's hours a month")
    p.add_argument("--rate", type=float, default=0, help="dollars an hour for the host's time")
    a = p.parse_args()
    try:
        if a.share is None:
            if None in (a.shared_sqft, a.home_sqft, a.people):
                p.error("give --share, or all of --shared-sqft, --home-sqft and --people")
            a.share = share_by_area(a.room_sqft, a.shared_sqft, a.home_sqft, a.people)
        full = full_cost_rent(d, a.home_cost, a.share, a.hours, a.rate)
    except ValueError as e:
        p.error(str(e))
    ads, want = d["local"]["ads"], d["local"]["proposed_rent"]
    print(f"Room's part of the home   {a.share:8.1%}")
    print(f"Added costs only          {cost_rent(d):8,.0f} a month")
    print(f"FULL COST                 {full:8,.0f} a month")
    print(f"Proposed rent             {want:8,.0f}   {'covers full cost' if want >= full else f'below full cost by {full-want:,.0f}'}")
    print(f"{d['city']} room ads  {min(ads):,} to {max(ads):,}, middle {statistics.median(ads):,.0f}")
    if full > max(ads):
        print("Full cost is above every ad found: this room is unlikely to pay its whole way at market rent.")

if __name__ == "__main__":
    sys.exit(main())
