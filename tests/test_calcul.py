"""Tests unitaires du module calcul."""

import unittest

from src.calcul import additionner, soustraire, multiplier, diviser


class TestCalcul(unittest.TestCase):

    def test_additionner(self):
        self.assertEqual(additionner(2, 3), 5)

    def test_soustraire(self):
        self.assertEqual(soustraire(10, 4), 6)

    def test_multiplier(self):
        self.assertEqual(multiplier(3, 4), 12)

    def test_diviser(self):
        self.assertEqual(diviser(10, 2), 5)

    def test_diviser_par_zero(self):
        with self.assertRaises(ValueError):
            diviser(1, 0)


if __name__ == "__main__":
    unittest.main()
