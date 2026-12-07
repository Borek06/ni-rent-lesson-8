import json

import pytest

from src.manager import Manager
from src.models import Parameters


def test_apartment_events_report(tmp_path):
    manager = Manager(Parameters())

    apartment_key = next(iter(manager.apartments))

    events = [
        {
            "date": "2025-01-10",
            "apartment": apartment_key,
            "description": "Awaria ogrzewania",
            "solved": False
        },
        {
            "date": "2025-01-11",
            "apartment": apartment_key,
            "description": "Naprawa kranu",
            "solved": True
        }
    ]

    file_path = tmp_path / "apartment_events.json"
    file_path.write_text(json.dumps(events), encoding="utf-8")

    manager.parameters.apartment_events_json_path = str(file_path)
    manager.load_additional_data()

    unsolved = manager.generate_apartment_events_report(apartment_key)

    assert len(unsolved) == 1
    assert unsolved[0].description == "Awaria ogrzewania"

    all_events = manager.generate_apartment_events_report(
        apartment_key, only_unsolved=False
    )

    assert len(all_events) == 2

    with pytest.raises(ValueError):
        manager.generate_apartment_events_report("nieistniejace-mieszkanie")


def test_intentional_failure():
    assert 1 == 2