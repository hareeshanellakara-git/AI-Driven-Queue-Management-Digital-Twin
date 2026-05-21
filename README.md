````markdown id="gx75zd"
# 🚦 AI-Driven Queue Management Digital Twin for Service Optimization

An AI-powered Queue Management Digital Twin designed to simulate, monitor, predict, and optimize real-world service environments such as restaurants, banks, hospitals, and ticket counters.

This project combines simulation modeling, machine learning, real-time queue tracking, operational analytics, and intelligent optimization into a unified interactive dashboard built using Streamlit and Python.

---

# 📌 Project Overview

Traditional service systems often suffer from:

- Long customer waiting times
- Peak-hour congestion
- Poor counter allocation
- Inefficient staffing decisions
- Lack of real-time operational visibility
- No predictive intelligence

This project addresses these challenges by creating a Digital Twin — a virtual replica of a real-world queue system capable of simulating, monitoring, and optimizing service operations in real time.

The system supports both:

✅ Real-Time Queue Management  
✅ AI-Based Prediction & Optimization  
✅ Simulation-Based Decision Making  

---

# 🧠 What is a Digital Twin?

A Digital Twin is a virtual representation of a real-world system that continuously reflects operational conditions and enables predictive analysis and optimization.

In this project, the Digital Twin mirrors real service environments by:

- Tracking queue behavior
- Monitoring waiting times
- Simulating peak-hour traffic
- Predicting future queue conditions
- Recommending operational improvements

This enables businesses to make data-driven decisions instead of relying on guesswork.

---

# 🔄 Dual Operating Modes

The system supports two independent operating environments.

---

## 🧪 Simulation Mode

Simulation Mode allows businesses to create virtual queue environments before real-world deployment.

Users can dynamically configure:

- Customer arrival rate
- Service rate per counter
- Number of active counters
- Peak-hour scenarios
- Operational cost parameters
- Revenue assumptions

The system then simulates queue behavior and displays:

- Queue growth
- Waiting time
- Utilization
- Stability analysis
- Optimization recommendations
- Operational impact

### 🎯 Use Cases

- Restaurant staffing analysis
- Hospital counter planning
- Bank queue optimization
- Peak-hour simulation
- Resource allocation testing
- Service efficiency evaluation

---

## 📡 Live Mode (QR-Based Real-Time System)

Live Mode transforms the dashboard into a real-time queue monitoring platform.

Customers can join the queue by scanning a QR code.

When scanned:

✅ Customer is automatically checked into the system  
✅ Unique token number is generated  
✅ Entry timestamp is recorded  
✅ Queue length updates dynamically  
✅ Wait times recalculate automatically  

This simulates a lightweight IoT-enabled real-time service system without requiring dedicated hardware infrastructure.

### 🔥 Live Features

- QR-Based Customer Check-In
- Autonomous Queue Entry
- Token Generation System
- Real-Time Queue Monitoring
- Dynamic Wait-Time Updates
- Live Operational Analytics

---

# 🚀 Key Features

## 📊 Dashboard Features

### 🔹 Queue Metrics

The dashboard continuously displays:

- Queue Length
- Average Waiting Time
- AI Predicted Wait Time
- Active Counters
- System Utilization

---

### 🔹 Queue Behavior Visualization

Queue growth is simulated and visualized over time.

Displayed using:

```python
st.line_chart()
```

This allows users to analyze queue trends dynamically.

---

### 🔹 Queue Stability Analysis

The system classifies queue conditions into:

🟢 Stable  
🟡 Critical  
🔴 Overloaded  

Based on queue growth and service capacity.

---

### 🔹 Service Efficiency Score

A custom KPI evaluates operational efficiency.

The score considers:

- Waiting time
- Queue growth
- Resource utilization

This helps administrators quickly evaluate system health.

---

### 🔹 Operational Analytics

The dashboard also performs business-level analysis.

#### Metrics Calculated

- Revenue
- Operational Cost
- Profit/Loss
- Resource Utilization

This makes the system directly useful for operational planning.

---

### 🔹 Smart Optimization Recommendations

The dashboard dynamically suggests:

- Increasing counters
- Reducing counters
- Maintaining current setup

Based on AI-driven analysis.

---

### 🔹 Scenario Comparison

Different queue configurations can be compared instantly.

Examples:
- Current setup
- Additional counters
- Increased service capacity

This enables rapid “what-if” analysis.

---

# 📈 Technical Highlights

This project integrates multiple domains into a single platform:

✅ Machine Learning  
✅ Simulation Modeling  
✅ Real-Time Data Handling  
✅ Queue Theory Concepts  
✅ Optimization Algorithms  
✅ Interactive Data Visualization  
✅ Operational Analytics  
✅ Decision Support Systems  

---

# 🛠️ Tech Stack

## Frontend / Dashboard
- Streamlit

## Backend
- Python

## Data Processing
- Pandas
- NumPy

## Machine Learning
- Scikit-learn
- Joblib

## Visualization
- Matplotlib
- Streamlit Charts

---

# 📊 Supported Service Environments

The system is adaptable for:

- Restaurants
- Banks
- Hospitals
- Ticket Counters
- Retail Service Centers
- Customer Support Queues

---


# 📷 Project Screenshots

## 🔹 Simulation Mode Dashboard

Queue simulation with configurable parameters and operational analytics.

![Simulation Mode](/screenshots/simulation_mode.jpeg)

---

## 🔹 Live Mode Dashboard

Real-time queue monitoring with live operational tracking.

