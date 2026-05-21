from queue_simulator import generate_queue_dataset

data = generate_queue_dataset()

print(data.head())
print(data.columns)
print("Dataset Shape:", data.shape)