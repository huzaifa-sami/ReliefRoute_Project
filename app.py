
import csv
from pathlib import Path
from pathlib import Path
DATA_DIR = Path("data")


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

def load_csv(filename):
    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)

def main():
    print("===== RELIEF ROUTE PROJECT =====")

    locations = load_csv("locations.csv")
    roads = load_csv("roads.csv")
    requests = load_csv("requests.csv")

    print("\nDataset loaded successfully!")

    print("Total locations:", len(locations))
    print("Total roads:", len(roads))
    print("Total relief requests:", len(requests))

    flooded_roads = [
        road for road in roads
        if road["status"].lower() == "flooded"
    ]

    print("Flooded roads:", len(flooded_roads))

    print("\nProject data loading completed!")


if __name__ == "__main__":
    main()

import csv
from pathlib import Path

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from algorithms.sorting import calculate_urgency
from algorithms.knapsack import greedy_knapsack, dp_knapsack
from algorithms.graph import build_graph
from algorithms.tour import exact_tour, nearest_neighbour_tour


DATA_DIR = Path("data")
DEPOT = "D0"


def load_csv(filename):
    with open(DATA_DIR / filename, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


st.set_page_config(
    page_title="Relief Route",
    page_icon="🚑",
    layout="wide"
)

st.title("🚑 Relief Route")
st.subheader("Disaster Relief Supply Planner")

st.write(
    "Plan relief deliveries using sorting, knapsack, "
    "shortest-path and tour-ordering algorithms."
)

locations = load_csv("locations.csv")
roads = load_csv("roads.csv")
requests = load_csv("requests.csv")

capacity = st.sidebar.number_input(
    "Truck Capacity (kg)",
    min_value=1,
    max_value=10000,
    value=1000
)

fuel_range = st.sidebar.number_input(
    "Fuel Range (km)",
    min_value=1,
    max_value=5000,
    value=350
)

knapsack_choice = st.sidebar.selectbox(
    "Knapsack Algorithm",
    ["Dynamic Programming", "Greedy"]
)

tour_choice = st.sidebar.selectbox(
    "Tour Algorithm",
    ["Exact Tour", "Nearest Neighbour"]
)

graph = build_graph(locations, roads)

if knapsack_choice == "Dynamic Programming":
    selected, total_urgency = dp_knapsack(requests, capacity)
else:
    selected, total_urgency = greedy_knapsack(requests, capacity)

total_weight = sum(
    int(request["weight_kg"]) for request in selected
)

selected_camps = sorted(set(
    request["camp_id"] for request in selected
))

if tour_choice == "Exact Tour":
    route, distance, unreachable = exact_tour(
        graph, DEPOT, selected_camps
    )
else:
    route, distance, unreachable = nearest_neighbour_tour(
        graph, DEPOT, selected_camps
    )

st.divider()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Requests", len(requests))
col2.metric("Selected Requests", len(selected))
col3.metric("Truck Load", f"{total_weight} kg")
col4.metric("Total Urgency", total_urgency)

st.header("Selected Relief Requests")

if selected:
    selected_data = []

    for request in selected:
        selected_data.append({
            "Request ID": request["request_id"],
            "Camp": request["camp_id"],
            "Item": request["item"],
            "Weight (kg)": int(request["weight_kg"]),
            "Severity": request["severity"],
            "Urgency": calculate_urgency(request)
        })

    st.dataframe(
        pd.DataFrame(selected_data),
        use_container_width=True
    )
else:
    st.warning("No relief requests fit the selected capacity.")

st.header("Delivery Tour")

st.write("Selected camps:", selected_camps)
st.write("Visit order:", " → ".join(route))
st.write("Tour distance:", round(distance, 2), "km")

if distance <= fuel_range:
    st.success("Tour is within the available fuel range.")
else:
    st.warning("Tour exceeds the available fuel range.")

if unreachable:
    st.error("Unreachable camps: " + ", ".join(unreachable))

st.header("Delivery Map")

location_lookup = {
    location["location_id"]: location
    for location in locations
}

fig, ax = plt.subplots()

for location in locations:
    x = float(location["x_km"])
    y = float(location["y_km"])
    location_id = location["location_id"]

    if location_id == DEPOT:
        ax.scatter(x, y, marker="s", s=120, label="Main Depot")
    elif location_id in selected_camps:
        ax.scatter(x, y, marker="o", s=90, label="Selected Camp")
    else:
        ax.scatter(x, y, marker=".", s=50, label="Other Camp")

    ax.annotate(location_id, (x, y))

for road in roads:
    if road["status"].lower() == "flooded":
        continue

    start = location_lookup[road["from_id"]]
    end = location_lookup[road["to_id"]]

    ax.plot(
        [float(start["x_km"]), float(end["x_km"])],
        [float(start["y_km"]), float(end["y_km"])],
        linestyle="-",
        alpha=0.35
    )

ax.set_xlabel("Distance X (km)")
ax.set_ylabel("Distance Y (km)")
ax.set_title("Relief Camp Locations and Open Roads")
ax.grid(True)

st.pyplot(fig)
plt.close(fig)

st.header("Road Information")

road_data = []

for road in roads:
    road_data.append({
        "From": road["from_id"],
        "To": road["to_id"],
        "Distance (km)": road["distance_km"],
        "Status": road["status"]
    })

st.dataframe(pd.DataFrame(road_data), use_container_width=True)

st.caption(
    "Relief Route is an academic decision-support project. "
    "Actual disaster response requires human verification."
)
