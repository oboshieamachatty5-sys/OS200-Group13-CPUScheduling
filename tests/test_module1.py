"""
Owner: Member 1 (Name: [Member 1 Full Name], Index: [Member 1 Index])
Unit test verifying FCFS and SJF against hand-worked class values.
"""
import unittest
from src.loader import Process
from src.module1_fcfs_sjf import run_fcfs, run_sjf

class TestModule1(unittest.TestCase):
    def setUp(self):
        self.sample = [
            Process("P1", 0, 6),
            Process("P2", 1, 4),
            Process("P3", 2, 2),
        ]

    def test_fcfs_hand_worked(self):
        res = run_fcfs(self.sample)
        self.assertEqual(res.metrics["avg_waiting"], 4.33)
        self.assertEqual(res.metrics["avg_turnaround"], 8.33)

    def test_sjf_hand_worked(self):
        res = run_sjf(self.sample)
        self.assertEqual(res.metrics["avg_waiting"], 3.67)

if name == "main":
    unittest.main()