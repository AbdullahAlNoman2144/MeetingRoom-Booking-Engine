
import unittest
from datetime import datetime
from booking import (
    Money, DateRange, Room,
    InMemoryBookingRepository, BookingService, SimplePricing
)

class TestBookingService(unittest.TestCase):
    def test_booking_flow(self):
        repo = InMemoryBookingRepository()
        svc = BookingService(repo=repo, pricing=SimplePricing())
        room = Room(id="R1", name="Board", hourly_rate=Money.from_number(100))
        repo.add_room(room)
        period = DateRange.from_hours(datetime(2025,1,1,9), 2)
        booking = svc.book_room(customer="Noman", room_id="R1", period=period)
        self.assertEqual(booking.total.amount, room.hourly_rate.amount * 2)

if __name__ == "__main__":
    unittest.main()
