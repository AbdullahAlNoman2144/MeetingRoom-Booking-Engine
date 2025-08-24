
from __future__ import annotations
from typing import Protocol, Iterable, Dict, List
from .models import Room, Booking
from .value_objects import DateRange

class BookingRepository(Protocol):
    # rooms
    def add_room(self, room: Room) -> None: ...
    def list_rooms(self) -> Iterable[Room]: ...
    def get_room(self, room_id: str) -> Room: ...

    # bookings
    def add_booking(self, booking: Booking) -> None: ...
    def list_bookings(self) -> Iterable[Booking]: ...
    def bookings_for_room(self, room_id: str) -> Iterable[Booking]: ...

class InMemoryBookingRepository:
    def __init__(self):
        self._rooms: Dict[str, Room] = {}
        self._bookings: List[Booking] = []

    # rooms
    def add_room(self, room: Room) -> None:
        if room.id in self._rooms:
            raise ValueError(f"Room with id {room.id} exists")
        self._rooms[room.id] = room

    def list_rooms(self) -> Iterable[Room]:
        return list(self._rooms.values())

    def get_room(self, room_id: str) -> Room:
        try:
            return self._rooms[room_id]
        except KeyError as e:
            raise KeyError(f"Unknown room id: {room_id}") from e

    # bookings
    def add_booking(self, booking: Booking) -> None:
        # overlap check
        for b in self._bookings:
            if b.room_id == booking.room_id and b.period.overlaps(booking.period):
                raise ValueError("Overlapping booking")
        self._bookings.append(booking)

    def list_bookings(self) -> Iterable[Booking]:
        return list(self._bookings)

    def bookings_for_room(self, room_id: str) -> Iterable[Booking]:
        return [b for b in self._bookings if b.room_id == room_id]
