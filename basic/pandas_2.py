import pandas as pd
from pandas_1 import data

#dataset

# acess group of rows and colums
df=pd.DataFrame(data,index=['RowA','RowB','RowC','RowD',])
print(df)

print(df.loc['RowA','student'])