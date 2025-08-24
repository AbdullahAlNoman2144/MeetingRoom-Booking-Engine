
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from typing import Iterable

def _to_decimal(x: float | int | str | Decimal) -> Decimal:
    return x if isinstance(x, Decimal) else Decimal(str(x))

@dataclass(frozen=True, slots=True)
class Money:
    amount: Decimal
    currency: str = "BDT"

    def __post_init__(self):
        if self.amount < 0:
            raise ValueError("Money cannot be negative")
        if not self.currency:
            raise ValueError("Currency code required")

    @staticmethod
    def from_number(n: float | int | str, currency: str = "BDT") -> "Money":
        return Money(_to_decimal(n).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), currency)

    def __add__(self, other: "Money") -> "Money":
        self._check_currency(other)
        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other: "Money") -> "Money":
        self._check_currency(other)
        if self.amount < other.amount:
            raise ValueError("Resulting Money would be negative")
        return Money(self.amount - other.amount, self.currency)

    def __mul__(self, n: int | float | Decimal) -> "Money":
        d = _to_decimal(n)
        return Money((self.amount * d).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), self.currency)

    def _check_currency(self, other: "Money"):
        if self.currency != other.currency:
            raise TypeError(f"Currency mismatch: {self.currency} != {other.currency}")

    def __repr__(self) -> str:
        return f"{self.amount} {self.currency}"

@dataclass(frozen=True, slots=True)
class DateRange:
    start: datetime
    end: datetime

    def __post_init__(self):
        if self.end <= self.start:
            raise ValueError("end must be after start")

    @property
    def hours(self) -> int:
        return int((self.end - self.start).total_seconds() // 3600)

    @property
    def days(self) -> int:
        return (self.end.date() - self.start.date()).days

    def overlaps(self, other: "DateRange") -> bool:
        return self.start < other.end and other.start < self.end

    def contains(self, dt: datetime) -> bool:
        return self.start <= dt < self.end

    @staticmethod
    def from_hours(start: datetime, hours: int) -> "DateRange":
        if hours <= 0:
            raise ValueError("hours must be positive")
        return DateRange(start=start, end=start + timedelta(hours=hours))

    def iter_hours(self) -> Iterable[datetime]:
        cur = self.start
        while cur < self.end:
            yield cur
            cur += timedelta(hours=1)
