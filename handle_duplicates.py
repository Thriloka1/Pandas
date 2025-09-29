import pandas as pd

data={
    'student':["amit","john","jacob","amit","john","jacob"],
    'roll':[101,102,103,101,222,333],
    'rank':[1,2,3,1,5,6],
    'marks':[90,80,70,90,33,44]
}
df=pd.DataFrame(data)

# 1. find duplicates
# df=df.duplicated()
# print(f"\n {df}")


# 2.drop duplicates

res=df.drop_duplicates()
print(f"\n {res}")
# print(f"\n {df}")








