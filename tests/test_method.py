import unittest,math,copy
from src.method import *
class MethodTests(unittest.TestCase):
 def test_constant_feature_oracle(self):
  f=features([[2.]*128 for _ in range(12)]);self.assertEqual(f,[0.,4.,0.]*12)
 def test_invalid(self):
  with self.assertRaises(ValueError):features([[0.]*128])
