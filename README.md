
CPU Scheduling Simulator built for OPERATING SYSTEMS (Fall 2026) — Valley View University.

## Module Ownership
- Member 1 ([Member 1 Name], [Index]): Module 1 (src/module1_fcfs_sjf.py — FCFS, SJF, SRTF), Input Loader & Data Models (src/loader.py), Test Datasets (data/), and tests/test_module1.py.
- Member 2 ([Awuah Janet Ansabea], [225IT02000149]): Module 2 (src/module2_rr_prio.py — Round Robin, Priority with Aging), Comparison Table (src/comparator.py), README.md, and tests/test_module2.py.
- Member 3 ([Member 3 Name], [Index]): Module 3 (src/module3_mlfq.py — MLFQ, Context-Switch Cost), Interactive Visual GUI (src/gui.py), and tests/test_module3.py.
Use code with caution.
## Installation
py -m pip install -r requirements.txt

## How to Run the Simulator
Run from the repository root directory:
py -m src.gui
Use the top control bar to load any .json or .csv file from data/, adjust Quantum, Aging, or Context Switch overhead live, and click Run / Update.

## How to Run Unit Tests
py -m unittest discover -s tests -v