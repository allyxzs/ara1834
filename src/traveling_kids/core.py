"""core.py — family pacing: age-based stretch limits, snack gaps,
nap windows and meltdown risk. Standard library only."""
import json

AGENT = "ara1834"
NUM = 1834
NAME = "Traveling with Kids Planner"
PORT = 18340
ACCENT = "#f472b6"
DATE = "2026-12-18"

DEMO = json.loads(r"""{"start": "08:30", "childAge": 5, "snackEveryMin": 150, "items": [{"name": "Drive to the station", "travelMin": 35, "stayMin": 15, "snack": true, "screen": false, "napFriendly": false}, {"name": "Train ride, window seats", "travelMin": 95, "stayMin": 20, "snack": false, "screen": true, "napFriendly": true}, {"name": "Bus across town", "travelMin": 40, "stayMin": 10, "snack": false, "screen": false, "napFriendly": false}, {"name": "Zoo visit", "travelMin": 110, "stayMin": 30, "snack": true, "screen": false, "napFriendly": false}, {"name": "Tram to the hotel", "travelMin": 25, "stayMin": 0, "snack": false, "screen": false, "napFriendly": true}]}""")


def clock(s):
    h, _, m = str(s).partition(":")
    return int(h or 0) * 60 + int(m or 0)


def fmt_clock(mins):
    m = int(round(mins)) % 1440
    return "%02d:%02d" % (m // 60, m % 60)


def max_stretch(age):
    """Comfortable continuous stretch in minutes, by youngest child's age."""
    if age < 3:
        return 60
    if age <= 5:
        return 90
    if age <= 9:
        return 120
    return 150


def plan(data):
    items = data.get("items") or []
    if not items:
        raise ValueError("items must not be empty")
    start = clock(data.get("start", "08:30"))
    age = float(data.get("childAge", 5))
    snack_every = float(data.get("snackEveryMin", 150))
    limit = max_stretch(age)
    t, stretch, since_snack, longest, snack_stops = start, 0.0, 0.0, 0.0, 0
    nap = False
    stops, alerts = [], []
    long_hits = hungry_hits = 0
    for it in items:
        seg_start = t
        dur = float(it.get("travelMin", 0))
        brk = float(it.get("stayMin", 0))
        stretch += dur
        since_snack += dur
        longest = max(longest, stretch)
        if stretch > limit:
            alerts.append({"code": "long_stretch", "item": it["name"]})
            long_hits += 1
        if it.get("snack"):
            snack_stops += 1
        elif since_snack > snack_every:
            alerts.append({"code": "hungry_gap", "item": it["name"]})
            hungry_hits += 1
        if it.get("napFriendly") and dur >= 30:
            nap = True
        depart = seg_start + dur + brk
        score = max(10.0, min(100.0, 100 - max(0.0, dur - limit) * 0.8 - (10 if dur > 90 else 0)))
        flags = ["%d min" % dur]
        if it.get("snack"):
            flags.append("snack")
        if it.get("screen"):
            flags.append("screen")
        if it.get("napFriendly"):
            flags.append("nap-friendly")
        stops.append({"name": it["name"], "arrive": fmt_clock(seg_start),
                       "depart": fmt_clock(depart), "score": round(score, 1),
                       "note": " · ".join(flags)})
        if it.get("snack"):
            since_snack = 0.0
        since_snack += brk
        stretch = 0.0 if brk >= 15 else stretch + brk
        t = depart
    total = t - start
    no_nap = (not nap) and total > 240
    late = t > 20 * 60
    if no_nap:
        alerts.append({"code": "no_nap", "item": ""})
    if late:
        alerts.append({"code": "late_finish", "item": ""})
    score = max(0.0, min(100.0, 100 - 16 * long_hits - 12 * hungry_hits
                           - (10 if no_nap else 0) - (10 if late else 0)))
    recs = []
    if long_hits:
        recs.append("add_break")
    if hungry_hits:
        recs.append("pack_snacks")
    if no_nap:
        recs.append("protect_nap")
    if late:
        recs.append("shorten_day")
    if not recs:
        recs.append("pack_snacks")
    return {
        "agent": AGENT, "start": fmt_clock(start), "finish": fmt_clock(t),
        "totalMin": round(total), "score": round(score, 1),
        "summary": [{"k": "sum1", "value": "%d min" % longest},
                    {"k": "sum2", "value": str(snack_stops)}],
        "items": stops, "alerts": alerts, "recommendations": recs,
    }


def demo_plan():
    return plan(DEMO)


def plan_text(p):
    out = ["ARA %d %s — demo (fictional data) (%s)" % (NUM, NAME, DATE),
           "Score: %s/100 · Finish %s · Total %s min" % (p["score"], p["finish"], p["totalMin"]),
           "Summary: %s · %s" % (p["summary"][0]["value"], p["summary"][1]["value"]),
           "Stops:"]
    for s in p["items"]:
        out.append("  %s→%s %s (score %s) %s" % (s["arrive"], s["depart"], s["name"], s["score"], s["note"]))
    if not p["alerts"]:
        out.append("Alerts: none")
    for al in p["alerts"]:
        out.append("Alert: %s — %s" % (al["code"], al["item"]))
    out.append("Recommendations: " + ", ".join(p["recommendations"]))
    return "\n".join(out) + "\n"


def grafico(p):
    row = 44
    h = 90 + row * len(p["items"]) + 30
    esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 %d" font-family="sans-serif">' % h,
           '<rect width="760" height="%d" fill="#0b0f17"/>' % h,
           '<text x="28" y="42" fill="#f1f5f9" font-size="22" font-weight="bold">ARA %d — per-stop score</text>' % NUM]
    for i, s in enumerate(p["items"]):
        y = 70 + row * i
        bw = int(max(0.0, min(100.0, s["score"])) * 3.6)
        out.append('<text x="28" y="%d" fill="#cbd5e1" font-size="14">%s</text>' % (y + 15, esc(s["name"][:28])))
        out.append('<rect x="300" y="%d" width="360" height="18" rx="9" fill="#ffffff22"/>' % y)
        out.append('<rect x="300" y="%d" width="%d" height="18" rx="9" fill="%s"/>' % (y, bw, ACCENT))
        out.append('<text x="672" y="%d" fill="#f1f5f9" font-size="15" font-weight="bold">%.0f</text>' % (y + 15, s["score"]))
    out.append("</svg>")
    return "\n".join(out) + "\n"
