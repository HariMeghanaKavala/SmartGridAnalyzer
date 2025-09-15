import pandas as pd

def clean_data(df_consumption, df_metadata):
    """
    Clean consumption and metadata:
    - Fill missing consumption with mean.
    - Fill missing threshold with 1.5.
    - Ensure critical_hours is a list.

    Args:
        df_consumption (pd.DataFrame): Consumption data.
        df_metadata (pd.DataFrame): Metadata.

    Returns:
        tuple: Cleaned df_consumption and df_metadata.
    """
    df_consumption['consumption_kwh'] = df_consumption['consumption_kwh'].fillna(df_consumption['consumption_kwh'].mean())
    df_metadata['threshold'] = df_metadata['threshold'].fillna(1.5)
    df_metadata['critical_hours'] = df_metadata['critical_hours'].apply(
        lambda x: x if isinstance(x, list) else ["18:00", "19:00", "20:00", "21:00"]
    )
    return df_consumption, df_metadata

def merge_data(df_consumption, df_metadata):
    """
    Merge consumption data with metadata.

    Args:
        df_consumption (pd.DataFrame): Consumption data.
        df_metadata (pd.DataFrame): Metadata.

    Returns:
        pd.DataFrame: Merged dataset.
    """
    return df_consumption.merge(df_metadata, on=['city', 'district_id', 'date'], how='left')

def compute_aggregations(df):
    """
    Compute summary statistics and risk metrics for each district.

    Args:
        df (pd.DataFrame): Merged consumption and metadata.

    Returns:
        pd.DataFrame: Aggregated results including risk scores and levels.
    """
    df['hour'] = pd.to_datetime(df['timestamp']).dt.strftime('%H:00')
    result = []
    grouped = df.groupby(['city', 'district_id', 'date'])

    for (city, district_id, date), group in grouped:
        avg_consumption = group['consumption_kwh'].mean()
        min_consumption = group['consumption_kwh'].min()
        max_consumption = group['consumption_kwh'].max()
        peak_hour = group.groupby('hour')['consumption_kwh'].sum().idxmax()
        violation_count = (group['consumption_kwh'] > group['threshold']).sum()
        total_readings = group.shape[0]
        violation_ratio = violation_count / total_readings

        critical_hours = group['critical_hours'].iloc[0]
        peak_hour_risk = 1 if isinstance(critical_hours, list) and peak_hour in critical_hours else 0

        at_risk = violation_ratio >= 0.25 or peak_hour_risk == 1
        risk_score = round((0.6 * violation_ratio + 0.4 * peak_hour_risk), 2) if at_risk else 0

        if risk_score == 0:
            risk_level = 'NO RISK'
        elif risk_score <= 0.30:
            risk_level = 'LOW'
        elif risk_score <= 0.60:
            risk_level = 'MEDIUM'
        else:
            risk_level = 'HIGH'

        result.append({
            'city': city,
            'district_id': district_id,
            'date': date,
            'avg_consumption': round(avg_consumption, 2),
            'min_consumption': round(min_consumption, 2),
            'max_consumption': round(max_consumption, 2),
            'violation_count': violation_count,
            'risk_score': risk_score,
            'risk_level': risk_level
        })

    return pd.DataFrame(result)
