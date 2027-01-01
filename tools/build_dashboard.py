"""Build the private socials dashboard (dashboard/index.html) from dashboard/history.json.

history.json: {"snapshots": [{"date": "YYYY-MM-DD", "accounts": [{key, group, platform, handle, url,
followers?, views?, likes?, posts?, downloads?}, ...]}, ...]}

Add today's numbers with tools/update_dashboard.py, then run this (build_site.py runs it too).
The page is unlisted (noindex, not in the sitemap, disallowed in robots.txt).
"""
import datetime, html, json, os

GROUPS = ["Striver", "Tim", "Eleanor", "Just Start"]
GROUP_LABEL = {"Striver": "Striver", "Tim": "Tim Chase", "Eleanor": "Eleanor Hall", "Just Start": "Just Start Podcast"}
COLORS = {"Striver": "#2f9e6e", "Tim": "#1b2a47", "Eleanor": "#e8345e", "Just Start": "#f29f1d"}

def esc(s): return html.escape(str(s), quote=True)

def fmt(n):
    if n is None: return "–"
    if abs(n) >= 1_000_000: return f"{n/1_000_000:.2f}M"
    if abs(n) >= 10_000: return f"{n/1000:.1f}K"
    return f"{n:,}"

def gdelta(cur, gain):
    if cur is None or gain is None: return '<span class="d na">–</span>'
    return delta(cur, cur - gain)

def delta(cur, old):
    if cur is None or old is None: return '<span class="d na">–</span>'
    d = cur - old
    cls = "up" if d > 0 else ("down" if d < 0 else "flat")
    sign = "+" if d > 0 else ""
    pct = f" ({sign}{d/old*100:.1f}%)" if old else ""
    return f'<span class="d {cls}">{sign}{fmt(d)}{pct}</span>'

def snapshot_before(snaps, date, days):
    """Latest snapshot at least `days` days before `date` (None if there isn't one)."""
    target = date - datetime.timedelta(days=days)
    best = None
    for s in snaps:
        d = datetime.date.fromisoformat(s["date"])
        if d <= target: best = s
    return best

def get(s, key, field):
    if not s: return None
    for a in s["accounts"]:
        if a["key"] == key: return a.get(field)
    return None

def group_total(s, group, field="followers"):
    if not s: return None
    vals = [a.get(field) for a in s["accounts"] if a["group"] == group and a.get(field) is not None]
    return sum(vals) if vals else None

def _acc(s, key):
    for a in s["accounts"]:
        if a["key"] == key: return a
    return None

def step_gain(prev_s, cur_s, group=None, key=None):
    """Views gained between two consecutive snapshots, counting only like-for-like reads.
    An account whose views were re-based that day (views_since == the snapshot date: the earlier
    read was incomplete or the counting method changed) adds nothing for that step."""
    tot, any_ = 0, False
    for a in cur_s["accounts"]:
        if (key and a["key"] != key) or (group and a["group"] != group): continue
        b = _acc(prev_s, a["key"])
        if not b or a.get("views") is None or b.get("views") is None: continue
        any_ = True
        if a.get("views_since") == cur_s["date"]:
            if key: return None          # a single account: no like-for-like figure for this step
            continue
        tot += a["views"] - b["views"]
    return tot if any_ else None

def views_gain(snaps, old_s, group=None, key=None):
    if old_s is None: return None
    i = next(i for i, s in enumerate(snaps) if s["date"] == old_s["date"])
    steps = [step_gain(snaps[j - 1], snaps[j], group, key) for j in range(i + 1, len(snaps))]
    steps = [x for x in steps if x is not None]
    return sum(steps) if steps else None

