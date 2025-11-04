import pandas as pd
import numpy as np

# Sample DataFrame
data = {'Category': ['Low', 'Medium', 'High', 'Medium', 'Low']}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

print("\nChoose the encoding mode:")
print("1. User input order")
print("2. Manual order (predefined in code)")

choice = input("Enter your choice (1 or 2): ")

# Function to encode based on a given order
def ordinal_encode(column, order_list):
    mapping = {cat: i for i, cat in enumerate(order_list)}
    return column.map(mapping)

if choice == '1':
    # User inputs the order
    unique_cats = df['Category'].unique()
    print(f"\nUnique categories found: {list(unique_cats)}")
    print("Enter categories in desired order, separated by commas:")
    order_input = input("Order: ")
    order = [x.strip() for x in order_input.split(',')]
    
elif choice == '2':
    # Manual order (you can change this)
    order = ['Low', 'Medium', 'High']
    print(f"\nUsing manual order: {order}")

else:
    print("Invalid choice. Defaulting to manual order.")
    order = ['Low', 'Medium', 'High']

# Perform encoding
df['Encoded'] = ordinal_encode(df['Category'], order)

print("\nOrdinal Encoded DataFrame:")
print(df)
