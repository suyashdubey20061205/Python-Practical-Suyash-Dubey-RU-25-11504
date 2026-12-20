
# Unit 5 - Q5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

# Create sales dataset
data = {
    'Order_ID': range(1, 16),
    'Date': ['2026-01-01', '2026-01-02', '2026-01-03',
             '2026-01-04', '2026-01-05', '2026-01-06',
             '2026-01-07', '2026-01-08', '2026-01-09',
             '2026-01-10', '2026-01-11', '2026-01-12',
             '2026-01-13', '2026-01-14', '2026-01-15'],
    'Region': ['North', 'South', 'East', 'West', 'North',
               'South', 'East', 'West', 'North', 'South',
               'East', 'West', 'North', 'South', 'East'],
    'Category': ['Electronics', 'Clothing', 'Food', 'Electronics',
                 'Clothing', 'Food', 'Electronics', 'Clothing',
                 'Food', 'Electronics', 'Clothing', 'Food',
                 'Electronics', 'Clothing', 'Food'],
    'Product': ['Mobile', 'Shirt', 'Rice', 'Laptop', 'Jeans',
                'Wheat', 'Tablet', 'Shoes', 'Sugar', 'Mobile',
                'Shirt', 'Rice', 'Laptop', 'Jeans', 'Sugar'],
    'Units_Sold': [2, 5, 10, 1, np.nan, 8, 3, 4, 6, 2,
                   7, 5, 1, 3, 9],
    'Unit_Price': [20000, 500, 100, 50000, 1200, np.nan,
                   15000, 2000, 50, 20000, 500, 100,
                   50000, 1200, 50]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Dataset:")
print(df)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Fill missing numerical values with median
df['Units_Sold'] = df['Units_Sold'].fillna(
    df['Units_Sold'].median()
)

df['Unit_Price'] = df['Unit_Price'].fillna(
    df['Unit_Price'].median()
)

# Fill missing categorical values with mode
df['Region'] = df['Region'].fillna(
    df['Region'].mode()[0]
)

# Calculate total sales using Series arithmetic
df['Total_Sales'] = df['Units_Sold'] * df['Unit_Price']

print("\nCleaned Dataset:")
print(df)

# Display using loc
print("\nUsing loc:")
print(df.loc[0:4, ['Product', 'Total_Sales']])

# Display using iloc
print("\nUsing iloc:")
print(df.iloc[0:5, 0:4])

# Group by Region
print("\nRegion-wise Summary:")
print(df.groupby('Region')['Total_Sales'].agg(
    ['sum', 'mean', 'count']
))

# Group by Category
print("\nCategory-wise Summary:")
print(df.groupby('Category')['Total_Sales'].agg(
    ['sum', 'mean', 'count']
))

# Statistical description
print("\nStatistical Description:")
print(df.describe())

print("\nData Cleaning Completed!")
