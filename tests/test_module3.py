"""
Owner: Member 3 (Name: [Member 3 Full Name], Index: [Member 3 Index])
Unit test verifying MLFQ and context-switch overhead math.
"""
import unittest
from src.loader import Process
from src.module3_mlfq import run_mlfq

class TestModule3(unittest.TestCase):
    def test_mlfq_with_context_switch(self):
        procs = [
            Process("P1", 0, 3),
            Process("P2", 0, 2),
        ]
        res = run_mlfq(procs, q0_quantum=2, q1_quantum=4, context_switch=1)
        self.assertEqual(res.metrics["total_time"], 7)

if __name__ == "__main__":
    unittest.main()

    def test_mlfq_without_context_switch(self):
        procs = [
            Process("P1", 0, 5),
            Process("P2", 0, 2),
        ]
        res = run_mlfq(procs, q0_quantum=2, q1_quantum=4, context_switch=0)
        self.assertEqual(res.metrics["avg_waiting"], 2.0)