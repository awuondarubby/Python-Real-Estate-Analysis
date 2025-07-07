# -*- coding: utf-8 -*-
"""
Created on Mon Jul  7 17:36:49 2025

@author: Rubby
"""

# Connecticut Real Estate Analysis

## Project Overview

This project analyzes real estate sales data in Connecticut from 2001 to 2022. The analysis reveals market trends, property price patterns, and transaction behaviors using Python and R programming.

## Dataset

The dataset `Real_Estate_Sales_2001-2022_GL.csv` is **not included** in this repository due to its size and privacy considerations.

You can download the dataset from the Connecticut open data portal:  
[Real Estate Sales 2001-2022 - CT Open Data](https://data.ct.gov/Property-Data/Real-Estate-Sales-2001-2022-GL/5mzw-sjtu)

After downloading, please place the CSV file in the project directory before running the analysis script.

## Analysis Summary

### Key Findings

- **Property Types and Sale Amounts:** Residential and Single Family properties dominate the market with higher average sale prices ($470,740 and $373,408 respectively), while Two Family and Three Family properties are more affordable, often located in towns like Bridgeport.

- **Assessed Values and Sale Amounts:** Assessed property values have a mild positive correlation (0.13) with sale amounts. However, sale prices are influenced by various factors beyond assessed values.

- **Sales Ratio:** The Sales Ratio shows extreme variability, ranging from zero to over 240,000. The average Sales Ratio is approximately 1.73, indicating that some sales exceed assessed property values significantly.

- **Trends Over Time:** Sale amounts have steadily increased since 2013, with average prices rising from around $350,000 in 2013 to $500,000 in 2022. Monthly sales trends also show seasonal fluctuations.

- **Town-Specific Insights:** Greenwich stands out with the highest average sale amounts (peaking at $2 million), followed by Fairfield, Stamford, and New Haven.

### Storytelling

Connecticut’s real estate market exhibits broad diversity in property types and values. Residential and Single Family homes are most preferred, while more affordable multi-family homes serve different market segments. The sales prices are only partially related to assessed values, highlighting the complexity of factors influencing real estate transactions. The market has shown steady growth over the last decade, with specific towns like Greenwich representing high-value hubs.

## How to Run the Analysis

1. Download the dataset and place it in the project directory.
2. Run the Python script (`real_estate_analysis.py`) in Spyder or your preferred Python IDE.
3. The script performs data cleaning, exploratory data analysis, and generates visualizations saved to the `images` folder.
4. Review the generated charts and console output for detailed insights.

## Additional Notes

- This project represents a main semester analysis, with additional analysis performed in R to validate and extend findings.
- Visualizations include correlation heatmaps, scatter plots, time series, and distribution histograms.
- Outliers and distribution characteristics were carefully examined to understand market anomalies.

---

Thank you for exploring this Connecticut real estate data analysis project! Feel free to reach out if you have questions or suggestions.

