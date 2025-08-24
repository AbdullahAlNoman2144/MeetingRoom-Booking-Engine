
from __future__ import annotations
from typing import Protocol
from datetime import datetime
from .value_objects import Money, DateRange

class PricingStrategy(Protocol):
    def price_for(self, hourly_rate: Money, period: DateRange) -> Money: ...

class SimplePricing:
    """Flat hourly rate * hours."""
    def price_for(self, hourly_rate: Money, period: DateRange) -> Money:
        return hourly_rate * period.hours

class WeekendSurchargePricing:
    """Adds a percentage surcharge for weekend hours (Sat/Sun)."""
    def __init__(self, base: PricingStrategy, surcharge: float = 0.2):
        if surcharge < 0:
            raise ValueError("surcharge must be >= 0")
        self.base = base
        self.surcharge = surcharge

    def price_for(self, hourly_rate: Money, period: DateRange) -> Money:
        base_price = self.base.price_for(hourly_rate, period)
        weekend_hours = 0
        for h in period.iter_hours():
            if h.weekday() >= 5:  # 5=Sat,6=Sun (adjust for locale as needed)
                weekend_hours += 1
        if weekend_hours == 0:
            return base_price
        weekend_price = hourly_rate * weekend_hours
        return base_price + (weekend_price * self.surcharge)
