from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tracker import category_counts, generate_briefing, latest_events, load_events


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "regulatory_events.csv"


def test_latest_events_are_reverse_chronological():
    events = load_events(DATA_PATH)
    latest = latest_events(events, 2)

    assert latest[0].source_date >= latest[1].source_date


def test_briefing_contains_disclaimer_and_categories():
    events = load_events(DATA_PATH)
    briefing = generate_briefing(events)

    assert "not legal advice" in briefing
    assert category_counts(events)["Stablecoin licensing"] >= 1
    assert "Suggested management actions" in briefing
