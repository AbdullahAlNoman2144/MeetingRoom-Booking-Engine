
import unittest
from decimal import Decimal
from datetime import datetime, timedelta
from booking import Money, DateRange

class TestValueObjects(unittest.TestCase):
    def test_money_arithmetic(self):
        a = Money.from_number(100)
        b = Money.from_number(50)
        self.assertEqual((a + b).amount, Decimal('150.00'))
        self.assertEqual((a - b).amount, Decimal('50.00'))
        self.assertEqual((b * 2).amount, Decimal('100.00'))

    def test_date_range(self):
        start = datetime(2025, 1, 1, 9, 0)
        dr = DateRange.from_hours(start, 3)
        self.assertEqual(dr.hours, 3)
        self.assertTrue(dr.contains(datetime(2025,1,1,10,0)))

if __name__ == "__main__":
    unittest.main()
