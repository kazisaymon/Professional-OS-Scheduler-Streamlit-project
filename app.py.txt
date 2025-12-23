import streamlit as st
import pandas as pd
import plotly.express as px
from scheduler import fcfs, sjf, priority_scheduling

st.set_page_config(page_title="OS Scheduler Simulator", layout="wide")
st.title("🖥️ OS Process Scheduling Simulator (Professional)")

st.sidebar.header("Add Processes")
num = st.sidebar.number_input("Number of Processes", 1, 10, 3)
algo = st.sidebar.selectbox("Select Algorithm", ["FCFS", "SJF", "Priority"])

processes = []
for i in range(num):
    name = st.sidebar.text_input(f"Process {i+1} Name", f"P{i+1}")
    arrival = st.sidebar.number_input(f"Arrival Time {i+1}", min_value=0, value=0)
    burst = st.sidebar.number_input(f"Burst Time {i+1}", min_value=1, value=1)
    priority = st.sidebar.number_input(f"Priority {i+1}", min_value=1, value=1) if algo=="Priority" else None
    process = {'name': name, 'arrival_time': arrival, 'burst_time': burst}
    if priority: process['priority'] = priority
    processes.append(process)

if st.button("Run Scheduling"):
    if algo == "FCFS":
        df = fcfs(processes)
    elif algo == "SJF":
        df = sjf(processes)
    elif algo == "Priority":
        df = priority_scheduling(processes)

    st.subheader("📋 Scheduling Table")
    st.dataframe(df)

    st.subheader("⏱️ Average Times")
    st.write(f"Average Waiting Time: {df['Waiting'].mean():.2f}")
    st.write(f"Average Turnaround Time: {df['Turnaround'].mean():.2f}")

    st.subheader("📊 Gantt Chart")
    fig = px.timeline(df, x_start="Start", x_end="Finish", y="Process", color="Process")
    fig.update_yaxes(autorange="reversed")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("💾 Download CSV")
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("Download CSV", data=csv, file_name="schedule.csv", mime="text/csv")
