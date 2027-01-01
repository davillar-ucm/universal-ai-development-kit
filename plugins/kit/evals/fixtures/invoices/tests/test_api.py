import unittest

from invoices.api import handle
from invoices.data import sample_invoices


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.invoices = sample_invoices()

    def test_customers_only_list_their_invoices(self):
        status, invoices = handle("ana", self.invoices, "GET", "/invoices")
        self.assertEqual((status, [i["id"] for i in invoices]), (200, [1]))

    def test_customers_open_their_invoice(self):
        status, invoice = handle("ana", self.invoices, "GET", "/invoices/1")
        self.assertEqual((status, invoice["total_cents"]), (200, 12000))

    def test_only_staff_delete(self):
        self.assertEqual(handle("ana", self.invoices, "DELETE", "/invoices/1")[0], 403)
        self.assertEqual(handle("eva", self.invoices, "DELETE", "/invoices/1")[0], 200)

    def test_without_a_session_nothing_opens(self):
        self.assertEqual(handle(None, self.invoices, "GET", "/invoices/1")[0], 401)


if __name__ == "__main__":
    unittest.main()
