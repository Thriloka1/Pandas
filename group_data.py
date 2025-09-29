import pandas as pd
import numpy as np
data={
    'student':["amit","john","jacob","amit","john","jacob"],
    'roll':[101,102,103,101,222,333],
    'marks':[90,50,90,30,90,44],
    'year':[2020,2021,2022,2020,2022,2022]
}

df=pd.DataFrame(data)
res_marks=df.groupby('marks')
print(f"\n {res_marks.count()}")

res=df.groupby('student')
# print(f"\n {res.first()}")


for name, group in res:
    print(name)
    print(group)

print(df.groupby('student').groups)

# aggregation operations

# 1. find mean
groupRes=df.groupby('year')
print(f"\n {groupRes.size()}")
print(f"\n {groupRes['marks'].agg(np.mean)}")