def chart(snaps, field="views"):
    """Total views (or another field) per group over time, as an inline SVG line chart."""
    if field == "views":   # cumulative like-for-like views gained since the first day, so growth is visible at any size
        pts = {}
        for g in GROUPS:
            run, p = 0, []
            for i, s in enumerate(snaps):
                if i: run += step_gain(snaps[i - 1], s, group=g) or 0
                p.append((datetime.date.fromisoformat(s["date"]), run))
            pts[g] = p
    else:
        pts = {g: [(datetime.date.fromisoformat(s["date"]), group_total(s, g, field)) for s in snaps] for g in GROUPS}
    pts = {g: [(d, v) for d, v in p if v is not None] for g, p in pts.items()}
    dates = sorted({d for p in pts.values() for d, _ in p})
    if len(dates) < 2:
        return '<p class="muted">The trend chart appears once there are two days of data.</p>'
    W, H, L, R, T, B = 760, 260, 56, 190, 16, 28
    d0, d1 = dates[0], dates[-1]
    span = max((d1 - d0).days, 1)
    vmax = max(max(v for p in pts.values() for _, v in p) * 1.08, 1)
    x = lambda d: L + (W - L - R) * (d - d0).days / span
    y = lambda v: T + (H - T - B) * (1 - v / vmax)
    out = [f'<svg viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="Total {field} by group over time">']
    for i in range(5):
        v = vmax * i / 4
        out.append(f'<line x1="{L}" x2="{W-R}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="grid"/><text x="{L-8}" y="{y(v)+4:.1f}" class="ax" text-anchor="end">{fmt(int(v))}</text>')
    out.append(f'<text x="{L}" y="{H-6}" class="ax">{d0:%-d %b}</text><text x="{W-R}" y="{H-6}" class="ax" text-anchor="end">{d1:%-d %b}</text>')
    ends, last_y = sorted(((y(p[-1][1]), g) for g, p in pts.items() if p), reverse=True), None
    lab = {}
    for yy, g in ends:   # keep end labels at least 15px apart
        if last_y is not None and yy > last_y - 15: yy = last_y - 15
        lab[g] = last_y = yy
    for g, p in pts.items():
        if not p: continue
        path = " ".join(f"{'M' if i == 0 else 'L'}{x(d):.1f},{y(v):.1f}" for i, (d, v) in enumerate(p))
        out.append(f'<path d="{path}" fill="none" stroke="{COLORS[g]}" stroke-width="2.5"/>')
        d, v = p[-1]
        out.append(f'<circle cx="{x(d):.1f}" cy="{y(v):.1f}" r="3.5" fill="{COLORS[g]}"><title>{esc(GROUP_LABEL[g])}: {v:,}</title></circle>')
        out.append(f'<text x="{x(d)+8:.1f}" y="{lab[g]+4:.1f}" class="lbl" fill="{COLORS[g]}">{esc(GROUP_LABEL[g])} +{fmt(v)}</text>')
    out.append("</svg>")
    return "".join(out)

def was_read(snaps, i, key, field):
    """Was this field really read on day i? update_dashboard.py records it in "read"; older days are judged by whether the numbers moved."""
    a = _acc(snaps[i], key)
    if not a or a.get(field) is None: return False
    if field in (a.get("read") or {}): return a["read"][field] == snaps[i]["date"]
    b = _acc(snaps[i - 1], key) if i else None
    if not b or b.get(field) is None: return True
    if field == "views": return a["views"] != b["views"]
    return any(a.get(k) != b.get(k) for k in ("followers", "posts", "likes", "views"))

def day_gain(snaps, i, key, field):
    """(gain, days covered) for one channel on day i, or (None, reason) when there is no like-for-like figure."""
    if not was_read(snaps, i, key, field): return None, "not read"
    a = _acc(snaps[i], key)
    if field == "views" and a.get("views_since") == snaps[i]["date"]: return None, "recounted"
    j = next((j for j in range(i - 1, -1, -1) if was_read(snaps, j, key, field)), None)
    if j is None: return None, "first reading"
    days = (datetime.date.fromisoformat(snaps[i]["date"]) - datetime.date.fromisoformat(snaps[j]["date"])).days
    return a[field] - _acc(snaps[j], key)[field], days

