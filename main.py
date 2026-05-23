import pandas as pd
# Create a DataFrame with sample data
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, 35, 40],
    "Salary": [50000, 60000, 70000, 80000]
}

df = pd.DataFrame(data)
# Display the DataFrame
print("Original DataFrame:")
print(df)
# Calculate the average salary
average_salary = df["Salary"].mean()
print("\nAverage Salary:", average_salary)

# Add a new column for Bonus (10% of Salary)
df["Bonus"] = df["Salary"] * 0.10
print("\nDataFrame with Bonus column:")
print(df)

# Filter employees earning more than 60,000
high_earners = df[df["Salary"] > 60000]
print("\nEmployees with Salary > 60,000:")
print(high_earners)

# Save the DataFrame to a CSV file
df.to_csv("employee_data.csv", index=False)
print("\nDataFrame saved to 'employee_data.csv'")
