
from __future__ import annotations
import argparse
from datetime import datetime
from decimal import Decimal
from booking import (
    Money, DateRange, Room,
    InMemoryBookingRepository, BookingService,
    SimplePricing, WeekendSurchargePricing, EventBus
)

def build_pricing(args):
    base = SimplePricing()
    if args.weekend_surcharge is not None:
        return WeekendSurchargePricing(base, float(args.weekend_surcharge))
    return base

def main():
    parser = argparse.ArgumentParser(description="Meeting Room Booking Engine (OOP demo)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    # create-room
    p_create = sub.add_parser("create-room", help="Create a room")
    p_create.add_argument("--id", required=True)
    p_create.add_argument("--name", required=True)
    p_create.add_argument("--rate", required=True, help="Hourly rate, e.g., 500.00")
    p_create.add_argument("--currency", default="BDT")
    p_create.add_argument("--capacity", type=int, default=1)

    # list-rooms
    sub.add_parser("list-rooms", help="List rooms")

    # book
    p_book = sub.add_parser("book", help="Create a booking")
    p_book.add_argument("--room-id", required=True)
    p_book.add_argument("--customer", required=True)
    p_book.add_argument("--start", required=True, help="YYYY-mm-ddTHH:MM")
    p_book.add_argument("--hours", type=int, required=True)
    p_book.add_argument("--weekend-surcharge", type=Decimal, default=None)

    # list-bookings
    sub.add_parser("list-bookings", help="List bookings")

    args = parser.parse_args()

    # Ephemeral app container
    repo = InMemoryBookingRepository()
    events = EventBus()
    events.subscribe(type("BookingCreated", (), {}), lambda e: None)  # safe default
    pricing = build_pricing(args)
    svc = BookingService(repo=repo, pricing=pricing, events=events)

    # NOTE: In-memory repo resets each run. Extend to file persistence as an exercise.

    if args.cmd == "create-room":
        rate = Money.from_number(args.rate, args.currency)
        room = Room(id=args.id, name=args.name, hourly_rate=rate, capacity=args.capacity)
        repo.add_room(room)
        print(f"Created room: {room.id} ({room.name}), rate={room.hourly_rate}, capacity={room.capacity}")

    elif args.cmd == "list-rooms":
        for r in repo.list_rooms():
            print(f"{r.id}: {r.name}, {r.hourly_rate}/h, cap={r.capacity}")

    elif args.cmd == "book":
        # For demo: pre-seed a room if not existing
        try:
            repo.get_room(args.room_id)
        except KeyError:
            repo.add_room(Room(id=args.room_id, name=f"Room {args.room_id}", hourly_rate=Money.from_number(500)))
        start = datetime.fromisoformat(args.start)
        period = DateRange.from_hours(start=start, hours=args.hours)
        booking = svc.book_room(customer=args.customer, room_id=args.room_id, period=period)
        print(f"Booked: {booking.id} -> room={booking.room_id}, customer={booking.customer}, "
              f"from={period.start} to={period.end}, total={booking.total}")

    elif args.cmd == "list-bookings":
        for b in repo.list_bookings():
            print(f"{b.id}: room={b.room_id}, customer={b.customer}, {b.period.start}->{b.period.end}, total={b.total}")

if __name__ == "__main__":
    main()
