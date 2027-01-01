import unittest

from shop.refunds import RefundError, refund


def order():
    return {"paid_cents": 5000, "refunded_cents": 0}


class RefundTest(unittest.TestCase):
    def test_a_refund_is_added_to_the_order(self):
        paid = order()
        self.assertEqual(refund(paid, "12,50"), "Refunded 12,50 euros")
        self.assertEqual(paid["refunded_cents"], 1250)

    def test_a_refund_cannot_be_more_than_what_was_paid(self):
        with self.assertRaises(RefundError):
            refund(order(), "50,01")


if __name__ == "__main__":
    unittest.main()
