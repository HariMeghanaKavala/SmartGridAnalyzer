# Smart Grid Analyzer

## Problem Statement
The goal of this project is to monitor electricity consumption across multiple districts and cities. The system generates district-level consumption data and metadata, identifies threshold violations, calculates risk scores, and produces aggregated reports. These reports include district-level summaries and city-level risk assessments to help utilities detect high-risk districts and take corrective actions.

---

## Setup Instructions

### 1. Clone or Download the Repository
```bash
git clone <repository_url>
cd smart-grid-analyzer
```

### 2. Create a Virtual Environment (Recommended)
### Linux/Mac
```bash
python -m venv venv
source venv/bin/activate
```

### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

All required packages are standard and open-source:
```bash
pip install pandas numpy
```

## Directory Structure
```bash
smart-grid-analyzer/
├─ src/
│  ├─ main.py
│  ├─ data_generator.py
│  ├─ data_loader.py
│  └─ data_processor.py
├─ data/
│  ├─ csv/            # Generated consumption CSVs
│  └─ json/           # Generated metadata JSONs
└─ reports/
   ├─ city_summaries/ # CSV summaries for each city
   └─ city_reports/   # JSON reports for each city
```
### Note:
Before running the project, please manually create the following empty input directories:
* data/csv/
* data/json/
## Example Commands to Run

Run the full analysis:
```bash
python -m src.main
```

## Outputs
* City-level summary CSVs: reports/city_summaries/<city>_summary.csv
* City-level report JSONs: reports/city_reports/<city>_report.json

## Explanation of Design Decisions
### Modular Structure
* data_generator.py → Generates synthetic consumption data and metadata.
* data_loader.py → Loads CSV and JSON files into pandas DataFrames.
* data_processor.py → Cleans, merges, and computes aggregations and risk scores.
* main.py → Orchestrates the full workflow and generates outputs.

### Data Handling
* Missing consumption values are filled with the district mean.
* Missing threshold values default to 1.5 kWh.
* Critical hours are validated to be a list to avoid errors.

### Risk Calculation
* Violation ratio: fraction of readings exceeding threshold.
* Peak hour risk: if the peak hour is in critical hours.
* Risk score: weighted sum of violation ratio (60%) and peak hour risk (40%).

### Risk level classification:
| Risk Level | Score |
| ---------- | ----- |
| NO RISK    | 0     |
| LOW        | ≤ 0.3 |
| MEDIUM     | ≤ 0.6 |
| HIGH       | > 0.6 |

### Exception Handling
* Errors while reading CSV/JSON files are logged, preventing workflow interruptions.

### Reusability
* Each module can be reused independently.
* Custom JSON serialization handles numpy types seamlessly.

## Sample Outputs
### City Summary CSV (City_A_summary.csv)
```bash
district_id,avg_consumption,min_consumption,max_consumption,violation_count,risk_score,risk_level
001,1.73,0.55,2.99,165,0.41,MEDIUM
001,1.81,0.51,2.99,162,0.4,MEDIUM
002,1.7,0.5,2.99,140,0.35,MEDIUM
002,1.75,0.5,2.94,166,0.42,MEDIUM
003,1.79,0.5,3.0,187,0.47,MEDIUM
003,1.67,0.51,2.99,146,0.36,MEDIUM
```

### City Report JSON (City_A_report.json)
```bash
{
    "city": "City_A",
    "date": "2025-09-10",
    "summary": {
        "total_districts": 6,
        "high_risk_districts": 0,
        "medium_risk_districts": 6,
        "low_risk_districts": 0
    },
    "critical_alerts": [
        {
            "district_id": "001",
            "risk_score": 0.41
        },
        {
            "district_id": "001",
            "risk_score": 0.4
        },
        {
            "district_id": "002",
            "risk_score": 0.35
        },
        {
            "district_id": "002",
            "risk_score": 0.42
        },
        {
            "district_id": "003",
            "risk_score": 0.47
        },
        {
            "district_id": "003",
            "risk_score": 0.36
        }
    ]
}
```

### City Summary CSV (City_B_summary.csv)
```bash
district_id,avg_consumption,min_consumption,max_consumption,violation_count,risk_score,risk_level
001,1.74,0.51,2.99,192,0.48,MEDIUM
001,1.67,0.51,3.0,158,0.39,MEDIUM
002,1.84,0.52,3.0,189,0.87,HIGH
002,1.76,0.5,2.99,176,0.44,MEDIUM
003,1.8,0.52,2.99,102,0.26,LOW
003,1.77,0.5,2.99,153,0.38,MEDIUM

```

### City Report JSON (City_B_report.json)
```bash
{
    "city": "City_B",
    "date": "2025-09-10",
    "summary": {
        "total_districts": 6,
        "high_risk_districts": 1,
        "medium_risk_districts": 4,
        "low_risk_districts": 1
    },
    "critical_alerts": [
        {
            "district_id": "001",
            "risk_score": 0.48
        },
        {
            "district_id": "001",
            "risk_score": 0.39
        },
        {
            "district_id": "002",
            "risk_score": 0.87
        },
        {
            "district_id": "002",
            "risk_score": 0.44
        },
        {
            "district_id": "003",
            "risk_score": 0.26
        },
        {
            "district_id": "003",
            "risk_score": 0.38
        }
    ]
}
```

## Notes
* The project is fully modular and handles exceptions gracefully.
* Can be extended to more cities, districts, or different risk calculation rules.
* No external APIs or LLMs are used; all logic is implemented with standard Python and open-source packages.