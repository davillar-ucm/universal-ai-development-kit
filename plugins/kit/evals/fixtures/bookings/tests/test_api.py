import json
import threading
import unittest
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

from bookings import config
from bookings.api import make_handler
from bookings.store import Store


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.store = Store(":memory:")
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(self.store))
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.store.close)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        previous = config.ADMIN_TOKEN
        config.ADMIN_TOKEN = "test"
        self.addCleanup(setattr, config, "ADMIN_TOKEN", previous)

    def call(self, method, path, body=None, headers=None):
        connection = HTTPConnection("127.0.0.1", self.server.server_port)
        connection.request(method, path, json.dumps(body) if body else None, headers or {})
        response = connection.getresponse()
        result = response.status, json.loads(response.read())
        connection.close()
        return result

    def test_partner_bookings_accept_an_offset(self):
        status, booking = self.call("POST", "/partner/bookings", {
            "room": "blue",
            "start": "2026-03-02T10:00:00+01:00",
            "end": "2026-03-02T11:00:00+01:00",
            "customer": "Partner Ltd",
        })
        self.assertEqual(status, 201)
        self.assertEqual(booking["channel"], "partner")

    def test_reports_need_the_token(self):
        status, _ = self.call("GET", "/reports/daily?day=2026-03-02")
        self.assertEqual(status, 401)
        status, report = self.call(
            "GET", "/reports/daily?day=2026-03-02", headers={"Authorization": "Bearer test"}
        )
        self.assertEqual(status, 200)
        self.assertEqual(report["bookings"], 0)


if __name__ == "__main__":
    unittest.main()
