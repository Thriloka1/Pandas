#pandas dataframe dtype attributes

import pandas as pd

#create dataframe
data={
    'Student':["amit","john","ram","josh"],
    'Rank':[1,3,5,7],
    'Marks':[30,20,40,50]

}


df=pd.DataFrame(data,index=['RowA','RowB','RowC','RowD',])
print(f"records\n{df}")

print(df.dtypes)


#pandas dataframe ndim attribute

print(f"\nndim {df.ndim}")
#pandas dataframe size attribute

print(f"\n size {df.size}")
#pandas dataframe shape as tuple attribute

print(f"\n size shape as tuple {df.shape}")

#pandas dataframe index as tuple attribute

print(f"\n {df.index}")


#pandas dataframe transpose attribute


print(f" transpose {df.T}")

#pandas dataframe head method


print(f" head {df.head()}")
print(f" head {df.head(2)}")

#pandas dataframe tail method


print(f" tail {df.tail()}")
print(f" tail {df.tail(2)}")