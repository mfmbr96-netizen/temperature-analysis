# Temperature Analysis Project

Analysis of temperature trends over time, using plain Python.

## Project Structure

```text
temperature_analysis/
├── data/
│   ├── raw/        # Generated data (not in git)
│   └── processed/  # Cleaned data
├── notebooks/      # Jupyter notebooks
├── src/            # Source code
└── results/        # Analysis results
```

## Setup

### Create Environment

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Generate Data

```bash
python src/download_data.py
```

## Usage

Process the data and run the analysis:

```bash
python src/data_processing.py
python -m src.analysis
```

Or run the analysis notebooks in order:

1. `01_data_exploration.ipynb`
2. `02_statistical_analysis.ipynb`
3. `03_decomposition.ipynb`

## Author

Miguel Ramalho