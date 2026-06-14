import numpy as np
from sklearn.metrics.pairwise import euclidean_distances
from geopy.geocoders import Nominatim
import time

# Initialize Geocoder
geolocator = Nominatim(user_agent="vehicle_tracker")

# Input Cities
source_city = input("Enter Source City: ")
destination_city = input("Enter Destination City: ")

# Get Coordinates
source = geolocator.geocode(source_city)
destination = geolocator.geocode(destination_city)

# Validation
if source is None or destination is None:
    print("Unable to locate one of the cities.")
    exit()

# Coordinates
src_lat = source.latitude
src_lon = source.longitude

dest_lat = destination.latitude
dest_lon = destination.longitude

print("\n========================================")
print("SOURCE LOCATION")
print(f"City      : {source_city}")
print(f"Latitude  : {src_lat:.6f}")
print(f"Longitude : {src_lon:.6f}")

print("\nDESTINATION LOCATION")
print(f"City      : {destination_city}")
print(f"Latitude  : {dest_lat:.6f}")
print(f"Longitude : {dest_lon:.6f}")
print("========================================")

# Vehicle Speed Input
speed_kmph = float(input("\nEnter Vehicle Speed (KM/Hour): "))

# Convert KM/Hr to KM/Minute
speed_km_min = speed_kmph / 60

# NumPy Arrays
src = np.array([[src_lat, src_lon]])
dest = np.array([[dest_lat, dest_lon]])

# Euclidean Distance
distance_deg = euclidean_distances(src, dest)[0][0]

# Approximate KM Conversion
total_distance = distance_deg * 111

# ETA
travel_time_minutes = total_distance / speed_km_min

hours = int(travel_time_minutes // 60)
minutes = int(travel_time_minutes % 60)

print("\n========================================")
print(f"Distance            : {total_distance:.2f} KM")
print(f"Speed               : {speed_kmph:.2f} KM/Hr")
print(f"Estimated Travel    : {travel_time_minutes:.2f} Minutes")
print(f"ETA                 : {hours} Hr {minutes} Min")
print("========================================")

# Simulation
steps = 30

print("\nVehicle Tracking Started...\n")

for i in range(steps + 1):

    ratio = i / steps

    current_lat = src_lat + ratio * (dest_lat - src_lat)
    current_lon = src_lon + ratio * (dest_lon - src_lon)

    travelled = ratio * total_distance
    remaining = total_distance - travelled

    progress = ratio * 100

    filled = int(progress / 5)
    bar = "█" * filled + "-" * (20 - filled)

    print(
        f"\r[{bar}] "
        f"{progress:6.1f}% "
        f"| Travelled: {travelled:8.2f} KM "
        f"| Remaining: {remaining:8.2f} KM",
        end=""
    )

    time.sleep(0.3)

print("\n\nVehicle Reached Destination Successfully!")

print("\nFinal Position")
print(f"Latitude  : {dest_lat:.6f}")
print(f"Longitude : {dest_lon:.6f}")
