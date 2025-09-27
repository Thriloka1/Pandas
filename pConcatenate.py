# need same columns in bath data frames
import pandas as pd

data1={
    'id':[101,201,301,401],
    'student':['raj','ram','rkesh','ramu'],
    'roll':[11,12,13,14]
}

data2={
    'id':[501,601,701,801],
    'student':['raju','ramu','rakesh','ramesh'],
    'roll':[111,112,113,114]
}

df1=pd.DataFrame(data1)
df2=pd.DataFrame(data2)

print(f"\n concatinate\n {pd.concat([df1,df2])}")