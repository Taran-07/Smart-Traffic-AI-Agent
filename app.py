import random
import streamlit as st

st.set_page_config(
    page_title="Smart Multi-Lane Traffic AI Agent",
    page_icon="🚦",
    layout="wide",
)

# --- Weights for Utility Function: U(L) = w1*Density + w2*WaitTime + w3*Emergency ---
W_DENSITY = 2.0
W_WAIT = 1.5
W_EMERGENCY = 100.0

ALL_POSSIBLE_LANES = [
    "North Main",
    "South Main",
    "East Main",
    "West Main",
    "North-East Turn",
    "South-West Turn",
    "East-South Turn",
    "West-North Turn",
]


def initialize_environment(num_lanes=None):
    """Perception Phase: Automatically senses active lanes from incoming sensor feed."""
    if num_lanes is None:
        num_lanes = random.choice([4, 5, 6, 8])

    detected_lanes = ALL_POSSIBLE_LANES[:num_lanes]
    state = {}
    for lane in detected_lanes:
        state[lane] = {
            "vehicles": random.randint(3, 22),
            "wait_time": random.randint(0, 25),
            "emergency": False,
            "signal": "RED",
            "utility": 0.0,
        }
    return state


def evaluate_utilities(state):
    """Thinking Phase: Computes real-time utility score for each detected lane."""
    for lane, data in state.items():
        emerg_val = 1 if data["emergency"] else 0
        score = (
            (W_DENSITY * data["vehicles"])
            + (W_WAIT * data["wait_time"])
            + (W_EMERGENCY * emerg_val)
        )
        data["utility"] = round(score, 1)


def run_decision_cycle(state):
    """Sense-Think-Act Cycle: Picks highest utility lane and updates traffic state."""
    evaluate_utilities(state)

    # Select lane with highest utility score
    best_lane = max(state.keys(), key=lambda l: state[l]["utility"])
    best_data = state[best_lane]

    # Dynamic green light duration (10s to 45s based on vehicle density)
    green_duration = min(45, max(10, int(best_data["vehicles"] * 1.8)))
    if best_data["emergency"]:
        green_duration = max(green_duration, 25)

    # Act: Update signals and simulate traffic flow
    for lane, data in state.items():
        if lane == best_lane:
            data["signal"] = "GREEN"
            cleared = min(data["vehicles"], random.randint(8, 15))
            data["vehicles"] = max(0, data["vehicles"] - cleared)
            data["wait_time"] = 0
            data["emergency"] = False
        else:
            data["signal"] = "RED"
            data["wait_time"] += green_duration
            data["vehicles"] += random.randint(1, 5)

    evaluate_utilities(state)
    return best_lane, green_duration


# --- Session State Setup ---
if "lanes_state" not in st.session_state:
    st.session_state.lanes_state = initialize_environment()
    st.session_state.cycle = 0
    st.session_state.last_action = (
        "Autonomous Sensor Scan Complete. Ready to optimize."
    )

# --- Header & Controls ---
st.title("🚦 Autonomous Multi-Lane Smart Traffic Signal AI Agent")
st.markdown(
    "**Architecture:** Hybrid Model-Based & Utility-Based Agent | "
    "**Utility Formula:** $U(L) = 2.0 \\cdot \\text{Density} + 1.5 \\cdot \\text{WaitTime} + 100.0 \\cdot \\text{Emergency}$"
)

with st.sidebar:
    st.header("📡 Sensor & Topology Controls")
    scan_mode = st.selectbox(
        "Intersection Sensor Scan Mode",
        ["Auto-Detect (Random N Lanes)", "4 Lanes", "6 Lanes", "8 Lanes"],
    )

    if st.button("🔍 Re-Scan Intersection Topology", use_container_width=True):
        count = None if "Auto-Detect" in scan_mode else int(scan_mode.split()[0])
        st.session_state.lanes_state = initialize_environment(count)
        st.session_state.cycle = 0
        st.session_state.last_action = (
            f"Detected {len(st.session_state.lanes_state)} active lanes."
        )
        st.rerun()

    st.divider()
    st.subheader("🚑 Emergency Preemption")
    target_lane = st.selectbox(
        "Select Lane for Ambulance", list(st.session_state.lanes_state.keys())
    )
    if st.button("🚨 Trigger Emergency Vehicle", use_container_width=True):
        st.session_state.lanes_state[target_lane]["emergency"] = True
        evaluate_utilities(st.session_state.lanes_state)
        st.session_state.last_action = (
            f"EMERGENCY ALERT triggered in {target_lane}!"
        )
        st.rerun()

# --- Action Bar ---
col_btn, col_status = st.columns([1, 3])
with col_btn:
    if st.button(
        "▶️ Run Next AI Decision Cycle",
        type="primary",
        use_container_width=True,
    ):
        chosen_lane, duration = run_decision_cycle(st.session_state.lanes_state)
        st.session_state.cycle += 1
        st.session_state.last_action = (
            f"**Cycle {st.session_state.cycle}:** Allocated **GREEN ({duration}s)** to "
            f"**{chosen_lane}** (Highest Utility Score)."
        )

with col_status:
    st.info(
        f"**Active Lanes Detected:** {len(st.session_state.lanes_state)} | "
        f"**Status:** {st.session_state.last_action}"
    )

st.divider()

# --- Dynamic Multi-Lane Cards ---
lanes = list(st.session_state.lanes_state.items())
cols_per_row = 4
for i in range(0, len(lanes), cols_per_row):
    row_cols = st.columns(cols_per_row)
    for col, (lane_name, data) in zip(row_cols, lanes[i : i + cols_per_row]):
        with col:
            is_green = data["signal"] == "GREEN"
            badge = "🟢 GREEN" if is_green else "🔴 RED"
            emerg_tag = " 🚑 **EMERGENCY**" if data["emergency"] else ""

            with st.container(border=True):
                st.subheader(f"{lane_name}")
                st.markdown(f"**Signal:** {badge}{emerg_tag}")
                st.metric("Utility Score U(L)", f"{data['utility']}")
                st.write(f"🚗 **Vehicles Waiting:** {data['vehicles']}")
                st.write(f"⏱️ **Wait Time:** {data['wait_time']}s")

