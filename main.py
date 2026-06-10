import numpy as np
import pandas as pd

# Create a NumPy array of 20 numbers and find the mean.
my_number = np.array(
    [
        10,
        15,
        20,
        25,
        30,
        35,
        40,
        45,
        50,
        55,
        60,
        65,
        70,
        75,
        80,
        85,
        90,
        95,
        100,
        105,
    ]
)
print("Mean = ", np.mean(my_number))

# Create a 5×5 matrix and find its transpose.
my_martix = np.array(
    [
        [1, 2, 3, 4, 5],
        [6, 7, 8, 9, 10],
        [11, 12, 13, 14, 15],
        [16, 17, 18, 19, 20],
        [21, 22, 23, 24, 25],
    ]
)
print("Originial Matrix:", my_martix)
print("Transpose:", my_martix.T)

# Create a DataFrame of 10 students.
my_data = {
    "Name": [
        "Abel",
        "Hana",
        "Robel",
        "Sara",
        "Michael",
        "Ruth",
        "Dawit",
        "Beti",
        "Samuel",
        "Helen",
    ],
    "Age": [20, 21, 19, 22, 20, 21, 23, 20, 22, 19],
    "Department": ["CS", "SW", "CS", "IT", "SW", "CS", "IT", "SW", "CS", "IT"],
    "Year": [3, 4, 2, 3, 4, 2, 4, 3, 2, 4],
}
my_df = pd.DataFrame(my_data)
print(my_df)

# Add a CGPA column.
my_df["CGPA"] = [3.5, 3.8, 3.2, 3.9, 3.6, 3.7, 3.4, 3.9, 3.3, 3.1]
print(my_df)

# Find the highest CGPA.
highest = my_df["CGPA"].max()
print(my_df[my_df["CGPA"] == highest])

# Find the lowest CGPA.
lowest = my_df["CGPA"].min()
print(my_df[my_df["CGPA"] == lowest])

# Display only student names.
print(my_df["Name"])

# Rename a column.
my_df.rename(columns={"Department": "Major"}, inplace=True)
print(my_df)

# delete a column.
my_df.drop("Age", axis=1, inplace=True)
print(my_df)

# Save the DataFrame to CSV.
my_df.to_csv("student_data", index=False, encoding="utf-8-sig")
print("✓ File saved!")
