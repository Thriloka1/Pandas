import pandas as pd

data=["amit","john","jacob","amit","john","jacob"]


series=pd.Series(data)

print(f"\n {series}")
print(f"\n {series.str.upper()}")
print(f"\n {series.str.lower()}")
print(f"\n {series.str.title()}")
print(f"\n {series.str.len()}")
print(f"\n {series.count()}")
print(f"\n {series.str.contains("amit")}")
