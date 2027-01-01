"""Add today's numbers to dashboard/history.json.

Usage: python3 tools/update_dashboard.py '<json>'
<json> maps account keys (as in history.json, e.g. "tt-timchasestriver") to the fields read today:
  {"tt-timchasestriver": {"followers": 1101, "likes": 12650, "posts": 127, "views": 962000}, ...}
Accounts not given keep yesterday's numbers. A follower count below 70% of the last one, or any views total
lower than the last one, is treated as a bad read and ignored. A views total more than 1.5x the last one (and 5,000+ higher)
is kept but marked "views_since": today, so the dashboard does not count the jump as growth -- unless it looks like a
post going viral: no more than 10 new posts and followers up by at least 10% (and 10+) since the last snapshot. Then the jump
counts as growth. Prints a short summary for the morning message.
"""
import copy, datetime, json, sys

new = json.loads(sys.argv[1])
data = json.load(open("dashboard/history.json", encoding="utf-8"))
snaps = data["snapshots"]
today = datetime.date.today().isoformat()
last = snaps[-1]
snap = copy.deepcopy(last)
snap["date"] = today
skipped, rebased, viral = [], [], []
prev = {x["key"]: x for x in last["accounts"]}
for a in snap["accounts"]:
    got = new.get(a["key"])
    if not got: continue
    p = prev.get(a["key"], {})
    f_old, f_new = p.get("followers"), got.get("followers")
    p_old, p_new = p.get("posts"), got.get("posts")
    went_viral = (p_old is not None and p_new is not None and 0 <= p_new - p_old <= 10
                  and f_old and f_new and f_new >= 1.1 * f_old and f_new - f_old >= 10)
    for field, val in got.items():
        if val is None: continue
        old = a.get(field)
        floor = 1.0 if field == "views" else 0.7   # views totals only grow: any drop means the scroll missed posts
        if old and field in ("followers", "views") and val < floor * old:
            skipped.append(f'{a["key"]}.{field}: {val} vs {old}'); continue
        if field == "views" and old and val > 1.5 * old and val - old > 5000 and went_viral:
            viral.append(f'{a["key"]}: {old} -> {val} (followers {f_old} -> {f_new})')
        elif field == "views" and old and val > 1.5 * old and val - old > 5000:
            a["views_since"] = today   # jump too big to be one day's growth: the earlier read was incomplete
            rebased.append(f'{a["key"]}: {old} -> {val}')
        a[field] = val
        a["read"] = {**(a.get("read") or {}), field: today}   # the day this field was last really read (daily growth table)
if last["date"] == today: snaps[-1] = snap
else: snaps.append(snap)
json.dump(data, open("dashboard/history.json", "w", encoding="utf-8"), indent=1)
if viral: print("Big views jump counted as real growth (followers rose too):", "; ".join(viral))
if rebased: print("Views re-based (not counted as growth today):", "; ".join(rebased))
if skipped: print("Ignored (looked like bad reads):", "; ".join(skipped))
print("Saved snapshot for", today, "with", len(snap["accounts"]), "accounts")
