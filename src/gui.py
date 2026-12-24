"""
Owner: Member 3 (Name: Amanor Charlotte, Index: [225IT02000293])
Main Project Task: Interactive Visual GUI + Live Parameter Controls + Gantt Chart Rendering
"""

import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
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

    def _build_ui(self):
        ctrl = ttk.Frame(self.root, padding=10)
        ctrl.pack(fill=tk.X)

        ttk.Label(ctrl, text="Input File:").pack(side=tk.LEFT)
        ttk.Entry(ctrl, textvariable=self.file_path, width=38).pack(side=tk.LEFT, padx=5)
        ttk.Button(ctrl, text="Browse", command=self.browse_file).pack(side=tk.LEFT, padx=5)

        ttk.Label(ctrl, text="Quantum:").pack(side=tk.LEFT, padx=(15, 2))
        ttk.Spinbox(ctrl, from_=1, to=20, textvariable=self.quantum_var, width=5).pack(side=tk.LEFT)

        ttk.Label(ctrl, text="Aging:").pack(side=tk.LEFT, padx=(10, 2))
        ttk.Spinbox(ctrl, from_=1, to=20, textvariable=self.aging_var, width=5).pack(side=tk.LEFT)

        ttk.Label(ctrl, text="Context Switch:").pack(side=tk.LEFT, padx=(10, 2))
        ttk.Spinbox(ctrl, from_=0, to=10, textvariable=self.cs_var, width=5).pack(side=tk.LEFT)

        ttk.Button(ctrl, text="Run / Update", command=self.run_simulation).pack(side=tk.LEFT, padx=15)

        table_frame = ttk.LabelFrame(self.root, text="Metrics Comparison Table", padding=8)
        table_frame.pack(fill=tk.X, padx=10, pady=5)

        self.table_text = tk.Text(table_frame, height=9, font=("Courier New", 10))
        self.table_text.pack(fill=tk.X)

        chart_frame = ttk.LabelFrame(self.root, text="Step-by-Step Gantt Charts", padding=8)
        chart_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.fig, self.ax = plt.subplots(figsize=(10, 4.5))
        self.canvas = FigureCanvasTkAgg(self.fig, master=chart_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def browse_file(self):
        selected = filedialog.askopenfilename(
            initialdir=str(PROJECT_ROOT / "data"),
            filetypes=[("JSON/CSV Files", "*.json *.csv")],
        )
        if selected:
            self.file_path.set(selected)
            self.run_simulation()

    def run_simulation(self):
        try:
            processes = load_processes(self.file_path.get())
            results = run_all_algorithms(
                processes,
                quantum=self.quantum_var.get(),
                aging_interval=self.aging_var.get(),
                context_switch=self.cs_var.get(),
            )
        except Exception as e:
            messagebox.showerror("Simulation Error", str(e))
            return

        self.table_text.delete("1.0", tk.END)
        self.table_text.insert(tk.END, format_comparison_table(results))

        self.ax.clear()
        colors = plt.cm.tab10.colors
        pid_colors = {}

        for row_idx, res in enumerate(reversed(results)):
            for label, start, end in res.gantt:
                if label == "IDLE":
                    color = "#e0e0e0"
                elif label == "CS":
                    color = "#ff6b6b"
                else:
                    if label not in pid_colors:
                        pid_colors[label] = colors[len(pid_colors) % len(colors)]
                    color = pid_colors[label]
                    self.ax.barh(row_idx, end - start, left=start, height=0.55, color=color, edgecolor="black")
                if end - start >= 1:
                    self.ax.text(
                        (start + end) / 2,
                        row_idx,
                        label,
                        ha="center",
                        va="center",
                        fontsize=8,
                        fontweight="bold",
                    )

        self.ax.set_yticks(range(len(results)))
        self.ax.set_yticklabels([r.algorithm for r in reversed(results)], fontsize=9)
        self.ax.set_xlabel("Time Units")
        self.ax.set_title("CPU Scheduling Timeline Comparison")
        self.ax.grid(axis="x", linestyle="--", alpha=0.5)
        self.fig.tight_layout()
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = SchedulerApp(root)
    root.mainloop()