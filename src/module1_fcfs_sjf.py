"""
Owner: Member 1 (Name: [Adjei Rachael Maku, Index: [225IT02000121+])
Module 1: FCFS, Non-Preemptive SJF, and Preemptive SRTF
"""
import copy
from typing import List, Tuple
from src.loader import Process, SimulationResult

def finalize_metrics(algorithm: str, gantt: List[Tuple[str, int, int]], processes: List[Process]) -> SimulationResult:
    n = len(processes)
    total_time = gantt[-1][2] if gantt else 0
    busy_time = sum(end - start for label, start, end in gantt if label not in ("IDLE", "CS"))

    for p in processes:
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
        p.response_time = p.start_time - p.arrival_time

    metrics = {
        "avg_waiting": round(sum(p.waiting_time for p in processes) / n, 2),
        "avg_turnaround": round(sum(p.turnaround_time for p in processes) / n, 2),
        "avg_response": round(sum(p.response_time for p in processes) / n, 2),
        "cpu_utilization": round((busy_time / total_time * 100) if total_time > 0 else 0.0, 2),
        "total_time": total_time,
    }
    return SimulationResult(algorithm=algorithm, gantt=gantt, processes=processes, metrics=metrics)

def merge_gantt(raw: List[Tuple[str, int, int]]) -> List[Tuple[str, int, int]]:
    if not raw:
        return []
    merged = [raw[0]]
    for label, start, end in raw[1:]:
        prev_label, prev_start, prev_end = merged[-1]
        if label == prev_label and start == prev_end:
            merged[-1] = (prev_label, prev_start, end)
        else:
            merged.append((label, start, end))
    return merged

def run_fcfs(input_processes: List[Process]) -> SimulationResult:
    procs = copy.deepcopy(input_processes)
    procs.sort(key=lambda p: (p.arrival_time, p.pid))
    gantt: List[Tuple[str, int, int]] = []
    time = 0

    for p in procs:
        if time < p.arrival_time:
            gantt.append(("IDLE", time, p.arrival_time))
            time = p.arrival_time
        p.start_time = time
        time += p.burst_time
        p.completion_time = time
        p.remaining_time = 0
        gantt.append((p.pid, p.start_time, p.completion_time))

    return finalize_metrics("FCFS", gantt, procs)

def run_sjf(input_processes: List[Process]) -> SimulationResult:
    procs = copy.deepcopy(input_processes)
    n = len(procs)
    completed = 0
    time = 0
    gantt: List[Tuple[str, int, int]] = []

    while completed < n:
        ready = [p for p in procs if p.arrival_time <= time and p.remaining_time > 0]
        if not ready:
            next_arrival = min(p.arrival_time for p in procs if p.remaining_time > 0)
            gantt.append(("IDLE", time, next_arrival))
            time = next_arrival
            continue

        current = min(ready, key=lambda p: (p.burst_time, p.arrival_time, p.pid))
        current.start_time = time
        time += current.burst_time
        current.completion_time = time
        current.remaining_time = 0
        completed += 1
        gantt.append((current.pid, current.start_time, current.completion_time))

    return finalize_metrics("SJF (Non-Preemptive)", gantt, procs) 

def run_srtf(input_processes: List[Process]) -> SimulationResult:
    procs = copy.deepcopy(input_processes)
    n = len(procs)
    completed = 0
    time = 0
    raw_gantt: List[Tuple[str, int, int]] = []

    while completed < n:
        ready = [p for p in procs if p.arrival_time <= time and p.remaining_time > 0]
        if not ready:
            raw_gantt.append(("IDLE", time, time + 1))
            time += 1
            continue

        current = min(ready, key=lambda p: (p.remaining_time, p.arrival_time, p.pid))
        if current.start_time == -1:
            current.start_time = time

        current.remaining_time -= 1
        raw_gantt.append((current.pid, time, time + 1))
        time += 1

        if current.remaining_time == 0:
            current.completion_time = time
            completed += 1

    return finalize_metrics("SRTF (Preemptive)", merge_gantt(raw_gantt), procs)       