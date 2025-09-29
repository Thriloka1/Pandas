import pandas as pd

# series
s=pd.Series(["p","q","r","s","q"],dtype='category')
print(s)

# append category
s=s.cat.add_categories("t")
print(s)
# remove category
s=s.cat.remove_categories("p")
print(s)

data={
    "animal":["sheep","lion",'human'],
    "category":['herbivores','carnivores','omnivores']
}
df=pd.DataFrame(data,dtype='category')

# adding category and animal
df['category']=df['category'].cat.add_categories(['insectivores'])
df.loc[len(df)]=["bat","insectivores"]

# Re-cast to category (important!)
df["category"]=df["category"].astype('category')

# force remove
df["category"] = df["category"].cat.remove_categories(["omnivores"])
print(df)

# safe remove
df.loc[df["category"]=='omnivores','category']='herbivores'

df["category"]=df["category"].cat.remove_categories(['omnivores'])

print(df)