from datetime import datetime, timedelta

from .config import ROOMS
from .timeutil import parse_time, to_text


class BookingError(Exception):
    def __init__(self, message, status=400):
        super().__init__(message)
        self.status = status


def create_booking(store, data, channel="web"):
    room = data.get("room")
    if room not in ROOMS:
        raise BookingError("Unknown room")
    customer = (data.get("customer") or "").strip()
    if not customer:
        raise BookingError("Customer is required")
    try:
        start = parse_time(data["start"])
        end = parse_time(data["end"])
    except (KeyError, TypeError, ValueError):
        raise BookingError("Start and end must be ISO 8601 times")
    if end <= start:
        raise BookingError("End must be after start")

    start_text, end_text = to_text(start), to_text(end)
    if store.overlapping(room, start_text, end_text):
        raise BookingError("The room is already booked", status=409)

    minutes = int((end - start).total_seconds() // 60)
    booking = {
        "room": room,
        "start": start_text,
        "end": end_text,
        "customer": customer,
        "channel": channel,
        "price_cents": ROOMS[room] * minutes // 60,
    }
    booking["id"] = store.add(booking)
    return booking


def bookings_on(store, day):
    first = datetime.fromisoformat(day)
    rows = store.between(to_text(first), to_text(first + timedelta(days=1)))
    return [dict(row) for row in rows]


def daily_revenue(store, day):
    bookings = bookings_on(store, day)
    return {
        "day": day,
        "bookings": len(bookings),
        "revenue_cents": sum(b["price_cents"] for b in bookings),
    }
