"""
Module 3: Multilevel Feedback Queue (MLFQ) and Context-Switch Cost
"""
import copy
from collections import deque
from typing import List, Tuple, Optional
from src.loader import Process, SimulationResult
from src.module1_fcfs_sjf import finalize_metrics, merge_gantt

def run_mlfq(
    input_processes: List[Process],
    q0_quantum: int = 2,
    q1_quantum: int = 4,
    context_switch: int = 0,
    boost_interval: int = 20,
) -> SimulationResult:
    """
    3-Level Feedback Queue:
      - Q0: Round Robin (quantum = q0_quantum)
      - Q1: Round Robin (quantum = q1_quantum)
      - Q2: FCFS
    Adds context_switch overhead ticks whenever switching between distinct processes.
    """
    procs = copy.deepcopy(input_processes)
    procs.sort(key=lambda p: (p.arrival_time, p.pid))
    n = len(procs)

    q0, q1, q2 = deque(), deque(), deque()
    quantum_used = {p.pid: 0 for p in procs}
    raw_gantt: List[Tuple[str, int, int]] = []

    time = 0
    idx = 0
    completed = 0
    last_pid: Optional[str] = None