
from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Optional
from .value_objects import Money, DateRange

class BookingStatus(Enum):
    PENDING = auto()
    CONFIRMED = auto()
    CANCELLED = auto()

@dataclass(slots=True)
class Room:
    id: str
    name: str
    hourly_rate: Money
    capacity: int = 1

    def __post_init__(self):
        if self.capacity <= 0:
            raise ValueError("capacity must be positive")

@dataclass(slots=True)
class Booking:
    id: str
    room_id: str
    customer: str
    period: DateRange
    total: Money
    status: BookingStatus = field(default=BookingStatus.CONFIRMED)

    def cancel(self):
        self.status = BookingStatus.CANCELLED
