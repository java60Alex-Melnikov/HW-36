from unittest import TestCase
from ltr_evaluation import ltrEvaluation
class TestLtrEvaluation(TestCase):
    
    def test_ltr_eval(self):
        expr = "(3 + (2 * 10 / (40 - 20))+(3 * 4)) * 10"
        self.assertAlmostEqual(160.0, ltrEvaluation(expr),places=1)
        expr = "((3.5 + (2 * 10.45 / (40.5 - 40))+(3 * 4)) * (10.2 ** 2)) / 2.55"
        self.assertAlmostEqual(((3.5 + (2 * 10.45 / (40.5 - 40))+(3 * 4)) * (10.2 ** 2)) / 2.55, ltrEvaluation(expr),places=1)
        with self.assertRaises(ValueError):
            ltrEvaluation("4 + 2   5")
        with self.assertRaises(ZeroDivisionError):
            ltrEvaluation("4 + 2  / (20 / 20 - 1)")
    
    def test_ltr_eval_syntax(self):
        with self.assertRaises(ValueError):
            ltrEvaluation("10 + * 20")
        with self.assertRaises(ValueError):
            ltrEvaluation("10 + 20 -")

    def test_ltr_eval_parentheses(self):
        with self.assertRaises(ValueError):
            ltrEvaluation("(10 + 20")

    def test_ltr_eval_power(self):
        self.assertEqual(8, ltrEvaluation("2 ** 3"))
        self.assertEqual(16, ltrEvaluation("2 ** 3 * 2"))
        self.assertEqual(256, ltrEvaluation("2 ** (3 + 5)"))
        with self.assertRaises(ValueError):
            ltrEvaluation("(10 + 20))")
        with self.assertRaises(ValueError):
            ltrEvaluation(")10 + 20(")

    def test_ltr_eval_basic_ops(self):
        self.assertEqual(30, ltrEvaluation("10 + 20"))
        self.assertEqual(10, ltrEvaluation("20 - 10"))
        self.assertEqual(200, ltrEvaluation("10 * 20"))
        self.assertEqual(2.5, ltrEvaluation("5 / 2"))
        self.assertEqual(5.0, ltrEvaluation("10 / 2"))