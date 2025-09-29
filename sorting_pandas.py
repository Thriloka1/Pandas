import pandas as pd

data={
    'id':[11,22,33],
    'student':["amit","john","jacob"],
    'roll':[101,102,103],
    'rank':[1,2,3],
    'marks':[90,80,70]
}

df=pd.DataFrame(data,index=['row a','row b','row c',])

# sort in ascending order

print(f"\n {df.sort_values(by=['rank'])}")


# sort in descending order

print(f"\n {df.sort_values(by=['marks'],ascending=False)}")