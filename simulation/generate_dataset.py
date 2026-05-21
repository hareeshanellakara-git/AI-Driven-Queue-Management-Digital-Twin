from simulation.queue_simulator import save_dataset_to_csv

save_dataset_to_csv(
    filename="queue_training_data.csv",
    num_simulations=200
)

print("Dataset generated successfully.")