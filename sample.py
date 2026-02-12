import pandas as pd

# Create a simple dataset
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, 35, 40],
    "Salary": [50000, 60000, 70000, 80000]
}

# Convert dictionary to DataFrame
df = pd.DataFrame(data)

# Display the DataFrame
print("Full DataFrame:")
print(df)

# Show basic statistics
print("\nSummary Statistics:")
print(df.describe())

# Filter rows (Age greater than 30)
filtered_df = df[df["Age"] > 30]
print("\nPeople older than 30:")
print(filtered_df)

# Add a new column
df["Bonus"] = df["Salary"] * 0.10
print("\nDataFrame with Bonus column:")
print(df)
print(2+3)