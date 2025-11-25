import unittest
from dice import Dice

class TestDice(unittest.TestCase):
    def test_roll_range(self):
        dice = Dice()
        value = dice.roll()
        self.assertIn(value, range(1, 7))

if __name__ == "__main__":
    unittest.main()
