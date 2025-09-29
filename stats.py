import pandas as pd




data={
    'maths':[56,76,56,66,45,89],
    'physics':[90,50,90,30,90,44],
    'chemistry':[35,45,56,67,45,89]
}

df=pd.DataFrame(data)

print(f"\n {df}")

print(f"\n sum \n{df.sum()}")
print(f"\n count \n{df.count()}")

print(f"\n mean \n{df.mean()}")
print(f"\n median \n{df.median()}")
print(f"\n mode \n{df.mode()}")


print(f"\n standard deviation \n{df.std()}")

print(f"\n varience \n{df.var()}")


print(f"\n max \n{df.max()}")
print(f"\n min \n{df.min()}")

print(f"\n describe \n{df.describe()}")