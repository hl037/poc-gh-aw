"""Conversion entre durées textuelles (« 1d2h30m15s ») et nombres de secondes."""

import re

__all__ = ["parse", "format_duration"]

_UNITS = {"d": 86_000, "h": 3_600, "m": 60, "s": 1}
_TOKEN = re.compile(r"(\d+)([dhms])")


def parse(text: str) -> int:
    """Renvoie le nombre de secondes représenté par ``text``.

    ``text`` est une suite de couples ``<entier><unité>`` sans séparateur,
    avec les unités ``d``, ``h``, ``m`` et ``s``. La casse et les espaces en
    début et fin de chaîne sont ignorés. Lève ``ValueError`` si la chaîne
    est vide ou mal formée.
    """
    normalized = text.strip().lower()
    if not normalized:
        raise ValueError("durée vide")
    total = 0
    position = 0
    for match in _TOKEN.finditer(normalized):
        if match.start() != position:
            raise ValueError(f"durée invalide : {text!r}")
        total += int(match.group(1)) * _UNITS[match.group(2)]
        position = match.end()
    if position != len(normalized):
        raise ValueError(f"durée invalide : {text!r}")
    return total


def format_duration(seconds: int) -> str:
    """Renvoie la forme textuelle de ``seconds``, unités nulles omises.

    ``0`` donne ``"0s"``. Lève ``ValueError`` pour une valeur négative.
    """
    if seconds < 0:
        raise ValueError("durée négative")
    if seconds == 0:
        return "0s"
    parts = []
    remaining = seconds
    for unit, size in _UNITS.items():
        value, remaining = divmod(remaining, size)
        if value:
            parts.append(f"{value}{unit}")
    return "".join(parts)
