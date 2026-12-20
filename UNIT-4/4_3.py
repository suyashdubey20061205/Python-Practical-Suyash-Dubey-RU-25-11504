
# Unit 4 - Q4.3
# NumPy Numerical Weather/Sales Matrix

import numpy as np

# Create 120 random values
data = np.random.randint(100, 500, 120)

# Reshape into 30 days and 4 stores
matrix = data.reshape(30, 4)

# Insert invalid values
matrix = matrix.astype(float)
matrix[2, 1] = np.nan
matrix[10, 2] = np.nan
matrix[20, 0] = np.nan

print("Original 30x4 Matrix:")
print(matrix)

# Create masked array
masked = np.ma.masked_invalid(matrix)

# Replace invalid values with column-wise medians
medians = np.ma.median(masked, axis=0).filled(0)
rows, cols = np.where(np.isnan(matrix))

for i, j in zip(rows, cols):
    matrix[i, j] = medians[j]

print("\nMatrix After Replacing Invalid Values:")
print(matrix)

# Weekly view
weekly = matrix.reshape(3, 10, 4)

print("\nWeekly View Shape:", weekly.shape)

# Row-wise statistics
print("\nDaily Statistics:")
print("Daily Sum:", np.sum(matrix, axis=1))
print("Daily Mean:", np.mean(matrix, axis=1))
print("Daily Standard Deviation:", np.std(matrix, axis=1))

# Column-wise statistics
print("\nStore Statistics:")
print("Store Sum:", np.sum(matrix, axis=0))
print("Store Mean:", np.mean(matrix, axis=0))
print("Store Standard Deviation:", np.std(matrix, axis=0))

# Find maximum value and its position
print("\nMaximum Value:", np.max(matrix))
print("Maximum Position:", np.unravel_index(
    np.argmax(matrix), matrix.shape
))

# Extract first week and first store
print("\nFirst Week Data:")
print(weekly[0])

print("\nFirst Store Data:")
print(matrix[:, 0])

# Boolean indexing for outliers
threshold = np.percentile(matrix, 90)
outliers = matrix[matrix > threshold]

print("\n90th Percentile:", threshold)
print("Outliers:", outliers)

# Broadcasting: Normalize each store to percentage
normalized = (matrix / np.max(matrix, axis=0)) * 100

print("\nNormalized Matrix:")
print(normalized)

print("\nProgram Completed Successfully")
