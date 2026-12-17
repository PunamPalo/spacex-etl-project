# 🚀 SpaceX Launches ETL Pipeline

An end-to-end ETL pipeline that extracts SpaceX launch data from an API, transforms messy nested JSON into clean flat data, and loads it into a CSV for analysis.

## 📊 What I Found

From 100 SpaceX launches (2006 - Present):

| Status | Count |
| --- | --- |
| Launch Successful | 94 |
| Launch Failure | 5 |
| Partial Failure | 1 |

**Success Rate: 94%**

### By Rocket:
| Rocket | Launches |
| --- | --- |
| Falcon 1 | 5 |
| Falcon 9 v1.0 | 5 |
| Falcon 9 v1.1 | 15 |
| Falcon 9 Full Thrust | 25 |
| Falcon 9 Block 4 | 12 |
| Falcon Heavy | 3 |
| Falcon 9 Block 5 | 33 |
| Starship Prototype | 2 |

**Key Insight:** Falcon 1 had all 5 failures. Falcon 9 Block 5 alone accounts for 33% of all launches — the reusable rocket that changed SpaceX.

## 🛠️ Tech Stack
- Python
- Requests (API)
- CSV / JSON
- The Space Devs API

## 📁 Project Structure

etl-spacex-project/
├── etl_spacex.py         # ETL pipeline
├── analyze.py            # Analysis script
├── spacex_launches.csv   # Clean dataset (100 rows)
├── raw_launches.json     # Raw API backup
└── README.md

## Key Insights (892 Launches - Full History)
- 98% success rate for completed launches
- Falcon 9 Block 5 dominates with 775 launches (87%)
- Only 11 failures in entire history
- Starship program ramping up with 29 launches