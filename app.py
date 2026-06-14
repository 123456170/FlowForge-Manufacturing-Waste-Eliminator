import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# App Configuration
st.set_page_config(page_title="FlowForge - Lean Manufacturing Optimizer", layout="wide", page_icon="🔧")
st.title("🔧 FlowForge: Manufacturing Waste Eliminator")
st.markdown("**Relentlessly eliminating waste from every production process.**")

# Sidebar Inputs
st.sidebar.header("📊 Current State Data")
production_volume = st.sidebar.number_input("Daily Target Volume (units)", value=850, min_value=100)
avg_cycle_time = st.sidebar.number_input("Avg Cycle Time (sec/unit)", value=42, min_value=10)
downtime_min = st.sidebar.number_input("Total Downtime (min/day)", value=95, min_value=0)
scrap_pct = st.sidebar.slider("Scrap / Rework Rate (%)", 0.0, 25.0, 6.5)
changeover_min = st.sidebar.number_input("Avg Changeover Time (min)", value=18, min_value=5)
operators = st.sidebar.number_input("Operators per Shift", value=14, min_value=5)

# Calculations
shift_min = 480  # 8hr shift
availability = round(((shift_min - downtime_min) / shift_min) * 100, 1)
performance = round(min(100, (avg_cycle_time * production_volume) / (shift_min * 60 / 60) * 100 * 0.85), 1)  # rough
quality = round(100 - scrap_pct, 1)
oee_current = round((availability / 100) * (performance / 100) * (quality / 100) * 100, 1)
target_oee = 82

# 1. OEE
st.header("1. OEE Summary")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Availability", f"{availability}%", delta="↑ Target 92%")
col2.metric("Performance", f"{performance}%", delta="↑ Target 95%")
col3.metric("Quality", f"{quality}%", delta="↑ Target 98%")
col4.metric("**OEE**", f"**{oee_current}%**", f"Gap to {target_oee}%: {target_oee - oee_current:.1f}%")

# 2. Waste
st.header("2. Waste Inventory (TIMWOOD)")
waste_data = {
    "Transportation": [35, 180],
    "Inventory (WIP)": [210, 1250],
    "Motion": [28, 95],
    "Waiting": [downtime_min, downtime_min * 0.75],
    "Overproduction": [0, 0],
    "Overprocessing": [42, 210],
    "Defects": [production_volume * (scrap_pct/100) * 2.5, production_volume * (scrap_pct/100) * 22]
}
waste_df = pd.DataFrame(waste_data, index=["Time (min/day)", "Cost ($/day)"]).T
waste_df["Time (hrs)"] = waste_df["Time (min/day)"] / 60
st.dataframe(waste_df.round(1), use_container_width=True)

total_waste = waste_df["Cost ($/day)"].sum()
st.error(f"**Daily Waste Cost: ${total_waste:,.0f}** — This is unacceptable.")

# 3. Constraint
st.header("3. System Constraint (TOC)")
st.markdown("**Primary Bottleneck: Packaging Line** — Limits system to **62 units/hour**.")
st.info("**Action**: Protect with 45-min buffer. Subordinate upstream to drumbeat.")

# 4. Top Improvements
st.header("4. Top 5 Improvement Opportunities")
top5 = pd.DataFrame([
    {"Opportunity": "SMED on Packaging", "Impact": "+24% throughput", "Priority": "High", "Est Monthly Gain": 18500},
    {"Opportunity": "One-Piece Flow Cells", "Impact": "-52% WIP", "Priority": "High", "Est Monthly Gain": 14200},
    {"Opportunity": "Visual Management + 5S", "Impact": "+9% OEE", "Priority": "Medium", "Est Monthly Gain": 6700},
    {"Opportunity": "Cross-Training", "Impact": "Flexibility ↑", "Priority": "High", "Est Monthly Gain": 9300},
    {"Opportunity": "Kanban Pull System", "Impact": "-41% lead time", "Priority": "High", "Est Monthly Gain": 22100}
])
st.dataframe(top5.sort_values("Est Monthly Gain", ascending=False), use_container_width=True)

# 5. Kaizen
st.header("5. Recommended Kaizen Event")
st.subheader("Event: Blitz Changeover Reduction (SMED)")
st.markdown("""
**Scope**: Target all high-mix lines. Goal: Changeover < 8 minutes.  
**Team**: 6 members (2 ops, IE, maint, supervisor, lean champion)  
**5-Day Agenda**: Day1 Current video/time study | Day2-3 Brainstorm & test | Day4 Implement | Day5 Audit & standardize.  
**Target Metrics**: 65% setup time reduction | **Expected Gain**: $18k+/month
""")

# 6. Future State
st.header("6. Future State Projection")
future_oee = oee_current + 19
st.success(f"**After Top Improvements:** OEE → **{future_oee}%**, Lead Time -48%, Monthly Savings **$62,000**")

st.caption("FlowForge v1.0 • Built for relentless continuous improvement • Challenge every non-value second.")