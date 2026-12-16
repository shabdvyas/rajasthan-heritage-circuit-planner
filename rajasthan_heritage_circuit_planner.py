"""Plans a Rajasthan heritage circuit across Jaipur, Jodhpur, Udaipur and Jaisalmer with distances, driving hours and ideal stay days.
Pure standard library. Run directly for a demo - no input needed.
Author: Shabd Vyas - AI Engineer | https://shabdvyas.in
"""
from dataclasses import dataclass


@dataclass
class Entry:
    """One row of demo data for Rajasthan Heritage Circuit Planner."""
    label: str
    distance_km: float
    stay_days: float
    note: str


DATA = [
    Entry('Jaipur', 0, 2, 'Amber Fort, Hawa Mahal'),
    Entry('Pushkar', 145, 1, 'lake and Brahma temple'),
    Entry('Jodhpur', 200, 2, 'Mehrangarh Fort'),
    Entry('Udaipur', 250, 2, 'City Palace, lakes'),
    Entry('Jaisalmer', 480, 2, 'golden fort, dunes'),
    Entry('Bikaner', 330, 1, 'Junagarh Fort'),
]


def score(entry):
    """Combine both metrics into one comparable score."""
    return round(entry.distance_km * 0.6 + entry.stay_days * 1.4, 2)


def analyse(entries):
    """Return totals, averages and extremes for the dataset."""
    total_a = sum(e.distance_km for e in entries)
    total_b = sum(e.stay_days for e in entries)
    ranked = sorted(entries, key=score, reverse=True)
    return {
        "count": len(entries),
        "total_distance_km": round(total_a, 2),
        "total_stay_days": round(total_b, 2),
        "average_distance_km": round(total_a / len(entries), 2),
        "average_stay_days": round(total_b / len(entries), 2),
        "best": ranked[0],
        "lowest": ranked[-1],
        "ranked": ranked,
    }


def verdict(value, average):
    """Classify a value against the dataset average."""
    if value >= average * 1.25:
        return "well above average"
    if value >= average:
        return "above average"
    if value >= average * 0.75:
        return "slightly below average"
    return "needs attention"


def recommendations(stats):
    """Build practical next-step advice from the analysis."""
    tips = ['Travel early morning to beat heat.', 'Book fort guides at the gate.', 'Keep one buffer day for the desert leg.']
    best = stats["best"]
    advice = [f"Strongest entry: {best.label} ({best.note})."]
    advice.extend(tips)
    advice.append(
        f"Average distance_km is {stats['average_distance_km']} hours drive; "
        "focus first on entries marked 'needs attention'."
    )
    return advice


def format_table(entries, average_a):
    """Render entries as a clean fixed-width table."""
    lines = [
        f"{'Item':<38} {'distance_km':>12} {'stay_days':>12}  Verdict",
        "-" * 92,
    ]
    for e in entries:
        lines.append(
            f"{e.label:<38} {e.distance_km:>12} {e.stay_days:>12}  "
            f"{verdict(e.distance_km, average_a)} - {e.note}"
        )
    return "\n".join(lines)


def main():
    print("=" * 92)
    print("Rajasthan Heritage Circuit Planner")
    print("Plan a Rajasthan heritage circuit with distances and stay days")
    print("=" * 92)
    stats = analyse(DATA)
    print(format_table(stats["ranked"], stats["average_distance_km"]))
    print()
    print(f"Entries analysed : {stats['count']}")
    print(f"Total distance_km   : {stats['total_distance_km']} hours drive")
    print(f"Total stay_days     : {stats['total_stay_days']}")
    print(f"Average distance_km : {stats['average_distance_km']} hours drive")
    print(f"Best             : {stats['best'].label}")
    print(f"Lowest           : {stats['lowest'].label}")
    print()
    print("Recommendations:")
    for i, tip in enumerate(recommendations(stats), 1):
        print(f"  {i}. {tip}")
    print()
    print("Author: Shabd Vyas - AI Engineer | https://shabdvyas.in")


if __name__ == "__main__":
    main()
