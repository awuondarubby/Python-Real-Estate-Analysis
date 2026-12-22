# Connecticut Real Estate Sales Analysis | Python

**Python | pandas | NumPy | Matplotlib | seaborn | Exploratory Data Analysis**

## Business objective

Analyze property sales to identify pricing trends, market segments, geographic differences and potential assessment discrepancies that may inform market research and property valuation decisions.

## Data

[Connecticut Real Estate Sales 2001–2022 (Open Data)](https://data.ct.gov/Property-Data/Real-Estate-Sales-2001-2022-GL/5mzw-sjtu). The original CSV is not stored in this repository because of its size. The Python script removes columns with high missingness, drops incomplete rows and limits the analysis to list years after 2012.

## Approach

- Inspect data types, missing values, row counts and descriptive statistics.
- Clean and filter property-level sales records with pandas.
- Compare transaction counts, mean and median prices by property type, residential type and town.
- Examine assessment values and sale amounts, along with price distributions and sales-ratio variation.
- Visualize year-by-year and monthly trends.

## Key insights

Sales prices and transaction counts vary substantially across property categories and towns. The historical analysis also highlights rising average prices in the analyzed years and substantial variability in sales ratios. Very large transactions and sales-ratio outliers can skew averages, so comparisons should consider medians, sample selection and outliers.

## Selected visualizations

![Average sale amount by list year](images/lineplot_avg_sale_amount_by_year.png)

![Median sale amount by property type](images/bar_median_sale_amount_by_property_type.png)

## Files and reproduction

- [Real-Estate-Python-Analysis.py](Real-Estate-Python-Analysis.py): data cleaning, EDA and charts.
- [images/](images/): saved visualizations.

Download the source CSV, save it as Real_Estate_Sales_2001-2022_GL.csv in the repository root, and install pandas, numpy, matplotlib and seaborn. Run the Python script from the repository root; the charts are saved in images/.

See the [complementary R analysis](https://github.com/awuondarubby/real-estate-sales-analysis) for a different cleaning and aggregation approach. The samples and variable transformations differ, so numerical results should not be treated as directly interchangeable.

**Author:** Awuonda Rubby
