import pandas as pd
import numpy as np

data = {'Color': ['Red', 'Blue', 'Green', 'Red', 'Blue']}
df = pd.DataFrame(data)

categories = df['Color'].unique()
print("Unique categories:", categories)

one_hot = pd.DataFrame()

for category in categories:
 
    one_hot[category] = (df['Color'] == category).astype(int)

df_encoded = pd.concat([df, one_hot], axis=1)

print("\nOriginal DataFrame:")
print(df)
print("\nOne-Hot Encoded DataFrame:")
print(df_encoded)
