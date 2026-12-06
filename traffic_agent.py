import random
import time

class MultiLaneTrafficAgent:
    """
    A Utility-Based & Model-Based Intelligent AI Agent that automatically
    senses/detects the active number of lanes at an intersection before
    dynamically optimizing signal timings.
    """
    def __init__(self, w_density=2.5, w_wait=1.8, w_emergency=100.0):
        # Utility function weights
        self.w_density = w_density
        self.w_wait = w_wait
        self.w_emergency = w_emergency
        
        # Internal world model (initially empty until sensors scan the junction)
        self.lanes = {}
        self.total_vehicles_cleared = 0
        self.cycles_completed = 0

    def detect_intersection_topology(self, sensor_feed):
        """
        Perception Phase: Dynamically detects the number of lanes and their
        identifiers from incoming sensor/camera feeds before solving.
        """
        print("[PERCEPTION] Scanning intersection sensors for active lanes...")
        time.sleep(0.6)
        detected_names = list(sensor_feed.keys())
        
        for lane in detected_names:
            self.lanes[lane] = {
                "vehicles": sensor_feed[lane]["vehicles"],
                "wait_time": 0,
                "emergency": sensor_feed[lane]["emergency"],
                "signal": "RED"
            }
            
        print(f"[SENSOR DISCOVERY] Auto-detected {len(self.lanes)} active lanes: {', '.join(self.lanes.keys())}")
        print("[MODEL INITIALIZED] Internal state constructed. Starting optimization loop...\n")
        time.sleep(0.6)

    def sense_environment(self):
        """Updates real-time vehicle arrivals, waiting times, and emergency triggers."""
        for lane in self.lanes:
            # Random incoming vehicle arrivals
            new_arrivals = random.randint(1, 5)
            self.lanes[lane]["vehicles"] += new_arrivals
            
            # Increment wait time for red lanes
            if self.lanes[lane]["signal"] == "RED":
                self.lanes[lane]["wait_time"] += 5
                
            # Occasional emergency vehicle detection
            if not self.lanes[lane]["emergency"] and random.random() < 0.08:
                self.lanes[lane]["emergency"] = True

    def calculate_utility(self, lane_data):
        """
        Utility Function:
        U(L) = w1 * Density + w2 * WaitTime + w3 * Emergency
        """
        emergency_val = 1 if lane_data["emergency"] else 0
        return (
            self.w_density * lane_data["vehicles"]
            + self.w_wait * lane_data["wait_time"]
            + self.w_emergency * emergency_val
        )

    def think_decide_signal(self):
        """Evaluates utility across all auto-detected lanes and selects the optimal lane."""
        utilities = {
            lane: self.calculate_utility(data)
            for lane, data in self.lanes.items()
        }
        best_lane = max(utilities, key=utilities.get)
        
        # Calculate dynamic green-light duration (between 5s and 20s)
        vehicle_count = self.lanes[best_lane]["vehicles"]
        green_duration = max(5, min(20, int(vehicle_count * 1.2)))
        
        return best_lane, green_duration, utilities

    def act_execute_signal(self, chosen_lane, duration):
        """Switches signals, clears traffic from the chosen lane, and resets timers."""
        for lane in self.lanes:
            self.lanes[lane]["signal"] = "GREEN" if lane == chosen_lane else "RED"

        # Discharge vehicles based on green duration
        capacity = int(duration * 1.1)
        cleared = min(self.lanes[chosen_lane]["vehicles"], capacity)
        self.lanes[chosen_lane]["vehicles"] -= cleared
        self.total_vehicles_cleared += cleared
        
        # Reset wait time and emergency flag for the served lane
        self.lanes[chosen_lane]["wait_time"] = 0
        self.lanes[chosen_lane]["emergency"] = False
        self.cycles_completed += 1

    def run_simulation(self, sensor_feed, max_cycles=8):
        """Main Agent Execution Pipeline: Detect Topology -> Sense -> Think -> Act."""
        self.detect_intersection_topology(sensor_feed)

        for cycle in range(1, max_cycles + 1):
            print(f"=== CYCLE {cycle} (Active Lanes: {len(self.lanes)}) ===")
            if cycle > 1:
                self.sense_environment()

            chosen_lane, duration, utilities = self.think_decide_signal()

            for lane, data in self.lanes.items():
                em_tag = " [EMERGENCY!]" if data["emergency"] else ""
                print(
                    f"  - {lane:<12} | Vehicles: {data['vehicles']:<2} | "
                    f"Wait: {data['wait_time']:<2}s | Utility: {utilities[lane]:6.1f}{em_tag}"
                )

            print(f"[DECISION] Granting GREEN signal to '{chosen_lane}' for {duration}s")
            self.act_execute_signal(chosen_lane, duration)
            print(f"[STATUS] Total Vehicles Cleared So Far: {self.total_vehicles_cleared}\n")
            time.sleep(0.8)


if __name__ == "__main__":
    # Simulate a dynamic multi-lane intersection feed (e.g., 6 lanes)
    # You can add or remove lanes here; the agent auto-detects the count at runtime.
    simulated_camera_feed = {
        "North-Main": {"vehicles": random.randint(4, 14), "emergency": False},
        "North-Left": {"vehicles": random.randint(2, 10), "emergency": False},
        "South-Main": {"vehicles": random.randint(4, 15), "emergency": False},
        "East-Main":  {"vehicles": random.randint(3, 12), "emergency": True},
        "West-Main":  {"vehicles": random.randint(5, 16), "emergency": False},
        "West-Right": {"vehicles": random.randint(1, 8),  "emergency": False}
    }

    agent = MultiLaneTrafficAgent()
    agent.run_simulation(sensor_feed=simulated_camera_feed, max_cycles=6)
