import tkinter as tk
from tkinter import messagebox
import random

class DynamicMultiLaneTrafficGUI:
    """
    Interactive GUI for the Auto-Detecting Multi-Lane AI Traffic Signal Controller.
    First scans/detects the number of lanes from a simulated sensor input,
    then dynamically renders the intersection and runs the Utility AI Agent.
    """
    def __init__(self, root):
        self.root = root
        self.root.title("Auto-Detecting Multi-Lane Smart Traffic AI Agent")
        self.root.geometry("880x620")
        self.root.configure(bg="#1e1e2f")

        self.w_density = 2.5
        self.w_wait = 1.8
        self.w_emergency = 100.0

        self.lanes = {}
        self.lane_widgets = {}
        self.cycle_count = 0
        self.total_cleared = 0
        self.auto_running = False

        self.setup_header()
        self.setup_controls()
        self.setup_dashboard()

        # Automatically perform sensor lane detection on startup
        self.detect_lanes_from_sensors(lane_count=random.choice([4, 5, 6, 8]))

    def setup_header(self):
        header = tk.Frame(self.root, bg="#27293d", pady=12)
        header.pack(fill="x")

        tk.Label(
            header,
            text="Dynamic Multi-Lane Smart Traffic AI Agent",
            font=("Helvetica", 16, "bold"),
            fg="#ffffff",
            bg="#27293d"
        ).pack()

        self.status_banner = tk.Label(
            header,
            text="Status: Initializing Sensors...",
            font=("Helvetica", 11),
            fg="#00d2ff",
            bg="#27293d"
        )
        self.status_banner.pack(pady=(4, 0))

    def setup_controls(self):
        ctrl_frame = tk.Frame(self.root, bg="#1e1e2f", pady=10)
        ctrl_frame.pack(fill="x", padx=20)

        tk.Label(ctrl_frame, text="Simulate Sensor Feed:", fg="#cccccc", bg="#1e1e2f", font=("Helvetica", 10)).pack(side="left", padx=(0, 6))

        for count in [3, 4, 6, 8]:
            tk.Button(
                ctrl_frame,
                text=f"Detect {count} Lanes",
                bg="#3a3f5c",
                fg="white",
                relief="flat",
                padx=8,
                pady=4,
                command=lambda c=count: self.detect_lanes_from_sensors(c)
            ).pack(side="left", padx=3)

        tk.Button(
            ctrl_frame,
            text="Random Sensor Scan",
            bg="#6c5ce7",
            fg="white",
            relief="flat",
            padx=10,
            pady=4,
            command=lambda: self.detect_lanes_from_sensors(random.randint(3, 8))
        ).pack(side="left", padx=8)

        tk.Button(
            ctrl_frame,
            text="Step AI Cycle",
            bg="#00b894",
            fg="white",
            font=("Helvetica", 10, "bold"),
            relief="flat",
            padx=12,
            pady=4,
            command=self.run_single_cycle
        ).pack(side="right", padx=4)

        self.auto_btn = tk.Button(
            ctrl_frame,
            text="Start Auto-Run",
            bg="#0984e3",
            fg="white",
            font=("Helvetica", 10, "bold"),
            relief="flat",
            padx=12,
            pady=4,
            command=self.toggle_auto_run
        )
        self.auto_btn.pack(side="right", padx=4)

    def setup_dashboard(self):
        self.cards_container = tk.Frame(self.root, bg="#1e1e2f")
        self.cards_container.pack(fill="both", expand=True, padx=20, pady=10)

        footer = tk.Frame(self.root, bg="#27293d", pady=10)
        footer.pack(fill="x", side="bottom")

        self.metrics_label = tk.Label(
            footer,
            text="Cycles: 0  |  Detected Lanes: 0  |  Total Vehicles Cleared: 0",
            font=("Helvetica", 11, "bold"),
            fg="#ffeaa7",
            bg="#27293d"
        )
        self.metrics_label.pack()

    def detect_lanes_from_sensors(self, lane_count):
        """
        Step 1 (Perception): Auto-detects the active lanes from sensor input
        and dynamically builds the internal agent model & UI layout.
        """
        self.auto_running = False
        self.auto_btn.config(text="Start Auto-Run", bg="#0984e3")
        self.cycle_count = 0
        self.total_cleared = 0
        self.lanes.clear()
        self.lane_widgets.clear()

        for widget in self.cards_container.winfo_children():
            widget.destroy()

        # Generate incoming sensor stream for N lanes
        for i in range(1, lane_count + 1):
            lane_name = f"Lane {i}"
            self.lanes[lane_name] = {
                "vehicles": random.randint(3, 15),
                "wait_time": 0,
                "emergency": False,
                "signal": "RED",
                "utility": 0.0
            }

        self.status_banner.config(
            text=f"[SENSOR DISCOVERY] Auto-Detected {len(self.lanes)} Active Lanes — Ready to Optimize!"
        )
        self.build_dynamic_lane_cards()
        self.update_ui_display("Awaiting first AI decision cycle...")

    def build_dynamic_lane_cards(self):
        """Dynamically renders UI cards matching the exact number of detected lanes."""
        cols = 4 if len(self.lanes) > 4 else len(self.lanes)
        for idx, lane_name in enumerate(self.lanes):
            row = idx // cols
            col = idx % cols

            card = tk.Frame(self.cards_container, bg="#27293d", bd=2, relief="ridge", padx=12, pady=12)
            card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")
            self.cards_container.grid_columnconfigure(col, weight=1)

            title_lbl = tk.Label(card, text=lane_name, font=("Helvetica", 13, "bold"), fg="white", bg="#27293d")
            title_lbl.pack()

            light_lbl = tk.Label(card, text="RED", font=("Helvetica", 11, "bold"), fg="white", bg="#d63031", width=12, pady=4)
            light_lbl.pack(pady=6)

            info_lbl = tk.Label(card, text="", font=("Helvetica", 10), fg="#dfe6e9", bg="#27293d", justify="left")
            info_lbl.pack(pady=4)

            em_btn = tk.Button(
                card,
                text="Trigger Emergency",
                font=("Helvetica", 9),
                bg="#e17055",
                fg="white",
                relief="flat",
                command=lambda ln=lane_name: self.trigger_emergency(ln)
            )
            em_btn.pack(pady=(6, 0))

            self.lane_widgets[lane_name] = {
                "light": light_lbl,
                "info": info_lbl
            }

    def trigger_emergency(self, lane_name):
        self.lanes[lane_name]["emergency"] = True
        self.update_ui_display(f"Emergency vehicle detected on {lane_name}!")

    def calculate_utility(self, data):
        em = 1 if data["emergency"] else 0
        return (self.w_density * data["vehicles"]) + (self.w_wait * data["wait_time"]) + (self.w_emergency * em)

    def run_single_cycle(self):
        if not self.lanes:
            return

        # 1. Sense environment updates
        if self.cycle_count > 0:
            for lane in self.lanes:
                self.lanes[lane]["vehicles"] += random.randint(1, 4)
                if self.lanes[lane]["signal"] == "RED":
                    self.lanes[lane]["wait_time"] += 5

        # 2. Think: Compute utility across all detected lanes
        for lane, data in self.lanes.items():
            data["utility"] = self.calculate_utility(data)

        best_lane = max(self.lanes, key=lambda l: self.lanes[l]["utility"])
        green_time = max(5, min(20, int(self.lanes[best_lane]["vehicles"] * 1.2)))

        # 3. Act: Update signals & clear traffic
        for lane in self.lanes:
            self.lanes[lane]["signal"] = "GREEN" if lane == best_lane else "RED"

        cleared = min(self.lanes[best_lane]["vehicles"], int(green_time * 1.1))
        self.lanes[best_lane]["vehicles"] -= cleared
        self.lanes[best_lane]["wait_time"] = 0
        self.lanes[best_lane]["emergency"] = False

        self.total_cleared += cleared
        self.cycle_count += 1

        self.update_ui_display(
            f"Cycle {self.cycle_count}: GREEN assigned to {best_lane} ({green_time}s) | Cleared {cleared} vehicles"
        )

    def update_ui_display(self, banner_msg):
        self.status_banner.config(text=banner_msg)
        for lane, data in self.lanes.items():
            widgets = self.lane_widgets[lane]
            if data["signal"] == "GREEN":
                widgets["light"].config(text="GREEN", bg="#00b894")
            else:
                widgets["light"].config(text="RED", bg="#d63031")

            em_text = "YES (PRIORITY)" if data["emergency"] else "No"
            widgets["info"].config(
                text=(
                    f"Vehicles : {data['vehicles']}\n"
                    f"Wait Time: {data['wait_time']}s\n"
                    f"Emergency: {em_text}\n"
                    f"Utility  : {data['utility']:.1f}"
                )
            )

        self.metrics_label.config(
            text=f"Cycles: {self.cycle_count}  |  Auto-Detected Lanes: {len(self.lanes)}  |  Total Vehicles Cleared: {self.total_cleared}"
        )

    def toggle_auto_run(self):
        self.auto_running = not self.auto_running
        if self.auto_running:
            self.auto_btn.config(text="Stop Auto-Run", bg="#d63031")
            self.auto_loop()
        else:
            self.auto_btn.config(text="Start Auto-Run", bg="#0984e3")

    def auto_loop(self):
        if self.auto_running:
            self.run_single_cycle()
            self.root.after(1500, self.auto_loop)


if __name__ == "__main__":
    root = tk.Tk()
    app = DynamicMultiLaneTrafficGUI(root)
    root.mainloop()
