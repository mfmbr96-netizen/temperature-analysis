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

## Results

### Key Findings
- Clear seasonal pattern with a 365-day period (warmest around day 180)
- Slight warming trend of about 1.6°C per 365 days (fitted line)
- Random variations of about ±3°C around the slow trend

### Example output

Mean temperature per 30-day block (`python -m src.analysis`):

    block 1 | ############ 8.6
    block 2 | ############### 11.3
    block 3 | ##################### 15.7
    ...

## Reproducibility

All analyses are fully reproducible:
1. Clone repository
2. Set up environment
3. Run data generation script
4. Run `src/data_processing.py` and the notebooks in order



## Author

Miguel Ramalho