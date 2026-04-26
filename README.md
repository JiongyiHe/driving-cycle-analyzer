# Driving Cycle Analyzer

A small Python project for analyzing vehicle driving cycle data.

## Features

- Load speed-time data from a CSV file
- Convert speed from km/h to m/s
- Calculate acceleration
- Calculate total distance
- Calculate average and maximum speed
- Plot speed and acceleration profiles

## Technologies

- Python
- Pandas
- Matplotlib

## How to Run

```bash
python -m pip install -r requirements.txt
python src/analyze_cycle.py
```

## Example Results

The program saves plots to the `results/` folder:

- `speed_profile.png`
- `acceleration_profile.png`