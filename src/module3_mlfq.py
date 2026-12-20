"""
Owner: Member 3 (Name: Amanor Charlotte, Index: [225IT02000293])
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

    while completed < n:
        while idx < n and procs[idx].arrival_time <= time:
            q0.append(procs[idx])
            quantum_used[procs[idx].pid] = 0
            idx += 1

        if boost_interval > 0 and time > 0 and time % boost_interval == 0:
            while q1:
                p = q1.popleft()
                quantum_used[p.pid] = 0
                q0.append(p)
            while q2:
                p = q2.popleft()
                quantum_used[p.pid] = 0
                q0.append(p)

                if q0:
                    active_q, level, limit = q0, 0, q0_quantum
                elif q1:
                    active_q, level, limit = q1, 1, q1_quantum
                elif q2:
                    active_q, level, limit = q2, 2, float("inf")
                else:
                   raw_gantt.append(("IDLE", time, time + 1))
                   time += 1
                   last_pid = None
                continue

            current = active_q[0]

        if context_switch > 0 and last_pid is not None and last_pid != current.pid:
            for _ in range(context_switch):
                raw_gantt.append(("CS", time, time + 1))
                time += 1
                while idx < n and procs[idx].arrival_time <= time:
                    q0.append(procs[idx])
                    quantum_used[procs[idx].pid] = 0
                    idx += 1
            last_pid = current.pid
            continue

        if current.start_time == -1:
            current.start_time = time

        current.remaining_time -= 1
        quantum_used[current.pid] += 1
        raw_gantt.append((current.pid, time, time + 1))
        time += 1
        last_pid = current.pid

        if current.remaining_time == 0:
            active_q.popleft()
            current.completion_time = time
            completed += 1
        elif quantum_used[current.pid] >= limit:
            active_q.popleft()
            quantum_used[current.pid] = 0
            if level == 0:
                q1.append(current)
            else:
                q2.append(current)

    label = f"MLFQ (q={q0_quantum}/{q1_quantum}, cs={context_switch})"
    return finalize_metrics(label, merge_gantt(raw_gantt), procs)