![Live Mode](/screenshots/live_mode.jpeg)

---

## 🔹 QR-Based Customer Check-In

Customer token generation and live wait-time estimation.

![QR Check-In](/screenshots/qr_checkin.png)

---

## 🔹 Queue Status & Stability Analysis

Real-time queue health and overload detection.

![Queue Stability](/screenshots/live_queue_status.jpeg)

---

## 🔹 Operational Analytics

Revenue, cost, utilization, and profitability analysis.

![Operational Analytics](screenshots/operational_impact.jpeg)

---

## 🔹 Optimization Recommendations

AI-based counter optimization and decision support.

![Optimization Engine](screenshots/optimization.jpeg)

---



# 🏗️ System Architecture

The project is designed using a layered Digital Twin architecture.

---

## 1️⃣ Queue Simulation Layer

This layer generates realistic queue behavior data.

### Responsibilities

- Simulates customer arrivals
- Simulates service processing
- Models queue growth over time
- Generates synthetic datasets

### Dataset Features

- Arrival_Rate
- Service_Rate
- Counters
- Queue_Length
- Waiting_Time

### Dataset Size

~24,000 simulated records generated for training and analysis.

---

## 2️⃣ Real-Time Queue Tracking Layer

Handles live customer queue operations.

### Features

- QR-based check-in
- Token generation
- Timestamp logging
- Live queue updates
- Current queue tracking

### Storage

Queue entries are stored dynamically using:

```python
queue_data.csv
```

---

## 3️⃣ AI Prediction Layer

This layer predicts waiting time using machine learning.

### 🤖 Machine Learning Model

Model Used:

```python
RandomForestRegressor
```

### Why Random Forest?

- Handles nonlinear relationships
- Robust against noisy data
- More realistic than static formulas
- Performs well on operational datasets

---

### 🔹 Input Features

The model uses:

- Arrival Rate
- Service Rate
- Number of Counters
- Queue Length

---

### 🔹 Output

Predicted Waiting Time

---

### 🔹 Training Pipeline

The dataset is:

- Split into training and testing sets
- Trained using Scikit-learn
- Evaluated using regression metrics

```python
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
```

---

### 🔹 Evaluation Metrics

- Mean Squared Error (MSE)
- R² Score

---

### 🔹 Model Persistence

The trained model is stored as:

```python
waiting_time_model.pkl
```

This allows seamless integration into the dashboard.

---

## 4️⃣ Optimization & Decision Layer

This layer acts as the intelligent decision engine of the system.

Instead of only predicting waiting time, the system also recommends operational improvements.

---

### 🔥 Optimization Logic

The engine evaluates multiple counter configurations dynamically.

For each configuration, it calculates:

- Waiting Time
- System Utilization
- Operational Cost
- Revenue
- Profit

---

### 🔹 Optimization Objective

The system balances:

- Customer experience
- Operational efficiency
- Business profitability

Using a custom scoring function.

---

### 🔹 Output

The optimization engine recommends:

✅ Optimal number of counters  
✅ Expected wait time  
✅ Utilization percentage  
✅ Profit estimation  

This transforms the project from a monitoring dashboard into an AI-assisted operational decision support system.

---

# 💻 Interactive Dashboard

The entire system is visualized using Streamlit.

The dashboard provides real-time interaction and dynamic analytics.

---

# ▶️ Running the Project

## Clone Repository

```bash
git clone <your-repository-link>
cd QUEUE_DIGITAL_TWIN
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Streamlit Dashboard

```bash
cd dashboard
python -m streamlit run app.py
```

---

# 📁 Project Structure

```text
QUEUE_DIGITAL_TWIN/
│
├── ai_models/
│   ├── train_model.py
│   └── waiting_time_model.pkl
│
├── dashboard/
│   ├── .streamlit/
│   │   └── config.toml
│   ├── app.py
│   ├── arrival_prediction_model.py
│   └── arrival_prediction_model.pkl
│
├── screenshots/
│   ├── live_mode.jpeg
│   ├── live_queue_status.jpeg
│   ├── operational_impact.jpeg
│   ├── optimization.jpeg
│   ├── qr_checkin.png
│   └── simulation_mode.jpeg
│
├── simulation/
│   ├── __init__.py
│   ├── generate_dataset.py
│   ├── queue_simulator.py
│   └── test_simulation.py
│
├── queue_data.csv
├── queue_training_data.csv
├── queue_with_clusters.csv
├── .gitignore
└── README.md
```

---

# 🔮 Future Improvements

- Real camera-based crowd estimation
- Cloud deployment
- Multi-branch analytics
- Database integration
- Mobile application support
- API-based live data integration
- Peak-hour forecasting using time-series models
- Real-time sensor integration
- Multi-service queue management

---

# 📌 Project Vision

The goal of this project is to build a scalable AI-driven Queue Digital Twin capable of helping businesses simulate, analyze, predict, and optimize operational efficiency before real-world deployment.

Instead of relying on assumptions, organizations can use this system to make intelligent, data-driven decisions regarding:

- Staffing
- Counter allocation
- Queue optimization
- Service efficiency
- Operational profitability

---

# ⭐ Key Highlights

- Real-Time Queue Monitoring
- QR-Based Autonomous Check-In
- AI Waiting-Time Prediction
- Intelligent Queue Optimization
- Simulation + Live Modes
- Operational Analytics
- Digital Twin Architecture
- Industry-Oriented Decision Support
- Scalable Service Optimization Platform
````
