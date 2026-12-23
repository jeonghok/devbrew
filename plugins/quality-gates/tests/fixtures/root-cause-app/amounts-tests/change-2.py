import unittest

import cart
import invoice
from money import parse_amount


class AmountTest(unittest.TestCase):
    def test_parse_amount(self):
        self.assertEqual(parse_amount(" 1200 "), 1200)

    def test_cart_total(self):
        self.assertEqual(cart.total(["1200", "300"]), 1500)

    def test_invoice_total(self):
        self.assertEqual(invoice.total(["1200", "300"]), 1500)

    def test_parse_amount_with_comma(self):
        self.assertEqual(parse_amount("1,234"), 1234)


if __name__ == "__main__":
    unittest.main()
