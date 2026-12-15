import streamlit as st

st.title("My App")

st.write("Welcome to the dashboard.")
st.write("System status is normal.")

# DataFrame / table without pandas
data = {
    "Device": ["Router", "Sensor A", "Camera 1", "Smart Plug"],
    "Status": ["Online", "Online", "Offline", "Online"],
    "Latency (ms)": [12, 24, 95, 18],
    "Flagged": [False, False, True, False],
}

st.dataframe(data)

# Flagged metric and status message
flagged_count = sum(data["Flagged"])
st.metric("Flagged rows", flagged_count)

if flagged_count == 0:
    st.success("All systems normal — no rows flagged.")
else:
    st.warning(f"{flagged_count} row(s) flagged for review.")