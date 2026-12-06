# Dynamic Multi-Lane Smart Traffic Signal AI Agent

A software-based **Utility-Based & Model-Based Intelligent AI Agent** developed in Python that **automatically detects the number of active lanes** at an intersection from incoming sensor feeds before dynamically optimizing traffic signal timings.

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
