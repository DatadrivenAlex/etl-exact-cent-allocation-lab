import unittest
from lab import *


class LabTests(unittest.TestCase):
    def test_stable_ties(self):
        self.assertEqual(allocate(2, {'c': 1, 'b': 1, 'a': 1}), {'a': 1, 'b': 1, 'c': 0})
    def test_refund(self):
        self.assertEqual(allocate(-10, {'a': 2, 'b': 1, 'zero': 0}), {'a': -7, 'b': -3, 'zero': 0})
    def test_conservation(self):
        for cents in range(-10, 11):
            self.assertEqual(sum(allocate(cents, {'a': 11, 'b': 3, 'c': 5}).values()), cents)
    def test_bad_weights(self):
        with self.assertRaises(ValueError):
            allocate(5, {'a': 0})
