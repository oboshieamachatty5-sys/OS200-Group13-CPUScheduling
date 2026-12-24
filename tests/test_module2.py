"""
Owner: Member 2 (Name: [Awuah Janet Ansabea], Index: [225IT02000149])
Unit test verifying Round Robin and Priority Aging against hand-worked class values.
"""
import unittest
from src.loader import Process
from src.module2_rr_prio import run_round_robin, run_priority_aging

class TestModule2(unittest.TestCase):
    def test_rr_quantum_2(self):
        procs = [
            Process("P1", 0, 4),
            Process("P2", 0, 3),
            Process("P3", 0, 1),
        ]
        res = run_round_robin(procs, quantum=2)
        self.assertEqual(res.metrics["avg_waiting"], 4.0)
        self.assertEqual(res.metrics["avg_turnaround"], 6.67)

if name == "main":
    unittest.main()


     def test_priority_aging_prevents_starvation(self):
        procs = [
            Process("P1", 0, 5, priority=1),
            Process("P2", 0, 2, priority=4),
        ]
        res = run_priority_aging(procs, aging_interval=1)
        self.assertEqual(res.metrics["total_time"], 7)
        