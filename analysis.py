from mystats import StatisticsTool
import pandas as pd

df = pd.read_csv("AmesHousing.csv")
stats = StatisticsTool(df["SalePrice"])
print(stats.calculate_mean())