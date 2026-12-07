"""Update stats.json with fresh view counts.
Usage: python3 tools/update_stats.py '{"@timchasestriver": [126, 961045], "@TCChase": [172, 76980]}'
Keys are account handles in stats.json; values are [videos, views].
Accounts not given keep their last numbers. A count lower than 80% of the last
one is ignored (that usually means the page did not load fully)."""
import json, sys, datetime
new = json.loads(sys.argv[1])
st = json.load(open("stats.json", encoding="utf-8"))
for a in st["accounts"]:
    if a["handle"] in new:
        vids, views = new[a["handle"]]
        if views >= 0.8 * a["views"]:
            a["videos"], a["views"] = max(vids, a["videos"]), views
        else:
            print("Skipped (looks incomplete):", a["handle"], views, "<", a["views"])
st["updated"] = datetime.date.today().isoformat()
json.dump(st, open("stats.json", "w", encoding="utf-8"), indent=2)
print("Total views:", sum(a["views"] for a in st["accounts"]))
