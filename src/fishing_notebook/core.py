
"""Fishing tournament notebook core: weigh-in bag, best spot/bait, size flags."""
from collections import defaultdict

DEMO = {
    "min_length_cm": 30,
    "catches": [
        {"species": "largemouth bass", "weight_kg": 2.85, "length_cm": 48, "spot": "north reeds", "bait": "jig"},
        {"species": "largemouth bass", "weight_kg": 1.60, "length_cm": 41, "spot": "dam wall", "bait": "crankbait"},
        {"species": "peacock bass", "weight_kg": 3.40, "length_cm": 55, "spot": "north reeds", "bait": "jig"},
        {"species": "largemouth bass", "weight_kg": 0.90, "length_cm": 34, "spot": "south bay", "bait": "soft plastic"},
        {"species": "peacock bass", "weight_kg": 2.10, "length_cm": 46, "spot": "fallen timber", "bait": "spinnerbait"},
        {"species": "largemouth bass", "weight_kg": 1.90, "length_cm": 43, "spot": "north reeds", "bait": "soft plastic"},
        {"species": "trahira", "weight_kg": 0.70, "length_cm": 28, "spot": "south bay", "bait": "jig"},
    ],
}


def _best(catches, field):
    totals = defaultdict(float)
    counts = defaultdict(int)
    for c in catches:
        totals[c.get(field, "?")] += float(c.get("weight_kg", 0))
        counts[c.get(field, "?")] += 1
    if not totals:
        return None
    name = max(totals, key=lambda k: (totals[k], counts[k]))
    return {"name": name, "weight_kg": round(totals[name], 2), "catches": counts[name]}


def analyze(data):
    catches = list(data.get("catches", []))
    min_len = float(data.get("min_length_cm", 0) or 0)
    legal = [c for c in catches if float(c.get("length_cm", 0)) >= min_len] if min_len else catches
    undersize = [c for c in catches if min_len and float(c.get("length_cm", 0)) < min_len]
    ranked = sorted(legal, key=lambda c: float(c.get("weight_kg", 0)), reverse=True)
    bag = ranked[:5]
    bag_kg = round(sum(float(c["weight_kg"]) for c in bag), 2)
    biggest = ranked[0] if ranked else None
    total_kg = round(sum(float(c.get("weight_kg", 0)) for c in catches), 2)
    avg_len = round(sum(float(c.get("length_cm", 0)) for c in catches) / len(catches), 1) if catches else 0.0
    return {
        "headline": f"Bag {bag_kg:.2f} kg · biggest {float(biggest['weight_kg']):.2f} kg" if biggest else "No legal catches",
        "catches": len(catches),
        "legal": len(legal),
        "undersize_flagged": len(undersize),
        "bag_top5_kg": bag_kg,
        "bag": [{"species": c["species"], "weight_kg": c["weight_kg"], "spot": c["spot"], "bait": c["bait"]} for c in bag],
        "biggest": ({"species": biggest["species"], "weight_kg": biggest["weight_kg"],
                     "length_cm": biggest["length_cm"], "spot": biggest["spot"]} if biggest else None),
        "total_kg": total_kg,
        "avg_length_cm": avg_len,
        "best_spot": _best(legal, "spot"),
        "best_bait": _best(legal, "bait"),
        "next_to_cull_kg": round(float(bag[-1]["weight_kg"]), 2) if len(bag) == 5 else None,
    }


def report_text(r):
    lines = [f"catches {r['catches']} | legal {r['legal']} | undersize flagged {r['undersize_flagged']}"]
    for i, c in enumerate(r["bag"], 1):
        lines.append(f"bag {i}: {c['species']} {c['weight_kg']:.2f} kg at {c['spot']} on {c['bait']}")
    lines.append(f"weigh-in bag (top 5) {r['bag_top5_kg']:.2f} kg | total {r['total_kg']:.2f} kg | avg length {r['avg_length_cm']} cm")
    if r["best_spot"]:
        lines.append(f"best spot {r['best_spot']['name']} ({r['best_spot']['weight_kg']:.2f} kg) | best bait {r['best_bait']['name']} ({r['best_bait']['weight_kg']:.2f} kg)")
    if r["next_to_cull_kg"] is not None:
        lines.append(f"next fish to beat for the bag: {r['next_to_cull_kg']:.2f} kg")
    return "\n".join(lines) + "\n"


def grafico_svg():
    weights = [c["weight_kg"] for c in DEMO["catches"]]
    mx = max(weights)
    bars = ""
    for i, v in enumerate(weights):
        h = int(v / mx * 180)
        x, y = 70 + i * 102, 240 - h
        bars += (f'<rect x="{x}" y="{y}" width="62" height="{h}" rx="10" fill="#a78bfa" '
                 f'opacity="{0.55 + 0.45 * (i + 1) / len(weights):.2f}"/>'
                 f'<text x="{x + 31}" y="{y - 10}" text-anchor="middle" fill="#eef2f7" '
                 f'font-size="18" font-weight="700" font-family="sans-serif">{v:.2f}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 300">'
            '<rect width="820" height="300" rx="24" fill="#070b14"/>'
            '<text x="40" y="44" fill="#eef2f7" font-size="25" font-weight="800" '
            'font-family="sans-serif">Catch weights (kg)</text>' + bars +
            '<line x1="40" y1="240" x2="780" y2="240" stroke="#334155" stroke-width="2"/></svg>\n')
