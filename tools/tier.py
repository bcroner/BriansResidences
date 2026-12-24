#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check the room-for-rent tier: upfront budget, monthly costs, rents and room layout. Standard library only.

python3 tools/tier.py          print the report; exit code 1 if a check fails
python3 tools/tier.py --draw   also write docs/img/room.svg
"""
import json, os, statistics, sys
from collections import deque

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def load():
    with open(os.path.join(ROOT, "data", "tier-10k.json"), encoding="utf-8") as f:
        return json.load(f)

def taxed(d, i, price):
    return i[price] * (1 + (d["sales_tax"] if i["kind"] == "goods" else 0))

def upfront(d, price="now"):
    total = sum(taxed(d, i, price) for i in d["items"])
    return total, d["ceiling_usd"] - total

def reserve(d):
    """Straight-line replacement at list price, per month."""
    return sum(taxed(d, i, "list") / i["life_y"] for i in d["items"] if i["life_y"]) / 12

def monthly(d):
    ins = d["insurance"]
    return {**d["monthly_costs"], "Insurance increase": ins["homeowners_usd_year"] * ins["extra_fraction"] / 12,
            "Replacement reserve": reserve(d)}

def cost_rent(d):
    """Rent that covers monthly costs, empty months, and the upfront money over the payback period."""
    return (sum(monthly(d).values()) + upfront(d)[0] / d["payback_months"]) / (1 - d["vacancy_fraction"])

def result(d, rent):
    left = rent * (1 - d["vacancy_fraction"]) - sum(monthly(d).values())
    return left, (upfront(d)[0] / left if left > 0 else float("inf"))

def hits(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]

def path_ok(r, size):
    """Can a square of this size slide from the door to the window without touching furniture?"""
    f = [i[1:] for i in r["furniture"]]
    free = lambda x, y: 0 <= x <= r["w"] - size and 0 <= y <= r["d"] - size and not any(hits((x, y, x + size, y + size), b) for b in f)
    dx = (r["door"]["x0"] + r["door"]["x1"] - size) // 2
    start = min(max(dx, 0), r["w"] - size), 0
    seen, q = {start}, deque([start] if free(*start) else [])
    while q:
        x, y = q.popleft()
        if y == r["d"] - size and x >= r["window"]["x0"] and x + size <= r["window"]["x1"]:
            return True
        for n in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
            if n not in seen and free(*n):
                seen.add(n); q.append(n)
    return False

def room_checks(d):
    r, m, w, f = d["room"], d["limits"], d["room"]["window"], d["room"]["furniture"]
    area, esc = r["w"] * r["d"] / 144, w["clear_w"] * w["clear_h"] / 144
    boxes = [i[1:] for i in f]
    return [
        (f"floor area {area:.0f} sq ft, at least {m['floor_sqft']}", area >= m["floor_sqft"]),
        (f"shortest side {min(r['w'], r['d'])} in, at least {m['side_in']}", min(r["w"], r["d"]) >= m["side_in"]),
        (f"escape opening {esc:.2f} sq ft, at least {m['escape_sqft']}", esc >= m["escape_sqft"]),
        (f"escape opening {w['clear_w']} x {w['clear_h']} in, at least {m['escape_w_in']} x {m['escape_h_in']}", w["clear_w"] >= m["escape_w_in"] and w["clear_h"] >= m["escape_h_in"]),
        (f"window sill {w['sill']} in, at most {m['sill_max_in']}", w["sill"] <= m["sill_max_in"]),
        ("furniture inside the room", all(b[0] >= 0 and b[1] >= 0 and b[2] <= r["w"] and b[3] <= r["d"] for b in boxes)),
        ("furniture does not overlap", not any(hits(a, b) for n, a in enumerate(boxes) for b in boxes[n+1:])),
        ("door swing is clear", not any(hits(b, r["door"]["swing"]) for b in boxes)),
        ("window area is clear", not any(hits(b, w["keep_clear"]) for b in boxes)),
        (f"{m['path_in']} in path from door to window", path_ok(r, m["path_in"])),
    ]

def draw(d, path):
    r, s, m = d["room"], 4, 60
    W, H = r["w"] * s, r["d"] * s
    X, Y = lambda x: m + x * s, lambda y: m + H - y * s
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W+2*m} {H+2*m}" font-family="Helvetica,Arial,sans-serif" font-size="16" fill="#222" role="img" aria-label="Plan of the reference room">',
         f'<rect width="{W+2*m}" height="{H+2*m}" fill="#fff"/><rect x="{m}" y="{m}" width="{W}" height="{H}" fill="#fbfaf7" stroke="#222" stroke-width="8"/>']
    def box(b, fill, extra=""):
        o.append(f'<rect x="{X(b[0])}" y="{Y(b[3])}" width="{(b[2]-b[0])*s}" height="{(b[3]-b[1])*s}" fill="{fill}" {extra}/>')
    k = r["window"]["keep_clear"]
    box(k, "#e3f0e4", 'stroke="#4d8a55" stroke-dasharray="6 5"')
    o.append(f'<text x="{(X(k[0])+X(k[2]))/2}" y="{(Y(k[1])+Y(k[3]))/2}" text-anchor="middle" fill="#2d6035">Keep clear</text>')
    for n, *b in r["furniture"]:
        box(b, "#dfe5ee", 'stroke="#4a5a74" stroke-width="2"')
        cx, cy, narrow = (X(b[0])+X(b[2]))/2, (Y(b[1])+Y(b[3]))/2, b[2]-b[0] < 25 < b[3]-b[1]
        words = n.split("-") if "-" in n else [n]
        for j, t in enumerate(words):
            t += "-" if j < len(words) - 1 else ""
            turn = f' transform="rotate(-90 {cx} {cy})"' if narrow else ""
            o.append(f'<text x="{cx}" y="{cy + 5 + (j-(len(words)-1)/2)*18}" text-anchor="middle"{turn}>{t}</text>')
    w, a = r["window"], r["door"]
    o.append(f'<line x1="{X(w["x0"])}" x2="{X(w["x1"])}" y1="{Y(r["d"])}" y2="{Y(r["d"])}" stroke="#5aa0d6" stroke-width="10"/><text x="{(X(w["x0"])+X(w["x1"]))/2}" y="{m-16}" text-anchor="middle">Escape window</text>')
    R = (a["x1"] - a["x0"]) * s
    o.append(f'<line x1="{X(a["x0"])}" x2="{X(a["x1"])}" y1="{Y(0)}" y2="{Y(0)}" stroke="#fff" stroke-width="10"/><path d="M{X(a["x1"])} {Y(0)} V{Y(0)-R} A{R} {R} 0 0 0 {X(a["x0"])} {Y(0)}" fill="none" stroke="#a5562c" stroke-width="2"/><text x="{(X(a["x0"])+X(a["x1"]))/2}" y="{m+H+28}" text-anchor="middle">Door</text>')
    o.append(f'<text x="{m+W/3}" y="{m+H+28}" text-anchor="middle">{r["w"]//12} ft</text><text x="{m-22}" y="{m+H/2}" text-anchor="middle" transform="rotate(-90 {m-22} {m+H/2})">{r["d"]//12} ft</text></svg>')
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(o) + "\n")

def main():
    d = load(); fail = False
    print(f"{d['tier']} tier, revision {d['revision']}, priced {d['priced_on']}\n\nUPFRONT")
    for g in dict.fromkeys(i["group"] for i in d["items"]):
        print(f"  {g:22s}{sum(i['now'] for i in d['items'] if i['group'] == g):10,.2f}")
    for label, p in (("list prices", "list"), ("found prices", "now")):
        t, m = upfront(d, p); fail |= m < 0
        tax = t - sum(i[p] for i in d["items"])
        print(f"  {label}: tax {tax:,.2f}, total {t:,.2f}, left under the ceiling {m:,.2f}")
    quoted = sum(i["now"] for i in d["items"] if i["basis"] == "quoted"); allp = sum(i["now"] for i in d["items"])
    print(f"  {quoted/allp:.0%} of the pre-tax money has a price source; the rest is allowances")
    costs = monthly(d); total = sum(costs.values()); cap = d["ceiling_usd"] * d["monthly_fraction"]; fail |= total > cap
    print(f"\nMONTHLY (ceiling {cap:,.2f})")
    for k, v in costs.items(): print(f"  {k:52s}{v:9,.2f}")
    print(f"  {'Total':52s}{total:9,.2f}")
    cr = cost_rent(d)
    print(f"\nRENT\n  cost rent {cr:,.2f}; needs income {cr/d['income_share']*12:,.0f} a year")
    loc = d["local"]; ads = loc["ads"]
    rows = {"proposed": loc["proposed_rent"], "median ad": statistics.median(ads)}
    print(f"  {d['city']}: {len(ads)} ads, {min(ads):,} to {max(ads):,}; median studio apartment {loc['studio']:,}")
    fail |= loc["proposed_rent"] < cr
    for c, rent in {**{f"{d['city']}, {k}": v for k, v in rows.items()}, **d["rents_q3_2026"]}.items():
        if c[0] == "_": continue
        left, pay = result(d, rent)
        print(f"  {c:24s} rent {rent:7,.0f}  left {left:8,.2f}/month  payback {pay:5.1f} months  30% income {rent/d['income_share']*12:8,.0f}")
    print("\nROOM")
    for t, ok in room_checks(d):
        fail |= not ok; print(f"  {'OK  ' if ok else 'FAIL'} {t}")
    if "--draw" in sys.argv: draw(d, os.path.join(ROOT, "docs", "img", "room.svg"))
    return int(fail)

if __name__ == "__main__":
    sys.exit(main())
