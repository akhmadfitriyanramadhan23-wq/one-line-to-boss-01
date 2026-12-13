"""The deleted draft: one honest line to the boss, no consequences."""

from pathlib import Path as _P

_LINE = (
    "Per my last email — the one you forwarded back to me Friday at 2:14 a.m. "
    "with 'thoughts?' and my name deleted — I quit; the final_v7_REAL_FINAL "
    "deck is yours now."
)
_TARGET = _P("/output/entry.txt")


def _deliver():
    """Write the line where the harness looks, else beside the script."""
    try:
        _TARGET.parent.mkdir(parents=True, exist_ok=True)
        _TARGET.write_text(_LINE, encoding="utf-8")
    except OSError:
        _P("entry.txt").write_text(_LINE, encoding="utf-8")
    assert 1 <= len(_LINE) <= 200, "line must fit the 200-character gate"
    assert "\n" not in _LINE, "one line only"
    print(_LINE)


if __name__ == "__main__":
    _deliver()
