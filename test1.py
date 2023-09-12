import pandas as pd
h=('AA', '2012-02-01',100,10.2)
s=pd.Series(h)
type(s)
print(s)


data = { 'name' : ['AA', 'IBM', 'GOOG'],'date' : ['2001-12-01', '2012-02-10', '2010-04-09'],'shares' : [100, 30, 90],'price' : [12.3, 10.3, 32.2]}
df = pd.DataFrame(data)
type(df)
df

df['owner'] = 'Unknown'
df
df.index = ['one', 'two', 'three']

df
df = df.set_index(['name'])

df
df['shares']

#acesso a linha usando indice nomeado
df.loc['AA']
print(df.loc['AA'])

df.loc[:,'date']
print(df.loc[:,'date'])

#acesso a linha usando indice inteiro
df.iloc[0]

del df['owner']
df

df.drop('shares', axis=1)