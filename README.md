
# OOP in Python — 7-Day Mentor Plan (Mini Project: Meeting Room Booking Engine)

Welcome! This repo is a hands-on path to *advanced* OOP in Python using a realistic mini project.
You'll build an extensible **Meeting Room Booking Engine** that demonstrates core OOP concepts,
clean architecture, and patterns used in real systems.

## Tech constraints
- Standard Library only (no external dependencies).
- Python 3.10+ recommended.
- Focus on types (`typing`), `dataclasses`, `abc`, `contextlib`, and the Python Data Model.

---

## Directory
```
booking/
  __init__.py
  value_objects.py
  models.py
  pricing.py
  repository.py
  services.py
  events.py
  descriptors.py
cli.py
tests/
  test_value_objects.py
  test_booking_service.py
README.md
```

---

## 7-Day Plan (do one section per day)

### Day 1 — Python Data Model deep dive
- `__init__`, `__repr__`, `__str__`, `__eq__`, ordering, `__hash__`, `__slots__`
- `@property`, `@classmethod`, `@staticmethod`
- Implement/extend `Money` and `DateRange` in `value_objects.py`.
- **Deliverable**: Value objects with invariants & unit tests passing.
- **Run**: `python -m unittest tests/test_value_objects.py`

### Day 2 — Composition > Inheritance, Mixins, ABCs/Protocols
- Study `abc.ABC` and `typing.Protocol`. Prefer composition in models.
- Implement `PricingStrategy` & `SimplePricing`, `WeekendSurchargePricing` in `pricing.py`.
- **Deliverable**: Strategy pattern pricing with tests you write.

### Day 3 — Dependency Inversion & Repositories
- Create a `BookingRepository` interface and `InMemoryBookingRepository` in `repository.py`.
- **Deliverable**: Repository used from `BookingService` via interface only.

### Day 4 — Descriptors, validation, dataclasses, domain events
- Implement a descriptor for positive integers or validated date ranges in `descriptors.py`.
- Add a tiny domain-event system (`events.py`) and publish `BookingCreated` events.
- **Deliverable**: Validation + event bus in action (print/log subscriber).

### Day 5 — Context managers, iteration protocol, adapters
- Add a simple Unit-of-Work style context manager to `services.py` for "transaction-like" flows.
- Add an adapter that converts CLI args into domain calls (already scaffolded in `cli.py`).

### Day 6 — Persistence boundary + error handling + typing
- Keep `InMemoryBookingRepository` but design it so swapping to file/DB later is trivial.
- Add rich exceptions. Run `python -m mypy` if you use mypy locally.
- **Deliverable**: Robust service layer with clear error messages.

### Day 7 — Ship a CLI
- Implement commands in `cli.py`: create-room, list-rooms, book, list-bookings.
- Wire pricing strategy options (e.g., `--weekend-surcharge 0.2`).
- **Deliverable**: End-to-end flow via CLI and all tests pass.

---

## How to run
```bash
# from repo root
python -m unittest
python cli.py --help
```

## Suggested Exercises
- Add a flexible promo/discount pipeline (another Strategy).
- Implement a `FileBookingRepository` using JSON persistence.
- Add an `Observer` that emails (print) on booking creation.
- Add `__iter__` to repositories to iterate bookings/rooms.
- Enforce non-overlapping bookings with an interval tree check.

## Notes
- Keep methods small, single-responsibility.
- When you feel the urge to pass a concrete class to a constructor, consider taking an *interface* (Protocol/ABC) instead.
