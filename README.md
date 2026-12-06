# Dynamic Multi-Lane Smart Traffic Signal AI Agent

A software-based **Utility-Based & Model-Based Intelligent AI Agent** developed in Python that **automatically detects the number of active lanes** at an intersection from incoming sensor feeds before dynamically optimizing traffic signal timings.

🌐 **Live Interactive Web App:** [https://smart-traffic-ai-agent.streamlit.app/](https://smart-traffic-ai-agent.streamlit.app/)


## Key Features
- **Autonomous Topology Discovery (Perception):** Scans incoming sensor/camera feeds at startup to auto-detect the exact number of lanes ($N$ lanes) without hardcoded junction layouts.
- **Utility-Based Decision Making:** Calculates real-time priority scores across all detected lanes using:
  $$U(L) = w_1 \cdot \text{Density} + w_2 \cdot \text{WaitTime} + w_3 \cdot \text{Emergency}$$
- **Starvation Prevention & Emergency Preemption:** Continuously tracks waiting times for red lanes and immediately prioritizes lanes with emergency vehicles.
- **Dual Execution Modes:** Includes both a Command-Line Interface (`traffic_agent.py`) and an interactive `tkinter` GUI (`traffic_gui_agent.py`) with dynamic lane card rendering.

## Project Structure
- `traffic_agent.py` — CLI simulation demonstrating automatic multi-lane discovery and Sense–Think–Act cycles.
- `traffic_gui_agent.py` — Interactive desktop GUI that dynamically adapts its layout to any number of detected lanes (3, 4, 6, 8, or custom).
- `Project_Report.docx` — Complete project report covering Problem Formulation, PEAS Architecture, and Mathematical Modeling.
- `README.md` — Setup and usage documentation.

## How to Run
No third-party packages are required (uses Python's built-in `random`, `time`, and `tkinter` libraries):

```bash
# Run the CLI simulation
python traffic_agent.py

# Run the Interactive Multi-Lane GUI
python traffic_gui_agent.py
```

## 📸 Output Screenshots & Results

### 1. Command-Line Interface (CLI) Simulation
The agent first scans incoming sensor feeds to automatically detect the active number of intersection lanes before running the Sense–Think–Act utility optimization loop.
![CLI Output](screenshots/1_cli_output.png)

### 2. Multi-Lane Dynamic Signal Optimization (GUI)
The desktop interface dynamically generates signal cards for the detected lanes, calculates real-time utility scores based on vehicle density and waiting time, and allocates green-light durations fairly to prevent starvation.
![GUI Multi-Lane Overview](screenshots/2_gui_multilane.png)
![GUI Cycle 1](screenshots/3_gui_multilane_cycle1.png)
![GUI Cycle 2](screenshots/4_gui_multilane_cycle2.png)
![GUI Cycle 3](screenshots/5_gui_multilane_cycle3.png)

### 3. Emergency Vehicle Priority Override
When an ambulance or emergency vehicle is detected in any lane, the utility score spikes immediately, overriding normal cycles to grant an instant green signal.
![GUI Emergency Overview](screenshots/6_gui_emergency.png)
![GUI Emergency Cycle 1](screenshots/7_gui_emergency_cycle1.png)
![GUI Emergency Cycle 2](screenshots/8_gui_emergency_cycle2.png)
![GUI Emergency Cycle 3](screenshots/9_gui_emergency_cycle3.png)

