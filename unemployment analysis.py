import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv(r"C:\Users\CH DEEPIKA\Downloads\Unemployment in India.csv")


df.columns = df.columns.str.strip()


df["Date"] = pd.to_datetime(
    df["Date"],
    dayfirst=True
)


df = df.dropna()



monthly = df.groupby(
    "Date"
)["Estimated Unemployment Rate (%)"].mean()


plt.figure(figsize=(10,5))

plt.plot(
    monthly.index,
    monthly.values,
    marker="o"
)

plt.xlabel("Date")

plt.ylabel("Average Unemployment Rate (%)")

plt.title("Unemployment Trend in India")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()



region = df.groupby(
    "Region"
)["Estimated Unemployment Rate (%)"].mean()


plt.figure(figsize=(10,5))

plt.bar(
    region.index,
    region.values
)

plt.xlabel("Region")

plt.ylabel("Average Unemployment Rate (%)")

plt.title("Average Unemployment Rate by Region")

plt.xticks(rotation=90)

plt.tight_layout()

plt.show()