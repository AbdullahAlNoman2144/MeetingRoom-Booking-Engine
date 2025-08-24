
from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Dict, List, Type, Any
from .models import Booking

@dataclass(frozen=True, slots=True)
class BookingCreated:
    booking: Booking

class EventBus:
    def __init__(self):
        self._handlers: Dict[type, List[Callable[[Any], None]]] = {}

    def subscribe(self, event_type: Type, handler: Callable[[Any], None]) -> None:
        self._handlers.setdefault(event_type, []).append(handler)

    def publish(self, event: Any) -> None:
        for h in self._handlers.get(type(event), []):
            h(event)
