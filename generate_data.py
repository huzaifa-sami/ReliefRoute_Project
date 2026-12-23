import csv
import random
import os

# Fix random seed for consistent results
random.seed(42)

# Create data folder
os.makedirs("data", exist_ok=True)

# Generate depot and camp locations
locations = [
    ["D0", "Main Depot", 0, 0]
]

for i in range(1, 13):
    locations.append([
        f"C{i}",
        f"Relief Camp {i}",
        random.randint(5, 100),
        random.randint(5, 100)
    ])

# Save locations.csv
with open("data/locations.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["location_id", "name", "x_km", "y_km"])
    writer.writerows(locations)

print("locations.csv generated successfully!")
# Generate roads between locations

roads = []

# Connect all camps with the depot
for i in range(1, 13):
    roads.append([
        "D0",
        f"C{i}",
        random.randint(10, 50),
        "open"
    ])

# Add roads between camps
for i in range(1, 13):
    roads.append([
        f"C{i}",
        f"C{i % 12 + 1}",
        random.randint(5, 30),
        "open"
    ])

# Add 8 additional roads
for i in range(1, 9):
    roads.append([
        f"C{i}",
        f"C{i + 3}",
        random.randint(10, 40),
        "open"
    ])

# Mark 4 roads as flooded
for i in [13, 17, 21, 27]:
    roads[i][3] = "flooded"

# Save roads.csv
with open("data/roads.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "from_id",
        "to_id",
        "distance_km",
        "status"
    ])

    writer.writerows(roads)

print("roads.csv generated successfully!")
# Generate supply requests

items = [
    "Food",
    "Water",
    "Medicine",
    "Blankets",
    "First Aid",
    "Clothing"
]

requests = []

for i in range(1, 61):
    requests.append([
        f"R{i}",
        f"C{random.randint(1, 12)}",
        random.choice(items),
        random.randint(10, 150),
        random.randint(1, 5),
        random.randint(20, 200),
        random.randint(1, 48)
    ])

# Save requests.csv
with open("data/requests.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "request_id",
        "camp_id",
        "item",
        "weight_kg",
        "severity",
        "people",
        "hours_waiting"
    ])

    writer.writerows(requests)

print("requests.csv generated successfully!")