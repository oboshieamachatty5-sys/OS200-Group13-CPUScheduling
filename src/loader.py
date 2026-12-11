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