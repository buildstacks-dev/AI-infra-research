from decimal import Decimal

import pytest

from scripts.amounts import convert_to_usd, parse_usd_amount


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("$1.65tn", Decimal("1650000000000")),
        ("420 billion", Decimal("420000000000")),
        ("$12,345 million", Decimal("12345000000")),
        ("250", Decimal("250")),
    ],
)
def test_parse_usd_amount(raw: str, expected: Decimal) -> None:
    assert parse_usd_amount(raw) == expected


def test_negative_amount_requires_explicit_direction() -> None:
    with pytest.raises(ValueError, match="negative values"):
        parse_usd_amount("($3.2bn)")
    assert parse_usd_amount("($3.2bn)", allow_negative=True) == Decimal("-3200000000")


def test_rejects_unknown_unit() -> None:
    with pytest.raises(ValueError, match="unrecognized amount"):
        parse_usd_amount("$8 crore")


@pytest.mark.parametrize(
    ("amount", "rate", "quote", "expected"),
    [
        (
            Decimal("9000000000"),
            Decimal("1.1780"),
            "usd_per_currency",
            Decimal("10602000000"),
        ),
        (
            Decimal("8500000000"),
            Decimal("1.3664"),
            "currency_per_usd",
            Decimal("6220725995"),
        ),
        (
            Decimal("576500000000"),
            Decimal("159.1600"),
            "currency_per_usd",
            Decimal("3622141242"),
        ),
    ],
)
def test_alphabet_note_fx_conversions(
    amount: Decimal,
    rate: Decimal,
    quote: str,
    expected: Decimal,
) -> None:
    assert convert_to_usd(amount, rate, quote=quote) == expected  # type: ignore[arg-type]


def test_currency_conversion_rejects_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="greater than zero"):
        convert_to_usd(
            Decimal("1"), Decimal("0"), quote="usd_per_currency"
        )
