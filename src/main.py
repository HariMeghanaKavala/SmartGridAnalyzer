import os
import json
import numpy as np
from src.data_generator import generate_data
from src.data_loader import load_consumption_data, load_metadata
from src.data_processor import clean_data, merge_data, compute_aggregations

REPORT_DIR = 'reports/'
os.makedirs(REPORT_DIR + 'city_summaries/', exist_ok=True)
os.makedirs(REPORT_DIR + 'city_reports/', exist_ok=True)

def json_converter(o):
    """
    Custom converter to handle NumPy types for JSON serialization.
    """
    if isinstance(o, (np.integer, np.int64)):
        return int(o)
    if isinstance(o, (np.floating, np.float64)):
        return float(o)
    if isinstance(o, (np.ndarray,)):
        return o.tolist()
    return str(o)

def run_analysis():
    """
    Complete workflow: generate data, load, clean, merge, compute aggregations,
    and save CSV & JSON reports.
    """
    # Generate sample data
    generate_data()

    # Load data
    df_consumption = load_consumption_data('data/csv/')
    df_metadata = load_metadata('data/json/')

    # Clean & merge
    df_consumption, df_metadata = clean_data(df_consumption, df_metadata)
    df_merged = merge_data(df_consumption, df_metadata)

    # Compute summaries and risks
    df_summary = compute_aggregations(df_merged)

    # Generate CSV and JSON reports
    for city in df_summary['city'].unique():
        city_summary = df_summary[df_summary['city'] == city]
        # CSV summary
        city_summary[['district_id', 'avg_consumption', 'min_consumption', 'max_consumption',
                      'violation_count', 'risk_score', 'risk_level']] \
            .to_csv(f'{REPORT_DIR}city_summaries/{city}_summary.csv', index=False)

        # JSON report
        report = {
            'city': city,
            'date': city_summary['date'].iloc[0],
            'summary': {
                'total_districts': city_summary.shape[0],
                'high_risk_districts': int((city_summary['risk_level'] == 'HIGH').sum()),
                'medium_risk_districts': int((city_summary['risk_level'] == 'MEDIUM').sum()),
                'low_risk_districts': int((city_summary['risk_level'] == 'LOW').sum())
            },
            'critical_alerts': city_summary[city_summary['risk_score'] > 0][['district_id', 'risk_score']].to_dict(orient='records')
        }

        with open(f'{REPORT_DIR}city_reports/{city}_report.json', 'w') as f:
            json.dump(report, f, indent=4, default=json_converter)

if __name__ == '__main__':
    run_analysis()
