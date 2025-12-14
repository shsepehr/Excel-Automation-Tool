# CSV/Excel Automation Tool

## Description
Automates cleaning, merging, and formatting of CSV or Excel files.  
Ideal for repetitive data cleaning tasks in Excel or CSV files.

## Features
- Remove duplicate rows
- Fill missing values with default values
- Merge/rename columns automatically
- Output clean Excel or CSV files

## Installation
pip install -r requirements.txt


## Usage
1. Place your Excel file (`sample_input.xlsx`) in the folder  
2. Run:
main.py
3. Output:
- `sample_output.xlsx` → cleaned Excel file


## Example
Input Excel:

FirstName,LastName,Age,Salary
John,Doe,25,5000
Jane,Smith,30,6000
Jane,Smith,30,6000
Bob,,22,4500


Output Excel (`sample_output.xlsx`):


FullName,Age,Salary
John Doe,25,5000
Jane Smith,30,6000
Bob N/A,22,4500


## Tech Stack
- Python
- Pandas
- OpenPyXL


