import io
import unittest

from shop.imports import import_prices


class ImportTest(unittest.TestCase):
    def test_known_products_get_the_new_price(self):
        products = {"A1": {"price_cents": 100}}
        file = io.StringIO("code;price\nA1;3,25\nZ9;1,00\n")
        self.assertEqual(import_prices(file, products), 1)
        self.assertEqual(products["A1"]["price_cents"], 325)


if __name__ == "__main__":
    unittest.main()
