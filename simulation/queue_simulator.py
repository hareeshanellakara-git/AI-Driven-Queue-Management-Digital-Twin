import numpy as np
import pandas as pd


def generate_queue_dataset(
        num_simulations=50,          # how many scenarios to generate
        simulation_time=120,         # minutes per simulation
        arrival_rate_range=(40, 100),
        service_rate_range=(3, 8),
        counters_range=(1, 6),
        peak_multiplier=1.5,
        peak_start=30,
        peak_end=90,
        random_seed=42):

    np.random.seed(random_seed)

    all_data = []

    for sim in range(num_simulations):

        # Random parameters for each simulation
        arrival_rate = np.random.randint(*arrival_rate_range)
        service_rate = np.random.randint(*service_rate_range)
        counters = np.random.randint(*counters_range)

        time = np.arange(0, simulation_time)

        current_queue = 0
        total_service_capacity = service_rate * counters

        for t in time:

            # Peak hour logic
            if peak_start <= t <= peak_end:
                effective_arrival = (arrival_rate / 60) * peak_multiplier
            else:
                effective_arrival = arrival_rate / 60

            # Small randomness
            noise = np.random.normal(0, 0.05)
            effective_arrival = max(effective_arrival + noise, 0)

            services = total_service_capacity / 60

            # Queue update
            current_queue = current_queue + effective_arrival - services

            if current_queue < 0:
                current_queue = 0

            # Waiting time
            if total_service_capacity > 0:
                wait_time = (current_queue / total_service_capacity) * 60
            else:
                wait_time = 0

            all_data.append([
                sim,
                t,
                arrival_rate,
                service_rate,
                counters,
                effective_arrival * 60,
                total_service_capacity,
                current_queue,
                wait_time
            ])

    # Create final dataset
    columns = [
        "Simulation_ID",
        "Time",
        "Arrival_Rate",
        "Service_Rate",
        "Counters",
        "Arrivals_per_hour",
        "Service_Capacity_per_hour",
        "Queue_Length",
        "Waiting_Time"
    ]

    data = pd.DataFrame(all_data, columns=columns)

    return data


# Automatically save CSV
def save_dataset_to_csv(filename="queue_training_data.csv",
                        **kwargs):
    data = generate_queue_dataset(**kwargs)
    data.to_csv(filename, index=False)
    print("Dataset saved as:", filename)
    return data