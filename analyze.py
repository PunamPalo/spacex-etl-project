import csv
from collections import Counter

with open('spacex_launches.csv') as f:
    rows = list(csv.DictReader(f))

print(f"Total launches: {len(rows)}")
print("\nBy Status:")
for status, count in Counter(r['status'] for r in rows).items():
    print(f"  {status}: {count}")

print("\nBy Rocket:")
for rocket, count in Counter(r['rocket_name'] for r in rows).items():
    print(f"  {rocket}: {count}")