import json
from pathlib import Path
from collections import defaultdict

path = Path("./json-data")

# result["1940-01"]["Messina"] = [13.0, 12.0, 10.6, ...]
result = defaultdict(lambda: defaultdict(list))

for file in path.glob("*.json"):

    city = file.stem  # "Messina.json" -> "Messina"

    with open(file, "r", encoding="utf-8") as f:
        data = json.load(f)

    dates = data["daily"]["time"]
    temperatures = data["daily"]["temperature_2m_mean"]

    for date, temperature in zip(dates, temperatures):

        year_month = date[:7]  # "1940-01-05" -> "1940-01"

        if temperature is not None:
            result[year_month][city].append(temperature)

chart_data = []

for year_month in sorted(result):

    row = {
        "date": year_month
    }

    for city, temperatures in result[year_month].items():

        average = sum(temperatures) / len(temperatures)

        row[city] = round(average, 2)

    chart_data.append(row)

output_file = path / "../temperatures_monthly.json"

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(chart_data, f, indent=2, ensure_ascii=False)


print(f"Creato: {output_file}")
print(f"Mesi elaborati: {len(chart_data)}")
print(f"Città: {list(result[chart_data[0]['date']].keys())}")