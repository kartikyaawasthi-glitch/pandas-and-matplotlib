# Importing necessary libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create a dataset using pandas
# Creating a simple dataset of students, their ages, and scores
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Emma', 'Frank', 'Grace', 'Hannah'],
    'Age': [23, 25, 22, 24, 23, 26, 27, 25],
    'Score': [85, 78, 92, 88, 76, 90, 95, 89]
}

# Creating a DataFrame from the dictionary
df = pd.DataFrame(data)

# Display the DataFrame
print("Dataset:\n", df)

# Step 2: Perform basic pandas functions
# Display basic statistics about the data
print("\nSummary Statistics:\n", df.describe())

# Display the first few rows
print("\nFirst 3 Rows:\n", df.head(3))

# Display data types
print("\nData Types:\n", df.dtypes)

# Step 3: Create visualizations

# Bar Plot: Student names vs. Scores
plt.figure(figsize=(8, 5))
plt.bar(df['Name'], df['Score'], color='skyblue')
plt.title('Bar Plot: Student Scores')
plt.xlabel('Student Name')
plt.ylabel('Score')
plt.show()

# Histogram: Distribution of Ages
plt.figure(figsize=(8, 5))
plt.hist(df['Age'], bins=5, color='lightgreen', edgecolor='black')
plt.title('Histogram: Age Distribution')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()

# Scatter Plot: Age vs. Score
plt.figure(figsize=(8, 5))
plt.scatter(df['Age'], df['Score'], color='orange')
plt.title('Scatter Plot: Age vs. Score')
plt.xlabel('Age')
plt.ylabel('Score')
plt.show()
