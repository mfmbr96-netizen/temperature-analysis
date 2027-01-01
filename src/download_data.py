"""
Generate sample temperature data for analysis.

The data are simulated with the standard library only, using a fixed
random seed so that everybody gets exactly the same file.
"""

import csv
import math
import random
from pathlib import Path

N_DAYS = 365
FIELDNAMES = ['day', 'temperature', 'location']


def generate_sample_data(n_days=N_DAYS, seed=42):
    """
    Generate sample temperature data.

    Parameters
    ----------
    n_days : int
        Number of days to simulate (day index 1..n_days).
    seed : int
        Seed for the random number generator.

    Returns
    -------
    list of dict
        One dictionary per day with keys 'day', 'temperature',
        'location'.
    """
    random.seed(seed)
    rows = []

    for day in range(1, n_days + 1):
        # Seasonal component: sine wave with a period of 365 days
        seasonal = 10 * math.sin(2 * math.pi * day / 365 - math.pi / 2)

        # Slight warming trend (0 to 2 degrees over the period)
        trend = 2 * (day - 1) / (n_days - 1)

        # Random measurement noise
        noise = random.gauss(0, 3)
        temperature = 18 + seasonal + trend + noise

        rows.append({
            'day': day,
            'temperature': round(temperature, 2),
            'location': 'City_A',
        })

    # Make the data a little bit messy, like real data:
    # a few missing measurements and one duplicated record
    for day in (50, 120, 200):
        rows[day - 1]['temperature'] = ''

    rows.append(dict(rows[99]))

    return rows


def save_csv(rows, filepath):
    """Write a list of dictionaries to a CSV file."""
    with open(filepath, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)


def main():
    """Generate and save data."""
    print("Generating sample data...")
    rows = generate_sample_data()

    # Create data directory if needed
    data_dir = Path('data/raw')
    data_dir.mkdir(parents=True, exist_ok=True)

    # Save data
    output_file = data_dir / 'temperature_data.csv'
    save_csv(rows, output_file)
    print(f"Data saved to {output_file}")
    print(f"Generated {len(rows)} records")


if __name__ == "__main__":
    main()