def daily_table(snaps, field, n=7):
    """Every channel's gain on each of the last n reading days, newest first."""
    idx = list(range(max(1, len(snaps) - n), len(snaps)))[::-1]
    def td(g, note):
        if g is None: return f'<td class="n na" title="{esc(note)}">–</td>'
        cls = "up" if g > 0 else ("down" if g < 0 else "flat")
        sm = f'<span class="span">over {note} days</span>' if note > 1 else ""
        return f'<td class="n"><span class="d {cls}">{"+" if g > 0 else ""}{fmt(g)}</span>{sm}</td>'
    head = "".join(f'<th class="n">{datetime.date.fromisoformat(snaps[i]["date"]):%a %-d %b}</th>' for i in idx)
    rows, grand = [], {i: [] for i in idx}
    for g in GROUPS:
        body, tot = [], {i: [] for i in idx}
        for a in snaps[-1]["accounts"]:
            if a["group"] != g or a["platform"] == "Spotify" or a.get(field) is None: continue
            cells = ""
            for i in idx:
                v, note = day_gain(snaps, i, a["key"], field)
                if v is not None: tot[i].append(v); grand[i].append(v)
                cells += td(v, note)
            body.append(f'<tr><td><span class="pf">{esc(a["platform"])}</span> <a href="{esc(a["url"])}" rel="noopener">{esc(a["handle"])}</a></td>{cells}</tr>')
        if not body: continue
        rows.append(f'<tr class="tot"><td style="color:{COLORS[g]}">{esc(GROUP_LABEL[g])}</td>' + "".join(td(sum(tot[i]) if tot[i] else None, 1 if tot[i] else "not read") for i in idx) + "</tr>" + "".join(body))
    rows.append('<tr class="tot"><td>All channels</td>' + "".join(td(sum(grand[i]) if grand[i] else None, 1 if grand[i] else "not read") for i in idx) + "</tr>")
    return f'<div class="tw daily"><table><thead><tr><th>Channel</th>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'

def latest_day(snaps):
    """Latest day on which at least half the channels have a daily views figure, so a failed morning never shows as 0."""
    for i in range(len(snaps) - 1, 0, -1):
        keys = [a["key"] for a in snaps[i]["accounts"] if a.get("views") is not None]
        if sum(day_gain(snaps, i, k, "views")[0] is not None for k in keys) * 2 >= len(keys) > 0: return i
    return None

def group_day(snaps, i, group=None):
    vals = [day_gain(snaps, i, a["key"], "views")[0] for a in snaps[i]["accounts"] if group is None or a["group"] == group]
    vals = [v for v in vals if v is not None]
    return sum(vals) if vals else None

def last_day_cell(snaps, key):
    """Day column: the channel's latest real daily gain, dated when it isn't from the newest snapshot."""
    for i in range(len(snaps) - 1, 0, -1):
        g, note = day_gain(snaps, i, key, "views")
        if g is None: continue
        cls = "up" if g > 0 else ("down" if g < 0 else "flat")
        sub = [f'{datetime.date.fromisoformat(snaps[i]["date"]):%-d %b}'] if i < len(snaps) - 1 else []
        if note > 1: sub.append(f"over {note} days")
        return f'<td class="n"><span class="d {cls}">{"+" if g > 0 else ""}{fmt(g)}</span>' + (f'<span class="span">{", ".join(sub)}</span>' if sub else "") + "</td>"
    return '<td class="n na">–</td>'

def daily_section(snaps, field):
    if len(snaps) < 2: return ""
    if field == "followers": return '<h2 class="sec">Daily followers</h2>' + daily_table(snaps, "followers")
    return ('<h2 class="sec">Daily views</h2><p class="muted">Views gained by every channel each day, newest first.</p>' + daily_table(snaps, "views")
            + '<p class="foot" style="margin-top:10px">A dash means the channel was not read that day, was recounted, or had no earlier reading to compare with. '
              '"Over 3 days" means the gain built up since the last reading, 3 days before; brand totals include those longer gains. LinkedIn does not show view totals.</p>')

