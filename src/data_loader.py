import pandas as pd
import json
import os
from glob import glob

def load_consumption_data(csv_dir):
    """
    Load all CSV files from the given directory and return a single DataFrame.

    Args:
        csv_dir (str): Directory containing consumption CSVs.

    Returns:
        pd.DataFrame: Combined consumption data.
    """
    csv_files = glob(os.path.join(csv_dir, '*.csv'))
    df_list = []

    for file in csv_files:
        try:
            df = pd.read_csv(file)
            parts = os.path.basename(file).split('_')
            df['city'] = parts[0]
            df['district_id'] = parts[1]
            df['date'] = parts[2].split('.')[0]
            df_list.append(df)
        except Exception as e:
            print(f"Error loading {file}: {e}")

    return pd.concat(df_list, ignore_index=True) if df_list else pd.DataFrame()

def load_metadata(json_dir):
    """
    Load JSON metadata files and return a DataFrame containing thresholds and critical hours.

    Args:
        json_dir (str): Directory containing JSON metadata files.

    Returns:
        pd.DataFrame: Metadata for each district.
    """
    json_files = glob(os.path.join(json_dir, '*.json'))
    metadata = []

    for file in json_files:
        try:
            with open(file) as f:
                data = json.load(f)
                for district in data['districts']:
                    metadata.append({
                        'city': data['city'],
                        'date': data['date'],
                        'district_id': district['district_id'],
                        'threshold': district['threshold'],
                        'critical_hours': data['critical_hours']
                    })
        except Exception as e:
            print(f"Error loading {file}: {e}")

    return pd.DataFrame(metadata) if metadata else pd.DataFrame()
