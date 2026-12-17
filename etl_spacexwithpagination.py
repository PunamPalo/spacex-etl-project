import requests
import json
import csv
import os

# 1. EXTRACT - WITH PAGINATION!
all_launches = []
url = "https://ll.thespacedevs.com/2.2.0/launch/?lsp__name=SpaceX&limit=100"

page = 1
while url:
    print(f"Fetching page {page}... {url}")
    response = requests.get(url)
    data = response.json()
    
    all_launches.extend(data['results'])
    print(f"  Got {len(data['results'])} launches, total so far: {len(all_launches)}")
    
    url = data['next']  # None when no more pages!
    page += 1

print(f"\nTOTAL Got {len(all_launches)} launches!")

# Save RAW - delete old file first since we have MORE data now
if os.path.exists("raw_launches.json"):
    os.remove("raw_launches.json")
    print("Deleted old raw file, saving new bigger one...")

with open("raw_launches.json", "w") as f:
    json.dump({"results": all_launches}, f, indent=2)
print("Saved raw_launches.json!")


# 2. TRANSFORM - flat_list OUTSIDE the loop!
flat_list = []

for launch in all_launches:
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