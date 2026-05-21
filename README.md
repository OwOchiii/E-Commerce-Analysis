# E-Commerce Analysis

This repository contains a quick analytical script and notebook for analyzing an online retail dataset, specifically focusing on general cleaning and calculating top metrics such as revenue by country.

## Dataset
The project analyzes the `Online Retail.xlsx` dataset, which typically contains transactional e-commerce data including invoices, products, quantities, prices, and customer IDs. 

## Contents
* `online_retail_analysis.py`: A Python script that:
  - Loads a 10% sample of the data to speed up analysis.
  - Cleans data (handles missing IDs, drops canceled orders/returns, filters out invalid rows).
  - Calculates `Revenue` (`Quantity * UnitPrice`).
  - Summarizes the Top 10 Countries by Total Revenue.
  - Generates a bar plot of the top countries and saves it.
* `online_retail_analysis_1.ipynb`: An interactive Jupyter Notebook version for exploratory data analysis (EDA).
* `top10_countries_revenue.png`: The output chart representing the findings of the Python script.
* `Online Retail.xlsx`: Provide your own copy of the dataset here.

## Requirements
Make sure you have Python installed, along with the following libraries:
- `pandas`
- `matplotlib`
- `seaborn`
- `openpyxl` (required for Pandas to read Excel files)

You can install them via pip:
```bash
pip install pandas matplotlib seaborn openpyxl
```

## How to Run

1. Place your `Online Retail.xlsx` file in the same directory.
2. To run the analysis script:
```bash
python online_retail_analysis.py
```
This will print out intermediate cleaning stats, show the top 10 countries in the terminal, and generate `top10_countries_revenue.png`.
3. Alternatively, open `online_retail_analysis_1.ipynb` using Jupyter Notebook or JupyterLab to interact with the code step-by-step.

Project link: https://roadmap.sh/projects/ecommerce-data-analysis
