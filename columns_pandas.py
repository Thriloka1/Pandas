import pandas as pd

data={
    'id':[11,22,33],
    'student':["amit","john","jacob"],
    'roll':[101,102,103],
    'rank':[1,2,3],
    'marks':[90,80,70]
}

df=pd.DataFrame(data)

print(f"\n {df}")

# 1. access 2 columns
print(f"\n {df[['rank','marks']]}")

# 2. access multiple columns
print(f"\n {df[df.columns[2:5]]}")

# 3. add new column

df.insert(2,'gender',['male','male','male'])

print(f"\n {df}")

df=df.assign(grade=['pass','first class','first class with distinction'])

print(f"\n {df}")


# remove rows or columns

# 1. drop column

df=df.drop('gender',axis='columns')

print(f"\n {df}")

# 1. drop column

# df=df.drop('gender',axis='columns')

print(f"\n {df}")

# 1. drop row

# df=df.drop(2,axis='index')

# print(f"\n {df}")

# iterate over rows
# 1.
for row in df.iterrows():
    print(f"\n {row}")
# 2.
for row in df.itertuples():
    print(f"\n {row}")

# iterate over columns

print("==============")

for column in df.items():
    print(f"\n {column}")


for a,b in df.items():
    print(a)
    print(b)








