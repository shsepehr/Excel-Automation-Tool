
"""


@author: Sepehr
"""

import pandas as pd
import os

# Load Excel file
input_file = "sample_input.xlsx"
df = pd.read_excel(input_file)

# Create output folder
output_folder = "output"
os.makedirs(output_folder, exist_ok=True)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df = df.fillna("N/A")

# Merge FirstName and LastName into FullName
if "FullName" not in df.columns and "FirstName" in df.columns and "LastName" in df.columns:
    df["FullName"] = df["FirstName"] + " " + df["LastName"]
    # Drop original columns
    df = df.drop(columns=["FirstName", "LastName"])

# Save cleaned file
output_file = os.path.join(output_folder, "sample_output.xlsx")
df.to_excel(output_file, index=False)
print(f"Excel file cleaned and saved as {output_file}")
