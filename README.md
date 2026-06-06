# sales-data-analysis
Sales Data Analysis Project This is your first mini portfolio project. The aim is to complete a realistic beginner analyst workflow: read a CSV, clean the data, transform it, group it, visualize it, and export a summary file. That mirrors the practical pandas workflow used in beginner data analysis projects and portfolio examples 

## Overview
An end-to-end data analysis project that cleans, groups, and visualizes sales data to identify revenue trends and top-performing products.

## Objective
Understand which products generate the most revenue and when sales peak throughout the month.

## Data
- Source: Sample sales CSV
- Format: CSV with columns (Date, Product, Revenue, Units)
- Size: 150 rows

## Tools & Technologies
- Python 3.9
- Pandas (data cleaning & grouping)
- Matplotlib (visualization)

## What I Did
1. Loaded the CSV using Pandas
2. Converted date strings to datetime objects
3. Cleaned missing values and formatted data
4. Grouped revenue by product and month
5. Created bar charts and line plots
6. Exported monthly summary to CSV

## Key Findings
- Laptop products generated $45,000 in total revenue
- March had the highest monthly sales: $15,200
- Top 3 products account for 68% of total revenue

## How to Use This Project
```bash
python sales_analysis.py
```

## Files
- `sales_analysis.py` - Main Python script
- `sales_data.csv` - Input data
- `monthly_summary.csv` - Aggregated results
- `README.md` - Project documentation

## Limitations
- Data is sample-based, not real transactions
- Only covers one product category
