# -*- coding: utf-8 -*-
"""
Created on Mon Jul  7 17:00:50 2025

@author: Rubby
"""
import os

if not os.path.exists('images'):
    os.makedirs('images')

import pandas as pd  # Import pandas for data manipulation and analysis
import numpy as np  # Import numpy for numerical computations
import matplotlib.pyplot as plt  # Import matplotlib for creating visualizations
import seaborn as sns  # Import seaborn for enhanced statistical visualizations

# Load the dataset
real_estate = 'Real_Estate_Sales_2001-2022_GL.csv'  # Specify the path to the real estate sales CSV file
df_real_estate = pd.read_csv(real_estate, parse_dates=['Date Recorded'])  # Read CSV into a DataFrame, parsing 'Date Recorded' as a datetime object
df_real_estate.head()  # Display the first 5 rows to inspect the data structure
df_real_estate.info()  # Show dataset info including column names, data types, and non-null counts

# Describe the dataset
num_variables = len(df_real_estate.columns)  # Count the total number of columns in the dataset
data_types = df_real_estate.dtypes  # Retrieve the data types of each column
num_observations = len(df_real_estate)  # Count the total number of rows in the dataset
missing_values = df_real_estate.isnull().sum()  # Calculate the number of missing values per column

# Display original dataset characteristics
print(num_variables, ' No. of Columns', '\n')  # Print the number of columns in the original dataset
print(num_observations, ' No. of Rows', '\n')  # Print the number of rows in the original dataset
print(data_types, '\n')  # Print the data types of each column
print(missing_values, ' No. of null values', '\n')  # Print the count of missing values per column

# DATA CLEAN UP
# Remove columns with a lot of missing data
columns_to_drop = ['Non Use Code', 'Assessor Remarks', 'OPM remarks', 'Location']  # List columns with high missing values to be removed
df_real_estate_cleaned = df_real_estate.drop(columns=columns_to_drop)  # Drop the specified columns from the DataFrame
# Remove rows with null values
df_real_estate_cleaned = df_real_estate_cleaned.dropna()  # Remove all rows containing any null values
# Remove rows where 'List Year' < 2012
df_real_estate_cleaned = df_real_estate_cleaned[df_real_estate_cleaned['List Year'] > 2012]  # Filter out rows where List Year is before 2013
df_real_estate_cleaned.dropna(subset=['Sales Ratio'], inplace=True)  # Ensure no null values remain in the 'Sales Ratio' column
#df_real_estate_cleaned = df_real_estate_cleaned[df_real_estate_cleaned['Assessed Value'] > 0]  # (Commented) Filter out rows where Assessed Value is 0 or less
#df_real_estate_cleaned['Sales Ratio'] = df_real_estate_cleaned['Sale Amount'] / df_real_estate_cleaned['Assessed Value']  # (Commented) Calculate Sales Ratio as Sale Amount divided by Assessed Value

# Describe cleaned dataset
num_variables = len(df_real_estate_cleaned.columns)  # Count the number of columns in the cleaned dataset
data_types = df_real_estate_cleaned.dtypes  # Retrieve the data types of each column in the cleaned dataset
num_observations = len(df_real_estate_cleaned)  # Count the number of rows in the cleaned dataset
missing_values = df_real_estate_cleaned.isnull().sum()  # Calculate the number of missing values per column in the cleaned dataset

# Display cleaned dataset characteristics
print(num_variables, ' No. of Columns', '\n')  # Print the number of columns in the cleaned dataset
print(num_observations, ' No. of Rows', '\n')  # Print the number of rows in the cleaned dataset
print(data_types, '\n')  # Print the data types of each column in the cleaned dataset
print(missing_values, ' No. of null values', '\n')  # Print the count of missing values per column in the cleaned dataset

descriptive_stats = df_real_estate_cleaned.describe()  # Generate descriptive statistics (mean, std, min, max, etc.) for numerical columns
print(descriptive_stats, 'Descriptive statistics')  # Print the descriptive statistics
# See the unique categorical values
print("Unique Property Types:")  # Print header for unique Property Type values
print(df_real_estate_cleaned['Property Type'].unique())  # Display unique values in the Property Type column
print("\nUnique Residential Types:")  # Print header for unique Residential Type values
print(df_real_estate_cleaned['Residential Type'].unique())  # Display unique values in the Residential Type column
print("\nUnique Towns:")  # Print header for unique Town values
print(df_real_estate_cleaned['Town'].unique())  # Display unique values in the Town column

