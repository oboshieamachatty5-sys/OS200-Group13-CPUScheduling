"""
Owner: Member 3 (Name: [Member 3 Full Name], Index: [Member 3 Index])
Main Project Task: Interactive Visual GUI + Live Parameter Controls + Gantt Chart Rendering
"""
import sys
from pathlib import Path

PROJECT_ROOT = Path(file).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from src.loader import load_processes
from src.comparator import run_all_algorithms, format_comparison_table

class SchedulerApp:
    def init(self, root: tk.Tk):
        self.root = root
        self.root.title("OS200 CPU Scheduling Simulator - Group NN")
        self.root.geometry("1150x780")

        self.root.lift()
        self.root.attributes("-topmost", True)
        self.root.after_idle(self.root.attributes, "-topmost", False)
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

        default_data = str(PROJECT_ROOT / "data" / "test_standard.json")
        self.file_path = tk.StringVar(value=default_data)
        self.quantum_var = tk.IntVar(value=2)
        self.aging_var = tk.IntVar(value=3)
        self.cs_var = tk.IntVar(value=0)

        self._build_ui()
        self.run_simulation()

    def _on_close(self):
        plt.close("all")
        self.root.destroy()