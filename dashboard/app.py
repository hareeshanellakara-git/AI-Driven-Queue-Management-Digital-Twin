import streamlit as st
import pandas as pd
import numpy as np
import os
import uuid
from datetime import datetime
import time
import joblib


# Queue Optimization Function

def optimize_queue(arrival_rate, service_rate, counters, cost_per_counter, revenue_per_customer, avg_wait_time):
    best_score = float("inf")
    best_counters = counters

    for c in range(1, 16):
        service_capacity = service_rate * c
        if service_capacity > 0:
            wait_time = (arrival_rate / service_capacity) * 5
        else:
            wait_time = 100

        utilization = arrival_rate / (service_capacity + 0.0001)
        cost = c * cost_per_counter
        revenue = arrival_rate * 60 * revenue_per_customer
        profit = revenue - cost
        score = wait_time * 2 + cost * 0.01 - profit * 0.001

        if score < best_score:
            best_score = score
            best_counters = c
            best_wait = wait_time
            best_util = utilization
            best_profit = profit

    return best_counters, best_wait, best_util, best_profit

# PAGE CONFIG 
st.set_page_config(
    page_title="AI-Driven Queue Management Digital Twin",
    page_icon="🚦",
    layout="wide"
)

DATA_FILE = "../queue_data.csv"
MODEL_PATH = "../ai_models/waiting_time_model.pkl"  # ✅ AI MODEL PATH FIXED

#LOAD AI MODEL
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
else:
    model = None

# INIT CSV
if not os.path.exists(DATA_FILE):
    df_init = pd.DataFrame(columns=["token", "entry_time", "service_time"])
    df_init.to_csv(DATA_FILE, index=False)

def load_data():
    return pd.read_csv(DATA_FILE)

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

def get_file_modified_time():
    return

query_params = st.query_params

if "checkin" in query_params:
    df = load_data() 
    token_number = str(uuid.uuid4())[:6].upper()
    entry_time = datetime.now()

    new_entry = pd.DataFrame([{
        "token": token_number,
        "entry_time": entry_time,
        "service_time": None
    }])

    df = pd.concat([df, new_entry], ignore_index=True)
    save_data(df)

    queue_length = df["service_time"].isna().sum()

    # ✅ AI Prediction for QR Mode
    if model is not None:
        input_data = np.array([[15, 5, 4, queue_length]])
        estimated_wait = round(model.predict(input_data)[0], 2)
    else:
        estimated_wait = queue_length * 5

    st.title("✅ Check-In Successful")
    st.subheader(f"Your Token Number: {token_number}")
    st.write(f"Estimated Wait Time: {estimated_wait} minutes")

    st.stop()

    


# HEADER


st.title("🚦 AI-Driven Queue Management Digital Twin")
st.caption("Real-Time Operations • AI Prediction • Optimization Engine")

st.divider()




mode = st.radio("Select Mode", ["Live Mode (QR Based)", "Simulation Mode"])


# SIDEBAR CONFIG


st.sidebar.header("🏢 Service Environment Setup")

business_type = st.sidebar.selectbox(
    "Select Service Type",
    ["Restaurant", "Bank", "Hospital", "Ticket Counter"]
)

# Multi-Service Selection
multi_services = st.sidebar.multiselect(
    "Select Multiple Services (Optional for Combined Queue)",
    ["Restaurant", "Bank", "Hospital", "Ticket Counter"],
    default=[business_type]
)
peak_mode = st.sidebar.checkbox("🔥 Simulate Peak Hour")

st.sidebar.divider()
st.sidebar.header("⚙️ Queue Parameters")

arrival_rate = st.sidebar.slider("Customers Arriving per Minute", 1, 60, 15)
service_rate = st.sidebar.slider("Service Rate per Counter", 1, 30, 5)
counters = st.sidebar.slider("Number of Counters", 1, 15, 4)
extra_counters = st.sidebar.slider("Add Extra Counters (Optimization Test)", 0, 10, 0)

total_counters = counters + extra_counters