# Descriptive statistics for Categorical Variable
cat_vars = ['Property Type', 'Residential Type', 'Town']  # Define the categorical variables to analyze
# Create binary columns for one category per variable
df_real_estate_cleaned['Property_Type_Residential'] = df_real_estate_cleaned['Property Type'].map({'Residential': 1})  # Create binary column: 1 if Property Type is 'Residential', else NaN
df_real_estate_cleaned['Residential_Type_Single_Family'] = df_real_estate_cleaned['Residential Type'].map({'Single Family': 1})  # Create binary column: 1 if Residential Type is 'Single Family', else NaN
df_real_estate_cleaned['Town_Hartford'] = df_real_estate_cleaned['Town'].map({'Hartford': 1})  # Create binary column: 1 if Town is 'Hartford', else NaN
# Create a DataFrame with binary columns
cat_data = df_real_estate_cleaned[['Property_Type_Residential', 'Residential_Type_Single_Family', 'Town_Hartford']]  # Select the binary columns for analysis
freq = cat_data.sum()  # Calculate the frequency of each category (sum of 1s in each binary column)
total_rows = len(df_real_estate_cleaned)  # Get the total number of rows for percentage calculation
pct = cat_data.sum() / total_rows * 100  # Calculate the percentage of each category (frequency / total rows * 100)
# Create summary DataFrame
summary = pd.DataFrame({
    'Frequency': freq,
    'Percentage (%)': pct
})  # Create a DataFrame to display frequency and percentage of each category
# Display results
print("Frequency and Percentage of Selected Categories:")  # Print header for the summary
print(summary)  # Display the summary DataFrame with frequency and percentage

# DATA VISUALIZATIONS
# Bar Chart of Property Type
sns.countplot(x='Property Type', data=df_real_estate_cleaned, order=df_real_estate_cleaned['Property Type'].value_counts().index)
plt.title('Count of Sales by Property Type')
plt.xlabel('Property Type')
plt.ylabel('Count')
plt.savefig('images/count_sales_by_property_type.png')  # <--- Save here
plt.show()

# 1. Quantitative vs Quantitative
# Correlation heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(df_real_estate_cleaned[['Sale Amount', 'Assessed Value', 'Sales Ratio']].corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Matrix")
plt.savefig('images/correlation_matrix.png')  # <--- Save here
plt.show()

# Scatter Plot: Assessed Value vs. Sale Amount
sns.scatterplot(data=df_real_estate_cleaned, x='Assessed Value', y='Sale Amount')
plt.title("Assessed Value vs. Sale Amount")
plt.xlabel("Assessed Value ($)")
plt.ylabel("Sale Amount ($)")
plt.savefig('images/scatter_assessed_vs_sale.png')  # <--- Save here
plt.show()

# Line Plot: Sale Amount vs. Assessed Value by List Year
df_yearly = df_real_estate_cleaned.groupby('List Year')[['Sale Amount', 'Assessed Value']].mean()
df_yearly.plot(secondary_y='Assessed Value', figsize=(9,7))
plt.title('Sale Amount vs. Assessed Value by List Year')
plt.xlabel('List Year')
plt.ylabel('Sale Amount ($)')
plt.savefig('images/lineplot_sale_vs_assessed_by_year.png')  # <--- Save here
plt.show()

# 2. Categorical vs Categorical
# Count Plot: Property Type vs. Residential Type
sns.countplot(data=df_real_estate_cleaned, x='Property Type', hue='Residential Type')
plt.title("Distribution of Property Type by Residential Type")
plt.xlabel("Property Type")
plt.ylabel("Count")
plt.legend(title="Residential Type")
plt.savefig('images/count_property_vs_residential_type.png')  # <--- Save here
plt.show()

# 3. Quantitative vs Categorical
# Box Plot: Sale Amount by Property Type 
sns.boxplot(data=df_real_estate_cleaned, x='Property Type', y='Sale Amount')
plt.title("Sale Amount Distribution by Property Type")
plt.xlabel("Property Type")
plt.ylabel("Sale Amount ($)")
plt.savefig('images/boxplot_sale_amount_by_property_type.png')  # <--- Save here
plt.show()

# Bar Plot: Mean Sale Amount by List Year
year_pivot = df_real_estate_cleaned.pivot_table(values='Sale Amount', index='List Year', aggfunc='mean')
year_pivot.plot(kind='bar')
plt.title("Mean Sale Amount by List Year")
plt.xlabel("List Year")
plt.ylabel("Mean Sale Amount ($)")
plt.savefig('images/bar_mean_sale_amount_by_list_year.png')  # <--- Save here
plt.show()

# Bar Plot: Median Sale Amount by Property Type
property_pivot = df_real_estate_cleaned.pivot_table(values='Sale Amount', index='Property Type', aggfunc='median')
property_pivot.plot(kind='bar')
plt.title("Median Sale Amount by Property Type")
plt.xlabel("Property Type")
plt.ylabel("Median Sale Amount ($)")
plt.savefig('images/bar_median_sale_amount_by_property_type.png')  # <--- Save here
plt.show()

# Bar Plot: Mean Sale Amount by Top 10 Towns
top_towns = df_real_estate_cleaned['Town'].value_counts().head(10).index
town_pivot = df_real_estate_cleaned[df_real_estate_cleaned['Town'].isin(top_towns)].pivot_table(values='Sale Amount', index='Town', aggfunc='mean')
town_pivot.plot(kind='bar')
plt.title("Mean Sale Amount by Top 10 Towns")
plt.xlabel("Town")
plt.ylabel("Mean Sale Amount ($)")
plt.savefig('images/bar_mean_sale_amount_top10_towns.png')  # <--- Save here
plt.show()

