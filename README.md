# Temperature Data Visualization

A simple Python project for processing historical temperature data from Open-Meteo and visualizing temperature trends for different cities.

The project uses daily temperature data from 1940 onwards, calculates monthly averages, and generates charts comparing cities over time.

<img width="1440" height="600" alt="Result" src="https://github.com/user-attachments/assets/e9f922e9-342c-40ae-97a7-44075d1b1a67" />

## Getting Started

### 1. Install dependencies

Install the required Python packages with:

```bash
pip install -r requirements.txt
```

### 2. Download the JSON data

Open the following Open-Meteo URL in your browser:

https://archive-api.open-meteo.com/v1/archive?latitude=45.46&longitude=9.18&start_date=1940-01-05&end_date=2026-08-19&daily=temperature_2m_mean

Change the latitude and longitude parameters to match the coordinates of the city you want to add.

Save the returned JSON file inside the json-data folder.

The filename is used as the city name. For example:

```
json-data/
├── Milan.json
├── Rome.json
├── Berlin.json
└── Paris.json
```
### 3. Extract the monthly data

Run the extraction script:

```
python extract-cities-weather-data.py
```

The script reads the daily temperature data from all city JSON files and calculates the average temperature for each month and year.

It generates:
```
json-data/temperatures_monthly.json
```

### 4. Generate the chart

Run the visualization script:
```
python3 graph-representation.py
```

The chart displays a separate line for each city.

A 10-year moving average is also displayed for each city to make long-term temperature trends easier to identify.
