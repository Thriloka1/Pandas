# columns in the two data frames can be different

import pandas as pd

data1={
    'id':[101,201,301,401],
    'student':['raj','ram','rkesh','ramu'],
    'roll':[11,12,13,14]
}


data2={
    'rank':[1,2,3,4],
    'marks':[99,98,97,96]
}


df1=pd.DataFrame(data1)
df2=pd.DataFrame(data2)
print(f"\n {df1}")
print(f"\n {df2}")

print(f"{df1.join(df2)}")