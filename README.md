# Data Cleaning Script

Python + pandas script to clean messy orders data.

## How to Run
pip install pandas
python clean_data.py

## What it cleans
- Dates -> YYYY-MM-DD format
- City spellings -> Kolkata, Mumbai, Delhi, Chennai
- Prices -> ₹ and , removed, converted to number
- Blank Quantity -> 1
- Status -> Delivered / Pending
- Exact duplicates removed

## Cleaning Report
Rows before: 6
Rows after: 4
Duplicates removed: 1
What changed: Dates standardized, City fixed, Price cleaned, Blank Quantity filled, Status standardized

Revenue by City (Delivered):
Kolkata: 3600
Mumbai: 850