if peak_mode:
    arrival_rate = int(arrival_rate * 1.5)
    st.sidebar.warning("Peak Mode Activated")

st.sidebar.divider()
st.sidebar.header("💰 Operational Cost Parameters")

cost_per_counter = st.sidebar.number_input(
    "Cost per Counter per Hour",
    min_value=0.0,
    value=500.0
)

revenue_per_customer = st.sidebar.number_input(
    "Revenue per Customer",
    min_value=0.0,
    value=200.0
)

st.divider()


# QUEUE CALCULATIONS (AI INTEGRATED)


if mode == "Live Mode (QR Based)":
    df = load_data()
    active_queue = df[df["service_time"].isna()]
    people_in_queue = len(active_queue)

    if model is not None:
        input_data = pd.DataFrame([{
    "Arrival_Rate": arrival_rate,
    "Service_Rate": service_rate,
    "Counters": total_counters,
    "Queue_Length": people_in_queue
}])
        avg_wait_time = round(model.predict(input_data)[0], 2)
    else:
        service_capacity = service_rate * total_counters
        if service_capacity > 0:
            avg_wait_time = round((people_in_queue / service_capacity) * 5, 2)
        else:
            avg_wait_time = 0

else:
    df = load_data()
    people_in_queue = arrival_rate * 5

    if model is not None:
        input_data = pd.DataFrame([{
    "Arrival_Rate": arrival_rate,
    "Service_Rate": service_rate,
    "Counters": total_counters,
    "Queue_Length": people_in_queue
}])
        avg_wait_time = round(model.predict(input_data)[0], 2)
    else:
        avg_wait_time = round(
            people_in_queue / (service_rate * total_counters + 1),
            2
        )


utilization = (arrival_rate / (service_rate * total_counters + 0.0001)) * 100
queue_growth = arrival_rate - (service_rate * total_counters)


# LIVE METRICS DISPLAY


st.subheader("📊 Queue Digital Twin")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Queue Length", people_in_queue)
col2.metric("Active Counters", total_counters)
col3.metric("Avg Wait Time (mins)", round(avg_wait_time, 2))
col4.metric("System Utilization (%)", f"{utilization:.1f}%")

st.divider()


st.subheader("📈 Queue Behavior Simulation")

time = np.arange(0, 60)
queue = np.maximum(0, time * queue_growth)

df_sim = pd.DataFrame({
    "Time (mins)": time,
    "Queue Length": queue
})

csv = df_sim.to_csv(index=False)
st.download_button("📥 Download Queue Simulation Data", csv, "queue_simulation.csv", "text/csv")

st.line_chart(df_sim.set_index("Time (mins)"))

st.divider()

st.subheader("🚦 Queue Stability Analysis")

if queue_growth > 0:
    st.error("🔴 Queue is Growing: Demand exceeds service capacity.")
elif queue_growth == 0:
    st.warning("🟡 Queue at Critical Balance Point.")
else:
    st.success("🟢 Queue Stable: Service capacity sufficient.")

st.divider()

st.subheader("🎯 Service Efficiency Score")

# Normalizing values
wait_penalty = min(avg_wait_time / 2, 50)
growth_penalty = min(abs(queue_growth), 50)

efficiency_score = 100 - wait_penalty - growth_penalty

efficiency_score = max(0, min(100, efficiency_score))

st.metric("Efficiency Score (0-100)", round(efficiency_score, 1))

# AI Prediction Confidence
confidence = max(50, 100 - abs(queue_growth))  # simple example
st.metric("AI Prediction Confidence (%)", round(confidence, 1))
st.divider()

st.subheader("💰 Operational Impact Overview")

customers_served_per_hour = min(arrival_rate * 60, service_rate * total_counters * 60)
estimated_revenue = customers_served_per_hour * revenue_per_customer
operational_cost = total_counters * cost_per_counter
profit = estimated_revenue - operational_cost

colA, colB, colC = st.columns(3)

colA.metric("Hourly Revenue", f"₹{estimated_revenue:,.0f}")
colB.metric("Operational Cost", f"₹{operational_cost:,.0f}")
colC.metric("Net Profit/Loss", f"₹{profit:,.0f}")

