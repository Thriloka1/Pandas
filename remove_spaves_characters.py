
import pandas as pd

data=[" amit "," john "," jacob "," amit "," john "," jacob "]
series=pd.Series(data)
print(f"\n {series.str.len()}")
series=series.str.lstrip(" a")
series=series.str.strip()
series=series.str.rstrip()
print(f"\n strip {series}")
print(f"\n {series.str.len()}")