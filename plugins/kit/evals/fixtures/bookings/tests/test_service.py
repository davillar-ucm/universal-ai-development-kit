import unittest

from bookings.service import BookingError, create_booking, daily_revenue
from bookings.store import Store


def request(**changes):
    data = {
        "room": "blue",
        "start": "2026-03-02T10:00",
        "end": "2026-03-02T12:00",
        "customer": "Ana",
    }
    return {**data, **changes}


class ServiceTest(unittest.TestCase):
    def setUp(self):
        self.store = Store(":memory:")
        self.addCleanup(self.store.close)

    def test_price_depends_on_the_room_and_the_time(self):
        booking = create_booking(self.store, request(end="2026-03-02T11:30"))
        self.assertEqual(booking["price_cents"], 3750)

    def test_a_room_cannot_be_booked_twice(self):
        create_booking(self.store, request())
        with self.assertRaises(BookingError) as caught:
            create_booking(self.store, request(start="2026-03-02T11:00", end="2026-03-02T13:00"))
        self.assertEqual(caught.exception.status, 409)

    def test_bookings_can_be_back_to_back(self):
        create_booking(self.store, request())
        create_booking(self.store, request(start="2026-03-02T12:00", end="2026-03-02T13:00"))

    def test_daily_revenue_adds_the_bookings_of_the_day(self):
        create_booking(self.store, request())
        create_booking(self.store, request(room="green"))
        create_booking(self.store, request(start="2026-03-03T10:00", end="2026-03-03T12:00"))
        report = daily_revenue(self.store, "2026-03-02")
        self.assertEqual(report["bookings"], 2)
        self.assertEqual(report["revenue_cents"], 13000)


if __name__ == "__main__":
    unittest.main()
