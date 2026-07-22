# Impact-of-Coupon-Treatment-and-Featured-Deal-Status-on-Sales-Outcomes
Overview

This project investigates how coupon treatment and featured deal status influence sales performance in group-buying promotions. Using Python, the study analyzes a retail coupon dataset to determine whether promotional strategies significantly affect Quantity Sold and Revenue, while controlling for other deal characteristics such as price, discount percentage, promotion length, coupon duration, limited supply, and Facebook likes.

The project combines exploratory data analysis (EDA), data visualization, correlation analysis, and multiple linear regression to generate business insights that can support marketing and pricing decisions.

🎯 Objectives
Analyze the impact of coupon treatment on sales performance.
Evaluate whether featured deals generate higher sales and revenue.
Explore relationships between promotional variables and sales outcomes.
Build regression models to estimate the effect of promotional strategies while controlling for other factors.
Generate actionable insights for marketing decision-making.
📊 Dataset
Observations: 710
Features: 13
Primary Outcome Variables:
Quantity Sold
Revenue
Key Explanatory Variables:
Treatment
Featured Status
Control Variables:
Price
Discount Percentage
Promotion Length
Coupon Duration
Limited Supply
Facebook Likes
Minimum Purchase Requirement

The dataset contains information on promotional campaigns and sales outcomes in a group-buying environment.

🛠️ Project Workflow
1. Data Exploration
Checked missing values
Verified duplicate records
Generated descriptive statistics
Examined categorical variable distributions
2. Exploratory Data Analysis
Distribution of Quantity Sold
Distribution of Revenue
Treatment-wise comparison
Featured vs Non-featured analysis
Combined Treatment × Featured comparison
Correlation Heatmap
3. Feature Engineering
Log transformation of:
Quantity Sold
Revenue
to address skewness before regression modelling.
4. Statistical Modelling
Built multiple Ordinary Least Squares (OLS) regression models to estimate the impact of promotional variables on:
Quantity Sold
Revenue
Models were estimated with and without Facebook Likes as a control variable.


📈 Key Findings
Coupon Treatment significantly increased both Quantity Sold and Revenue.
Featured deals outperformed non-featured deals in terms of sales performance.
Deals that were both treated and featured achieved the highest average sales and revenue.
Facebook Likes showed a positive relationship with both sales and revenue.
Log-transformed regression models provided a better framework for analysing skewed sales data.


📊 Visualizations
The project includes:
Distribution of Quantity Sold
Distribution of Revenue
Treatment vs Featured Bar Plot
Correlation Heatmap


These visualizations help understand customer response patterns and relationships between promotional variables and sales outcomes.


📚 Statistical Techniques
Descriptive Statistics
Exploratory Data Analysis (EDA)
Correlation Analysis
Log Transformation
Ordinary Least Squares (OLS) Regression
Multiple Linear Regression


🛠️ Technologies Used
Python
Pandas
NumPy
Matplotlib
Seaborn
Statsmodels


Jupyter Notebook
📂 Repository Structure
├── Data/
│   └── retailCoupon.csv
│
├── Notebook/
│   └── Coupon_Analysis.ipynb
│
├── Source_Code/
│   └── analysis.py
│
├── Report/
│   └── Research_Report.pdf
│
├── Images/
│   ├── Quantity_Distribution.png
│   ├── Revenue_Distribution.png
│   ├── Correlation_Heatmap.png
│   └── Treatment_vs_Featured.png
│
└── README.md


🚀 Skills Demonstrated
Data Cleaning
Exploratory Data Analysis (EDA)
Statistical Modelling
Multiple Linear Regression
Marketing Analytics
Business Analytics
Data Visualization
Hypothesis Testing
Feature Engineering
Python Programming


📌 Business Value

The findings suggest that well-designed promotional strategies can significantly improve sales performance. Businesses can use these insights to optimize coupon campaigns, improve promotional targeting, and maximize revenue through evidence-based marketing decisions.
