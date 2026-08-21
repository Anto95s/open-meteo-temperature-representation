import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_json("./temperatures_monthly.json")
df["date"] = pd.to_datetime(df["date"])

df = df[df["date"].dt.month == 8].set_index("date")

ax = df.plot(figsize=(15, 6))

for city, color in zip(df.columns, [line.get_color() for line in ax.lines]):
    df[city].rolling(10, center=True).mean().plot(
        ax=ax, color=color, linewidth=3, label=f"{city} trend"
    )

plt.ylabel("°C")
plt.xlabel("Data")
plt.show()