def build():
    data = json.load(open("dashboard/history.json", encoding="utf-8"))
    snaps = sorted(data["snapshots"], key=lambda s: s["date"])
    cur = snaps[-1]
    today = datetime.date.fromisoformat(cur["date"])
    prev = {n: snapshot_before(snaps, today, n) for n in (1, 7, 30)}

    PERIODS = [("Week", 7), ("Month", 30), ("Year", 365)]
    prevp = {n: snapshot_before(snaps, today, n) for _, n in PERIODS}
    avail = [(nm, n) for nm, n in PERIODS if prevp[n] is not None]          # periods with history
    has7 = prev[7] is not None
    prevp[1] = prev[1]
    tavail = ([("Day", 1)] if prev[1] else []) + avail                  # table columns: views gained per period

    def gained(cur_v, old_v):
        return None if cur_v is None or old_v is None else cur_v - old_v

    def gtot(s, g, field):
        if not s: return None
        vals = [a.get(field) for a in s["accounts"] if (g is None or a["group"] == g) and a.get(field) is not None]
        return sum(vals) if vals else None

    def cell(v, signed=False):
        if v is None: return '<td class="n na">–</td>'
        if signed:
            cls = "up" if v > 0 else ("down" if v < 0 else "flat")
            return f'<td class="n"><span class="d {cls}">{"+" if v > 0 else ""}{fmt(v)}</span></td>'
        return f'<td class="n">{fmt(v)}</td>'

    def vg(old, key):
        if key is None or key.startswith("group:"): return views_gain(snaps, old, group=(key or "")[6:] or None)
        return views_gain(snaps, old, key=key)

    def row_cells(getter, key):
        f = getter(cur, key, "followers"); v = getter(cur, key, "views"); l = getter(cur, key, "likes"); po = getter(cur, key, "posts")
        def day():
            if key is None or key.startswith("group:"):
                c = cell(group_day(snaps, di, (key or "")[6:] or None) if di else None, True)
                return c.replace("</td>", f'<span class="span">{dlabel[4:]}</span></td>') if di and di < len(snaps) - 1 else c
            return last_day_cell(snaps, key)
        out = cell(v) + "".join(day() if n == 1 else cell(vg(prevp[n], key), True) for _, n in tavail)
        out += cell(f) + (cell(gained(f, getter(prev[7], key, "followers")), True) if has7 else "")
        out += cell(po) + cell(l) + (cell(gained(l, getter(prev[7], key, "likes")), True) if has7 else "")
        return out

    di = latest_day(snaps)                                               # the day shown in the top figures and brand cards
    dlabel = "" if di is None else f'{datetime.date.fromisoformat(snaps[di]["date"]):%a %-d %b}'

    simple = not tavail and not has7
    vcols = 1 + len(tavail); fcols = 2 if has7 else 1; lcols = 2 if has7 else 1
    head = ('<thead><tr><th>Account</th><th class="n">Views</th><th class="n">Followers</th><th class="n">Posts</th><th class="n">Likes</th></tr></thead>') if simple else ('<thead><tr><th rowspan="2">Account</th>'
            f'<th class="n grp" colspan="{vcols}">Views</th><th class="n grp" colspan="{fcols}">Followers</th><th class="n grp" rowspan="2">Posts</th><th class="n grp" colspan="{lcols}">Likes</th></tr><tr>'
            + '<th class="n">Total</th>' + "".join(f'<th class="n">{nm}</th>' for nm, _ in tavail)
            + '<th class="n">Now</th>' + ('<th class="n">Week</th>' if has7 else '')
            + '<th class="n">Total</th>' + ('<th class="n">Week</th>' if has7 else '') + '</tr></thead>')

    allv = gtot(cur, None, "views")
    # Views lead: total views, then views gained (since yesterday, week, month, year); followers, posts and likes sit underneath, smaller
    vgains = ([(dlabel, group_day(snaps, di))] if di else []) + [(f"Last {nm.lower()}", views_gain(snaps, prevp[n])) for nm, n in avail]
    vgains = [(k, v) for k, v in vgains if v and v > 0]
    hero = ('<div class="hero viewhero"><div class="main"><span>Total views</span><b>' + fmt(allv) + '</b></div>'
            + "".join(f'<div><span>Views gained · {esc(k)}</span><b class="up2">+{fmt(v)}</b></div>' for k, v in vgains) + '</div>')
    small = [("Followers", gtot(cur, None, "followers")), ("Posts", gtot(cur, None, "posts")), ("Likes", gtot(cur, None, "likes"))]
    hero += '<div class="minor">' + "".join(f'<div><span>{k}</span><b>{fmt(v)}</b></div>' for k, v in small if v) + '</div>'
    cards, sections = [], []
    for g in GROUPS:
        accts = cur["accounts"] if g is None else [a for a in cur["accounts"] if a["group"] == g]
        if not accts: continue
        label = "All accounts" if g is None else GROUP_LABEL[g]
        color = "#5a6478" if g is None else COLORS[g]
        fol, vw = gtot(cur, g, "followers"), gtot(cur, g, "views")
        per = (f'<span>{dlabel} {gdelta(vw, group_day(snaps, di, g))}</span>' if di else "") + "".join(f'<span>{nm} {gdelta(vw, views_gain(snaps, o, group=g))}</span>' for nm, o in [(nm, prevp[n]) for nm, n in avail])
        per = f'<div class="chg"><span class="muted">Views gained</span>{per}</div>' if per else ""
        posts = gtot(cur, g, "posts")
        cards.append(f'''<div class="card" style="border-top-color:{color}"><span class="k">{esc(label)}</span>
<b>{fmt(vw)}</b><span class="sub">views</span><span class="sub small">{fmt(fol)} followers · {fmt(posts)} posts</span>
{per}</div>''')
    for g in GROUPS:
        accts = [a for a in cur["accounts"] if a["group"] == g]
        if not accts: continue
        rows = []
        for a in sorted(accts, key=lambda a: (-(a.get("views") or 0), -(a.get("followers") or 0))):
            if a["platform"] == "Spotify": continue   # podcast downloads are not shown on the dashboard (Tim's request)
            if not any(a.get(k) is not None for k in ("followers", "views", "likes", "posts")): continue
            rows.append(f'<tr><td><span class="pf">{esc(a["platform"])}</span> <a href="{esc(a["url"])}" rel="noopener">{esc(a["handle"])}</a></td>{row_cells(get, a["key"])}</tr>')
        tot_get = lambda s, key, field: gtot(s, g, field)
        rows.append(f'<tr class="tot"><td>Total</td>{row_cells(tot_get, "group:" + g)}</tr>')
        sections.append(f'''<section><h2 style="color:{COLORS[g]}">{esc(GROUP_LABEL[g])}</h2>
<div class="tw"><table>{head}<tbody>{"".join(rows)}</tbody></table></div></section>''')
    all_get = lambda s, key, field: gtot(s, None, field)
    sections.append(f'''<section><h2>All accounts</h2><div class="tw"><table>{head}<tbody><tr class="tot"><td>Grand total</td>{row_cells(all_get, None)}</tr></tbody></table></div></section>''')

    page = f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Just Start and Striver audience reach · {today:%-d %b %Y}</title>