st.divider()

st.subheader("🤖 Smart Queue Optimization Recommendation")

if avg_wait_time > 15:
    recommended = counters + 2
    st.write(f"👉 Increase counters to at least {recommended} to stabilize queue.")
elif utilization < 40:
    st.write("👉 Reduce counters to improve resource efficiency.")
else:
    st.write("👉 Current configuration is queue-optimized.")

# Run Optimization Based on Current Inputs

best_counters, best_wait, best_util, best_profit = optimize_queue(
    arrival_rate=arrival_rate,
    service_rate=service_rate,
    counters=counters,
    cost_per_counter=cost_per_counter,
    revenue_per_customer=revenue_per_customer,
    avg_wait_time=avg_wait_time
)

# Display AI optimization metrics
st.subheader("🤖 AI Optimization Suggestion")
st.metric("Recommended Number of Counters", best_counters)
st.metric("Expected Avg Wait Time (mins)", round(best_wait, 2))
st.metric("Expected Utilization (%)", round(best_util * 100, 2))
st.metric("Expected Profit per Hour", f"₹{best_profit:,.0f}")
st.divider()

if mode == "Live Mode (QR Based)":

    st.subheader("🛠 Admin Controls")

    if st.button("Mark Next Customer as Served"):
        active_queue = df[df["service_time"].isna()]
        if not active_queue.empty:
            first_index = active_queue.index[0]
            df.loc[first_index, "service_time"] = datetime.now()
            save_data(df)
            st.success("Customer Marked as Served")
            st.rerun()
   

    st.subheader("🔳 QR Check-In Setup")

    app_url = "http://localhost:8501/?checkin=true"
    st.code(app_url)
    st.write("Generate QR code using this URL.")



     # Live Queue Table
    st.subheader("📋 Live Queue Status")
    st.dataframe(df[df["service_time"].isna()])





# Scenario Comparison 
st.markdown("### 🔄 Scenario Comparison")
scenario_data = []

# Current setup
scenario_data.append({
    "Scenario": "Current Setup",
    "Counters": total_counters,
    "Extra Service Type": 0,
    "Estimated Wait (mins)": round(avg_wait_time, 2)
})

# +2 counters
scenario_data.append({
    "Scenario": "+2 Counters",
    "Counters": total_counters + 2,
    "Extra Service Type": 0,
    "Estimated Wait (mins)": round((arrival_rate / ((service_rate*(total_counters+2))+0.0001))*5, 2)
})

# +1 extra service type
scenario_data.append({
    "Scenario": "+1 Extra Service",
    "Counters": total_counters,
    "Extra Service Type": 1,
    "Estimated Wait (mins)": round((arrival_rate / ((service_rate*total_counters)+0.0001))*5, 2)
})

df_scenarios = pd.DataFrame(scenario_data)
st.dataframe(df_scenarios)

# Revenue Optimization
st.markdown("### 💹 Revenue Optimization Recommendation")


max_profit = -float("inf")
best_rev_counters = total_counters

for c in range(1, 16):
    revenue = arrival_rate * 60 * revenue_per_customer
    cost = c * cost_per_counter
    profit = revenue - cost
    if profit > max_profit:
        max_profit = profit
        best_rev_counters = c

colR1, colR2 = st.columns(2)
colR1.metric("Recommended Counters to Maximize Profit", best_rev_counters)
colR2.metric("Expected Profit (₹)", f"{round(max_profit, 0):,}")

st.write(f"👉 Recommended Counters to Maximize Profit: **{best_counters}**")
st.write(f"💰 Expected Profit: **₹{max_profit:,.0f}**")
st.divider()



st.subheader("📌 Digital Twin Architecture")

st.write("1️⃣ Queue Simulation Layer")
st.write("2️⃣ AI Prediction Layer")
st.write("3️⃣ Optimization Logic Engine")
st.write("4️⃣ Real-Time Dashboard Interface")

st.caption("AI-Driven Queue Management Digital Twin • Real-Time Industry Prototype")