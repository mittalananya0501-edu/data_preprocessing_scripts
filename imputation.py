import pandas as pd
import numpy as np

# Example data with some missing values
data = {
    'Age': [25, None, 30, 22, None],
    'Salary': [50000, 60000, None, 45000, 52000],
    'Gender': ['Male', 'Female', None, 'Male', 'Female']
}

df = pd.DataFrame(data)

print("Original data:")
print(df)

# Simple imputation function
def fill_missing(df, column, method='mean', value=None):
    """
    Fill missing values in a column.
    
    method: 'mean', 'median', 'mode', 'constant'
    value: value to use if method is 'constant'
    """
    if method == 'mean':
        if df[column].dtype in [int, float]:
            df[column] = df[column].fillna(df[column].mean())
        else:
            raise TypeError("Mean can only be applied to numeric columns")
    elif method == 'median':
        if df[column].dtype in [int, float]:
            df[column] = df[column].fillna(df[column].median())
        else:
            raise TypeError("Median can only be applied to numeric columns")
    elif method == 'mode':
        df[column] = df[column].fillna(df[column].mode()[0])
    elif method == 'constant':
        if value is None:
            raise ValueError("You must provide a value for constant imputation")
        df[column] = df[column].fillna(value)
    else:
        raise ValueError("Method must be 'mean', 'median', 'mode', or 'constant'")

# Apply imputation
fill_missing(df, 'Age', method='mean')
fill_missing(df, 'Salary', method='median')
fill_missing(df, 'Gender', method='mode')

print("\nImputed data:")
print(df)
