import unittest
from main import run

class Tests(unittest.TestCase):
    def test_case_00(self):
        self.assertEqual(run([{'start_ms': 0, 'end_ms': 100}, {'start_ms': 80, 'end_ms': 150}]), {'segments': 2, 'covered_ms': 150, 'gap_ms': 0, 'overlap_ms': 20, 'duration_ms': 150})
    def test_case_01(self):
        self.assertEqual(run([]), {'segments': 0, 'covered_ms': 0, 'gap_ms': 0, 'overlap_ms': 0, 'duration_ms': 0})
    def test_case_02(self):
        self.assertEqual(run([{'start_ms': 100, 'end_ms': 200}]), {'segments': 1, 'covered_ms': 100, 'gap_ms': 100, 'overlap_ms': 0, 'duration_ms': 200})
    def test_case_03(self):
        self.assertEqual(run([{'start_ms': 0, 'end_ms': 100}, {'start_ms': 10, 'end_ms': 20}]), {'segments': 2, 'covered_ms': 100, 'gap_ms': 0, 'overlap_ms': 10, 'duration_ms': 100})
    def test_invalid_00(self):
        with self.assertRaises(ValueError):
            run([{'start_ms': 1, 'end_ms': 1}])
    def test_invalid_01(self):
        with self.assertRaises(ValueError):
            run([{'start_ms': True, 'end_ms': 2}])
    def test_invalid_02(self):
        with self.assertRaises(ValueError):
            run([{'start_ms': -1, 'end_ms': 3}])
