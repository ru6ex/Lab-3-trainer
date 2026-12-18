"""Настройки и сохранение рекордов по языку и длительности."""

import json
from pathlib import Path

TIMES = (30, 60, 90)
SIZES = ("560x340", "660x390", "800x450")
FILE = Path(__file__).with_name("records.json")


def load_records():
    empty = {"30": 0, "60": 0, "90": 0}
    empty.update({"en_30": 0, "en_60": 0, "en_90": 0})
    try:
        data = json.loads(FILE.read_text(encoding="utf-8"))
        for seconds in TIMES:
            data.setdefault(f"en_{seconds}", 0)
        for key in empty:
            if type(data[key]) is not int or data[key] < 0:
                return empty
        return data
    except (OSError, ValueError, AttributeError, KeyError, TypeError):
        return empty


def save_records(records):
    try:
        FILE.write_text(json.dumps(records), encoding="utf-8")
        return True
    except OSError:
        return False
