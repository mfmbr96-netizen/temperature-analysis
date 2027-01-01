"""
Data processing utilities (standard library only).
"""
import csv
import statistics
from pathlib import Path

PROCESSED_FIELDS = ['day', 'temperature', 'location', 'block',
                    'temp_7day_ma', 'temp_30day_ma']


def load_raw_data(filepath):
    """
    Load raw temperature data.

    Parameters
    ----------
    filepath : str or Path
        Path to CSV file.

    Returns
    -------
    list of dict
        One dictionary per row. 'day' is an int, 'temperature' is a
        float (or None if the measurement is missing).
    """
    rows = []
    with open(filepath, newline='') as f:
        for record in csv.DictReader(f):
            temperature = record['temperature']
            rows.append({
                'day': int(record['day']),
                'temperature': float(temperature) if temperature else None,
                'location': record['location'],
            })
    return rows


def clean_data(rows):
    """
    Clean temperature data.

    Parameters
    ----------
    rows : list of dict
        Raw data.

    Returns
    -------
    list of dict
        Data without duplicates or missing values, sorted by day.
    """
    cleaned = []
    seen = set()
    for row in rows:
        # Remove missing values
        if row['temperature'] is None:
            continue
        # Remove duplicates
        key = (row['day'], row['location'])
        if key in seen:
            continue
        seen.add(key)
        cleaned.append(dict(row))

    # Sort by day
    cleaned.sort(key=lambda row: row['day'])
    return cleaned


def moving_average(values, window):
    """
    Trailing moving average computed with a plain loop.

    The first (window - 1) positions have no full window and are None.
    """
    result = []
    for i in range(len(values)):
        if i < window - 1:
            result.append(None)
        else:
            chunk = values[i - window + 1:i + 1]
            result.append(sum(chunk) / window)
    return result


def add_features(rows, block_size=30):
    """
    Add derived features.

    Parameters
    ----------
    rows : list of dict
        Cleaned data.
    block_size : int
        Number of days per block (a "month-like" period of 30 days).

    Returns
    -------
    list of dict
        Data with the additional keys 'block', 'temp_7day_ma' and
        'temp_30day_ma'.
    """
    temperatures = [row['temperature'] for row in rows]
    ma7 = moving_average(temperatures, 7)
    ma30 = moving_average(temperatures, 30)

    for row, m7, m30 in zip(rows, ma7, ma30):
        row['block'] = (row['day'] - 1) // block_size + 1
        row['temp_7day_ma'] = m7
        row['temp_30day_ma'] = m30
    return rows


def save_processed(rows, filepath):
    """Save processed rows to CSV (None becomes an empty field)."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=PROCESSED_FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: ('' if row[k] is None else row[k])
                                for k in PROCESSED_FIELDS})


def load_processed(filepath):
    """Load a processed CSV file written by save_processed()."""
    rows = []
    with open(filepath, newline='') as f:
        for record in csv.DictReader(f):
            row = {'day': int(record['day']),
                    'location': record['location'],
                    'block': int(record['block'])}
            for key in ('temperature', 'temp_7day_ma', 'temp_30day_ma'):
                row[key] = float(record[key]) if record[key] else None
            rows.append(row)
    return rows


def summarise(rows):
    """
    Summary statistics of the temperature column.

    Returns
    -------
    dict
        Keys: 'n', 'mean', 'median', 'stdev', 'min', 'max'.
    """
    values = [row['temperature'] for row in rows
                if row['temperature'] is not None]
    return {
        'n': len(values),
        'mean': statistics.mean(values),
        'median': statistics.median(values),
        'stdev': statistics.stdev(values),
        'min': min(values),
        'max': max(values),
    }


def process_data(input_path, output_path):
    """
    Complete data processing pipeline.

    Parameters
    ----------
    input_path : str or Path
        Path to raw data.
    output_path : str or Path
        Path to save processed data.

    Returns
    -------
    list of dict
        Processed data.
    """
    print("Loading data...")
    rows = load_raw_data(input_path)
    print(f"  {len(rows)} raw records")

    print("Cleaning data...")
    rows = clean_data(rows)
    print(f"  {len(rows)} records after cleaning")

    print("Adding features...")
    rows = add_features(rows)

    save_processed(rows, output_path)
    print(f"Processed data saved to {output_path}")

    return rows


if __name__ == "__main__":
    processed = process_data(
        'data/raw/temperature_data.csv',
        'data/processed/temperature_processed.csv'
    )
    stats = summarise(processed)
    print(f"Mean: {stats['mean']:.2f} C, "
            f"median: {stats['median']:.2f} C, "
            f"stdev: {stats['stdev']:.2f} C")