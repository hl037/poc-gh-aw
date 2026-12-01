import pytest

from durations import format_duration, parse


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("45s", 45),
        ("1m30s", 90),
        ("2h", 7_200),
        ("1h30m", 5_400),
        (" 1H05M ", 3_900),
    ],
)
def test_parse(text, expected):
    assert parse(text) == expected


@pytest.mark.parametrize("text", ["", "   ", "1x", "h1", "1h 30m", "1.5h"])
def test_parse_invalid(text):
    with pytest.raises(ValueError):
        parse(text)


@pytest.mark.parametrize(
    ("seconds", "expected"),
    [
        (0, "0s"),
        (45, "45s"),
        (90, "1m30s"),
        (3_600, "1h"),
        (3_661, "1h1m1s"),
    ],
)
def test_format_duration(seconds, expected):
    assert format_duration(seconds) == expected


def test_format_duration_negative():
    with pytest.raises(ValueError):
        format_duration(-1)