# Time-based visualizations
# Line Plot: Number of Sales Over Time
df_real_estate_cleaned['YearMonth'] = df_real_estate_cleaned['Date Recorded'].dt.to_period('M')
monthly_sales = df_real_estate_cleaned.groupby('YearMonth').size()
monthly_sales.plot()
plt.title('Monthly Sales Trends Over Time')
plt.xlabel('Date')
plt.ylabel('Number of Sales')
plt.savefig('images/lineplot_monthly_sales_trends.png')  # <--- Save here
plt.show()

# Line Plot: Average Sale Amount by List Year
avg_sale_by_year = df_real_estate_cleaned.groupby('List Year')['Sale Amount'].mean()
avg_sale_by_year.plot(marker='o')
plt.title('Average Sale Amount by List Year')
plt.xlabel('List Year')
plt.ylabel('Average Sale Amount')
plt.grid(True)
plt.savefig('images/lineplot_avg_sale_amount_by_year.png')  # <--- Save here
plt.show()

# REVIEWING THE DISTRIBUTION AND IDENTIFYING OUTLIERS FOR VARIABLES
# 1. Sale Amount
df = df_real_estate_cleaned[['Sale Amount']]
df['Sale Amount'].plot(kind='hist', bins=50)
plt.savefig('images/histogram_sale_amount.png')  # <--- Save here
print('Skewness =', round(df['Sale Amount'].skew(), 2))
print('Kurtosis =', round(df['Sale Amount'].kurt(), 2))
import scipy.stats as stats
print('Skewness test p-value:', round(stats.skewtest(df['Sale Amount']).pvalue, 4))
print('Kurtosis test p-value:', round(stats.kurtosistest(df['Sale Amount']).pvalue, 4))
sd = df['Sale Amount'].std()
print('Standard Deviation =', round(sd, 2))
print(df[df['Sale Amount'] > (sd * 3)])
print(df[df['Sale Amount'] < (-sd * 3)])
outliers = df[(df['Sale Amount'] < (-3 * sd)) | (df['Sale Amount'] > (3 * sd))]
plt.scatter(x=outliers.index, y=outliers['Sale Amount'])
plt.title('Outliers in Sale Amount')
plt.xticks(rotation=45)
plt.savefig('images/scatter_outliers_sale_amount.png')  # <--- Save here
plt.show()

# 2. Assessed Value
df = df_real_estate_cleaned[['Assessed Value']]
df['Assessed Value'].plot(kind='hist', bins=50)
plt.savefig('images/histogram_assessed_value.png')  # <--- Save here
print('Skewness =', round(df['Assessed Value'].skew(), 2))
print('Kurtosis =', round(df['Assessed Value'].kurt(), 2))
print('Skewness test p-value:', round(stats.skewtest(df['Assessed Value']).pvalue, 4))
print('Kurtosis test p-value:', round(stats.kurtosistest(df['Assessed Value']).pvalue, 4))
sd = df['Assessed Value'].std()
print('Standard Deviation =', round(sd, 2))
print(df[df['Assessed Value'] > (sd * 3)])
print(df[df['Assessed Value'] < (-sd * 3)])
outliers = df[(df['Assessed Value'] < (-3 * sd)) | (df['Assessed Value'] > (3 * sd))]
plt.scatter(x=outliers.index, y=outliers['Assessed Value'])
plt.title('Outliers in Assessed Value')
plt.xticks(rotation=45)
plt.savefig('images/scatter_outliers_assessed_value.png')  # <--- Save here
plt.show()

# 3. Sales Ratio
df = df_real_estate_cleaned[['Sales Ratio']]
df['Sales Ratio'].plot(kind='hist', bins=50)
plt.savefig('images/histogram_sales_ratio.png')  # <--- Save here
print('Skewness =', round(df['Sales Ratio'].skew(), 2))
print('Kurtosis =', round(df['Sales Ratio'].kurt(), 2))
print('Skewness test p-value:', round(stats.skewtest(df['Sales Ratio']).pvalue, 4))
print('Kurtosis test p-value:', round(stats.kurtosistest(df['Sales Ratio']).pvalue, 4))
sd = df['Sales Ratio'].std()
print('Standard Deviation =', round(sd, 2))
print(df[df['Sales Ratio'] > (sd * 3)])
print(df[df['Sales Ratio'] < (-sd * 3)])
outliers = df[(df['Sales Ratio'] < (-3 * sd)) | (df['Sales Ratio'] > (3 * sd))]
plt.scatter(x=outliers.index, y=outliers['Sales Ratio'])
plt.title('Outliers in Sales Ratio')
plt.xticks(rotation=45)
plt.savefig('images/scatter_outliers_sales_ratio.png')  # <--- Save here
plt.show()