<link rel="icon" href="../favicon.png" type="image/png">
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,600&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{--navy:#1b2a47;--paper:#f5f2e9;--muted:#5a6478;--up:#1f8a4c;--down:#c8323c}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--paper);color:var(--navy);font:16px/1.5 Barlow,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding:28px 18px 60px}}
h1{{font-family:Newsreader,Georgia,serif;font-size:34px;margin:0}} h2{{font-family:Newsreader,Georgia,serif;font-size:24px;margin:34px 0 10px}}
.lead{{color:var(--muted);margin:6px 0 22px;max-width:70ch}} .eyebrow{{margin:0 0 6px;font-weight:600;text-transform:uppercase;letter-spacing:.1em;font-size:13px;color:#e8345e}} h2.sec{{font-size:28px;margin:40px 0 12px;color:var(--navy)}} .hero2{{margin-top:12px}} .cards{{margin-top:0}} .hero2 div{{background:#24365a}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px}}
.card{{background:#fff;border-radius:10px;border-top:5px solid;padding:16px 18px;display:grid;gap:4px}}
.card .k{{font-weight:600;text-transform:uppercase;letter-spacing:.08em;font-size:13px;color:var(--muted)}} .card b{{font-size:34px;line-height:1.1}}
.sub{{color:var(--muted);font-size:14px}} .chg{{display:grid;gap:2px;font-size:14px;margin-top:6px}}
.d{{font-weight:600}} .up{{color:var(--up)}} .down{{color:var(--down)}} .flat,.na{{color:var(--muted)}}
.panel{{background:#fff;border-radius:10px;padding:16px;margin-top:18px}}
.chart{{width:100%;height:auto}} .grid{{stroke:#e6e0cf}} .ax{{font-size:11px;fill:var(--muted)}} .lbl{{font-size:12px;font-weight:600}}
.tw{{overflow-x:auto;background:#fff;border-radius:10px}} table{{width:100%;border-collapse:collapse;font-size:15px}}
th,td{{padding:10px 12px;border-bottom:1px solid #eee8d8;text-align:left;vertical-align:top}} th{{font-size:13px;color:var(--muted);font-weight:600}}
td.n,th.n{{text-align:right;white-space:nowrap}} td.x{{color:var(--muted);font-size:14px}} a{{color:var(--navy)}}
.pf{{display:inline-block;font-size:12px;font-weight:600;background:var(--paper);border-radius:999px;padding:1px 8px;margin-right:4px}}
.hero{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:1px;background:#e6e0cf;border-radius:10px;overflow:hidden}} .hero div{{background:var(--navy);color:#f5f2e9;padding:16px 18px;display:grid;gap:2px}} .hero span{{font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:#f7b24b;font-weight:600}} .hero b{{font-size:clamp(30px,5.4vw,44px);line-height:1.05}} .hero div{{padding:22px 22px}} .muted{{color:var(--muted)}} .viewhero{{grid-template-columns:2fr repeat(auto-fit,minmax(170px,1fr))}} .viewhero .main b{{font-size:clamp(40px,7vw,64px)}} .viewhero .main{{background:#e8345e}} .viewhero .main span{{color:#fff}} .up2{{color:#9be3b5}}
h3{{font-size:17px;margin:18px 0 8px}} .span{{display:block;font-size:11px;color:var(--muted)}} .daily td:first-child,.daily th:first-child{{position:sticky;left:0;background:#fff}} .daily tr.tot td:first-child{{background:#faf8f2}}
.minor{{display:flex;flex-wrap:wrap;gap:22px;margin:12px 2px 0;color:var(--muted);font-size:14px}} .minor div{{display:flex;gap:6px;align-items:baseline}} .minor b{{color:var(--navy);font-size:18px}} .sub.small{{font-size:13px}} tr.tot td{{font-weight:600;background:#faf8f2}} th.grp{{text-align:center;border-bottom:1px solid #eee8d8}} td.na{{color:#b6b0a0}} .foot{{margin-top:30px;font-size:13px;color:var(--muted)}}
</style></head>
<body><div class="wrap">
<p class="eyebrow">Audience reach · updated {today:%-d %B %Y}</p>
<h1>The Just Start and Striver audience</h1>
<p class="lead">Combined reach across the Just Start Podcast, hosts Tim Chase and Eleanor Hall, and Striver, the football fan app, on TikTok, Instagram, YouTube and LinkedIn.</p>
{hero}
{daily_section(snaps, "views")}
<h2 class="sec">By brand</h2>
<div class="cards">{"".join(cards)}</div>
{('<div class="panel"><strong>Views gained since ' + datetime.date.fromisoformat(snaps[0]["date"]).strftime("%-d %b") + '</strong>' + chart(snaps, "views") + '</div>') if len(snaps) > 1 else ''}
{daily_section(snaps, "followers")}
<h2 class="sec">By channel</h2>
{"".join(sections)}
<p class="foot">Views gained only count like-for-like reads: when an account's view count is re-based (an earlier read was incomplete), that day's jump is not counted as growth. Figures are taken each morning from each platform's public profile (TikTok likes and views, Instagram reel views and YouTube channel views where shown). Totals are all-time. Day shows the latest daily reading for each channel (dated if it is not today). Week, Month and Year columns show views gained over the last 7, 30 and 365 days and appear once there is enough history. Likes are shown where platforms publish them (TikTok). For partnership enquiries: <a href="https://juststartpodcast.com/partner.html#contact">juststartpodcast.com/partner</a>.</p>
</div></body></html>'''
    open("dashboard/index.html", "w", encoding="utf-8").write(page)
    return cur

if __name__ == "__main__":
    build()
    print("Dashboard built")

def build_experiments():
    """Unlisted experiment log: dashboard/experiments.json -> dashboard/experiments.html."""
    p = "dashboard/experiments.json"
    if not os.path.exists(p): return
    exps = json.load(open(p, encoding="utf-8"))["experiments"]
    tone = {"planned": "#5a6478", "running": "#e8345e", "done": "#1f8a4c"}
    rows = "".join(
        f'<tr><td class="n">{esc(e["start"])}</td><td><b>{esc(e["name"])}</b><div class="x">{esc(e["idea"])}</div></td>'
        f'<td class="x">{esc(e["measure"])}</td><td><span class="st" style="background:{tone.get(e["status"], "#5a6478")}">{esc(e["status"])}</span></td>'
        f'<td class="x">{esc(e.get("result") or "")}</td><td class="x">{esc(e.get("decision") or "")}</td></tr>' for e in exps)
    running = sum(e["status"] == "running" for e in exps)
    page = f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Growth experiments · Just Start</title>
<link rel="icon" href="../favicon.png" type="image/png">
<style>
body{{margin:0;background:#f5f2e9;color:#1b2a47;font:16px/1.5 Barlow,system-ui,sans-serif}} .wrap{{max-width:1100px;margin:0 auto;padding:28px 18px 60px}}
h1{{font-family:Newsreader,Georgia,serif;font-size:34px;margin:0}} .lead{{color:#5a6478;max-width:70ch}}
.tw{{overflow-x:auto;background:#fff;border-radius:10px}} table{{width:100%;border-collapse:collapse;font-size:15px}}
th,td{{padding:10px 12px;border-bottom:1px solid #eee8d8;text-align:left;vertical-align:top}} th{{font-size:13px;color:#5a6478}}
td.n{{white-space:nowrap}} .x{{color:#5a6478;font-size:14px}} .st{{color:#fff;border-radius:999px;padding:2px 10px;font-size:13px;font-weight:600}} a{{color:#1b2a47}}
</style></head><body><div class="wrap">
<h1>Growth experiments</h1>
<p class="lead">One test at a time, each with one measure. {running} running now. Keep what wins, drop what doesn't. Numbers come from the <a href="./">audience dashboard</a>, TikTok, YouTube Studio and Google Search Console.</p>
<div class="tw"><table><thead><tr><th>Start</th><th>Experiment</th><th>Measure</th><th>Status</th><th>Result</th><th>Decision</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></body></html>'''
    open("dashboard/experiments.html", "w", encoding="utf-8").write(page)
