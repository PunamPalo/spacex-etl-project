import requests
import csv
import json
import os

# 1. EXTRACT
url = "https://ll.thespacedevs.com/2.2.0/launch/?lsp__name=SpaceX&limit=100"
response = requests.get(url)
data = response.json()
print(f"Got {len(data['results'])} launches!")

# 1b. SAVE RAW - only if file is empty / doesn't exist
if not os.path.exists("raw_launches.json") or os.path.getsize("raw_launches.json") == 0:
    with open("raw_launches.json", "w") as f:
        json.dump(data, f, indent=2)
    print("Saved raw_launches.json!")
else:
    print("raw_launches.json already has data, skipping to protect it!")

# 2. TRANSFORM - flat_list OUTSIDE the loop!
flat_list = []

for launch in data['results']:
    mission = launch.get('mission') or {}
    orbit_info = mission.get('orbit') or {}
    rocket_info = launch.get('rocket') or {}
    config = rocket_info.get('configuration') or {}
    status_info = launch.get('status') or {}
    pad_info = launch.get('pad') or {}
    location_info = pad_info.get('location') or {}

    flat = {
        "launch_id": launch.get('id'),
        "launch_name": launch.get('name'),
        "launch_date": launch.get('net'),
        "status": status_info.get('name'),
        "rocket_name": config.get('full_name'),
        "mission_name": mission.get('name'),
        "mission_type": mission.get('type'),
        "orbit": orbit_info.get('name'),
        "pad_name": pad_info.get('name'),
        "location_name": location_info.get('name'),
        "country": pad_info.get('country_code')
    }
    flat_list.append(flat)  # <- indented INSIDE loop

# 3. LOAD - OUTSIDE the loop!
with open('spacex_launches.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=flat_list[0].keys())
    writer.writeheader()
    writer.writerows(flat_list)

print(f"Saved! Got {len(flat_list)} launches!")