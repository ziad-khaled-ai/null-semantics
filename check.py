"""Compare Python formatting with null-propagating concatenation in SQLite."""
import sqlite3
from contextlib import closing

SAMPLES = (None, "", "مرحبا", "None", "O'Brien", "a\nb", "🔎")


def compare(db, value):
    if value is not None and not isinstance(value, str):
        raise TypeError("Expected text or None")
    raw, fixed = db.execute(
        "SELECT '[' || ?1 || ']', '[' || coalesce(?1, 'None') || ']'",
        (value,),
    ).fetchone()
    return f"[{value}]", raw, fixed


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as db:
        for sample in SAMPLES:
            py, raw, fixed = compare(db, sample)
            print(f"{ascii(sample)}: Python={ascii(py)} SQL={ascii(raw)} repaired={ascii(fixed)}")
