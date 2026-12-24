"""
Owner: Member 2 (Name: [Awuah Janet Ansabea], Index: [225IT02000149])
Main Project Task: Runs all scheduling algorithms on the same input and formats the comparison table.
"""
from typing import List
from src.loader import Process, SimulationResult
from src.module1_fcfs_sjf import run_fcfs, run_sjf, run_srtf
from src.module2_rr_prio import run_round_robin, run_priority_aging
from src.module3_mlfq import run_mlfq

def run_all_algorithms(
    processes: List[Process],
    quantum: int = 2,
    aging_interval: int = 3,
    context_switch: int = 0,
) -> List[SimulationResult]:
    return [
        run_fcfs(processes),
        run_sjf(processes),
        run_srtf(processes),
        run_round_robin(processes, quantum=quantum),
        run_priority_aging(processes, aging_interval=aging_interval),
        run_mlfq(processes, q0_quantum=quantum, q1_quantum=quantum * 2, context_switch=context_switch),
    ]

def format_comparison_table(results: List[SimulationResult]) -> str:
    header = f"{'Algorithm':<30} | {'Avg Wait':>9} | {'Avg Turnaround':>14} | {'Avg Resp':>9} | {'CPU Util':>9}"
    sep = "-" * len(header)
    lines = [sep, header, sep]
    for r in results:
        m = r.metrics
        lines.append(
            f"{r.algorithm:<30} | {m['avg_waiting']:>9.2f} | {m['avg_turnaround']:>14.2f} | "
            f"{m['avg_response']:>9.2f} | {m['cpu_utilization']:>8.2f}%"
        )
    lines.append(sep)
    return "\n".join(lines)
    