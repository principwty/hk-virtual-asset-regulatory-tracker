from __future__ import annotations

import csv
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RegulatoryEvent:
    source_date: str
    regulator: str
    topic: str
    risk_theme: str
    control_implication: str
    source_url: str
    review_status: str


def load_events(path: str | Path) -> list[RegulatoryEvent]:
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return [RegulatoryEvent(**row) for row in reader]


def category_counts(events: list[RegulatoryEvent]) -> dict[str, int]:
    return dict(Counter(event.risk_theme for event in events))


def latest_events(events: list[RegulatoryEvent], limit: int = 3) -> list[RegulatoryEvent]:
    return sorted(events, key=lambda event: event.source_date, reverse=True)[:limit]


def generate_briefing(events: list[RegulatoryEvent]) -> str:
    latest = latest_events(events, 3)
    lines = [
        "# Hong Kong Virtual Asset Weekly Risk Update",
        "",
        "## Executive view",
        "Hong Kong's virtual asset framework continues to move from licensing design into operating controls. Risk teams should evidence how regulatory developments are mapped to platform due diligence, product governance, stablecoin controls, and AML/KYT monitoring.",
        "",
        "## Latest tracked updates",
    ]
    for event in latest:
        lines.append(f"- {event.source_date} | {event.regulator} | {event.topic}: {event.control_implication}")
    lines.extend(
        [
            "",
            "## Risk themes",
        ]
    )
    for category, count in sorted(category_counts(events).items()):
        lines.append(f"- {category}: {count} tracked item(s)")
    lines.extend(
        [
            "",
            "## Suggested management actions",
            "- Verify platform and issuer status against official SFC/HKMA public registers before onboarding or routing activity.",
            "- Assign control owners for stablecoin product governance, reserve/redemption due diligence, and customer communications.",
            "- Refresh AML/KYT typologies for scams, illicit services, bridge abuse, and DeFi exploit proceeds.",
            "",
            "## Disclaimer",
            "This briefing is based on a sample public-source tracker and is not legal advice.",
        ]
    )
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python src/tracker.py data/regulatory_events.csv")
        return 1
    print(generate_briefing(load_events(argv[1])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
