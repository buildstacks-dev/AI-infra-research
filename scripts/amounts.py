"""Strict parsing helpers for source amounts."""

from __future__ import annotations

import re
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import Literal

MULTIPLIERS: dict[str, Decimal] = {
    "": Decimal(1),
    "k": Decimal(1_000),
    "thousand": Decimal(1_000),
    "m": Decimal(1_000_000),
    "mn": Decimal(1_000_000),
    "million": Decimal(1_000_000),
    "b": Decimal(1_000_000_000),
    "bn": Decimal(1_000_000_000),
    "billion": Decimal(1_000_000_000),
    "t": Decimal(1_000_000_000_000),
    "tn": Decimal(1_000_000_000_000),
    "trillion": Decimal(1_000_000_000_000),
}

AMOUNT_PATTERN = re.compile(
    r"^\s*(?P<open>\()?\s*\$?\s*(?P<number>\d[\d,]*(?:\.\d+)?)\s*"
    r"(?P<unit>k|thousand|m|mn|million|b|bn|billion|t|tn|trillion)?\s*"
    r"(?P<close>\))?\s*$",
    re.I,
)


def parse_usd_amount(value: str, *, allow_negative: bool = False) -> Decimal:
    """Parse an explicitly scaled USD amount into whole dollars."""

    match = AMOUNT_PATTERN.match(value)
    if not match:
        raise ValueError(f"unrecognized amount: {value!r}")
    if bool(match.group("open")) != bool(match.group("close")):
        raise ValueError(f"unbalanced accounting parentheses: {value!r}")
    try:
        number = Decimal(match.group("number").replace(",", ""))
    except InvalidOperation as exc:
        raise ValueError(f"invalid numeric amount: {value!r}") from exc
    unit = (match.group("unit") or "").lower()
    amount = number * MULTIPLIERS[unit]
    if match.group("open"):
        amount = -amount
    if amount < 0 and not allow_negative:
        raise ValueError("negative values require explicit allow_negative=True")
    return amount


def convert_to_usd(
    amount: Decimal,
    rate: Decimal,
    *,
    quote: Literal["usd_per_currency", "currency_per_usd"],
) -> Decimal:
    """Convert a source-currency amount to whole USD using an explicit quote basis."""

    if amount < 0:
        raise ValueError("currency amounts must be non-negative")
    if rate <= 0:
        raise ValueError("FX rate must be greater than zero")
    if quote == "usd_per_currency":
        converted = amount * rate
    elif quote == "currency_per_usd":
        converted = amount / rate
    else:
        raise ValueError(f"unsupported FX quote basis: {quote!r}")
    return converted.quantize(Decimal("1"), rounding=ROUND_HALF_UP)
