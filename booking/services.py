
from __future__ import annotations
from dataclasses import dataclass
from contextlib import contextmanager
from typing import Optional
from uuid import uuid4
from .value_objects import Money, DateRange
from .models import Booking, BookingStatus
from .repository import BookingRepository
from .pricing import PricingStrategy, SimplePricing
from .events import EventBus, BookingCreated

@dataclass
class BookingService:
    repo: BookingRepository
    pricing: PricingStrategy = SimplePricing()
    events: Optional[EventBus] = None

    def book_room(self, customer: str, room_id: str, period: DateRange) -> Booking:
        room = self.repo.get_room(room_id)
        total = self.pricing.price_for(room.hourly_rate, period)
        booking = Booking(
            id=str(uuid4()),
            room_id=room.id,
            customer=customer,
            period=period,
            total=total,
            status=BookingStatus.CONFIRMED,
        )
        with self.unit_of_work():
            self.repo.add_booking(booking)
            if self.events:
                self.events.publish(BookingCreated(booking))
        return booking

    @contextmanager
    def unit_of_work(self):
        # In-memory: nothing to do; placeholder for DB transactions.
        try:
            yield
        except Exception:
            # If using a real DB, roll back here.
            raise
