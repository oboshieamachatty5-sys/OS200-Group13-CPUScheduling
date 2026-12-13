"""
Owner: Member 1 (Name: [Adjei Rachael Maku], Index: [225IT02000121])
Main Project Task: Shared Data Models & Input File Loader (supports .json and .csv)
"""
import csv
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Tuple, Dict

@dataclass
class Process:
    pid: str
    arrival_time: int
    burst_time: int
    priority: int = 1
    remaining_time: int = field(init=False)
    start_time: int = -1
    completion_time: int = 0
    waiting_time: int = 0
    turnaround_time: int = 0
    response_time: int = 0

    def post_init(self):
        self.remaining_time = self.burst_time


@dataclass
class SimulationResult:
    algorithm: str
    gantt: List[Tuple[str, int, int]]
    processes: List[Process]
    metrics: Dict[str, float]
    
def load_processes(file_path: str) -> List[Process]:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    ext = path.suffix.lower()
    processes: List[Process] = []

    if ext == ".json":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        for item in data:
            processes.append(
                Process(
                    pid=str(item["pid"]).strip(),
                    arrival_time=int(item["arrival_time"]),
                    burst_time=int(item["burst_time"]),
                    priority=int(item.get("priority", 1)),
                )
            )
    elif ext == ".csv":
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                processes.append(
                    Process(
                        pid=str(row["pid"]).strip(),
                        arrival_time=int(row["arrival_time"]),
                        burst_time=int(row["burst_time"]),
                        priority=int(row.get("priority", 1)),
                    )
                )
    else:
        raise ValueError("Unsupported file format. Please select a .json or .csv file.")

    if not processes:
        raise ValueError("The selected input file contains no processes.")

    for p in processes:
        if p.arrival_time < 0 or p.burst_time <= 0:
            raise ValueError(f"Invalid arrival/burst values for process {p.pid}.")

    return sorted(processes, key=lambda p: (p.arrival_time, p.pid))    