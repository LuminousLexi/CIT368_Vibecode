import unittest
from astrology_app import get_zodiac_sign

class TestZodiacLogic(unittest.TestCase):

    def test_aries(self):
        # Testing the start and end range of Aries
        self.assertEqual(get_zodiac_sign(3, 21)[0], "Aries")
        self.assertEqual(get_zodiac_sign(4, 19)[0], "Aries")

    def test_capricorn_overlap(self):
        # Testing the year-end overlap for Capricorn
        self.assertEqual(get_zodiac_sign(12, 25)[0], "Capricorn")
        self.assertEqual(get_zodiac_sign(1, 5)[0], "Capricorn")

    def test_leo(self):
        # Testing a mid-summer sign
        sign, trait = get_zodiac_sign(8, 10)
        self.assertEqual(sign, "Leo")
        self.assertIn("Confident", trait)

    def test_invalid_date(self):
        # Testing a date that doesn't exist in the logic
        self.assertEqual(get_zodiac_sign(99, 99)[0], "Unknown")

if __name__ == "__main__":
    unittest.main()