# Retail Sales Analysis & Visualization Project

### Project Overview

This project analyzes a retail sales dataset to identify key trends and insights. Using Python and data science libraries like Pandas, Matplotlib, and Seaborn, the script processes sales data and generates visualizations to answer key business questions related to monthly performance, category-wise sales, and regional distribution.

### Dataset

[cite_start]The project uses the `retail_sales.csv` dataset, which contains the following columns:
* [cite_start]`Month`: The month of the sales record (from Jan 2023 to Dec 2024).
* [cite_start]`Sales`: The total sales amount for that month.
* [cite_start]`Category`: The product category (Electronics, Grocery, Fashion).
* [cite_start]`Region`: The sales region (North, South, East, West).

### Key Analyses & Visualizations

The script performs several analyses and generates the following visualizations:

1.  **Monthly Sales Trend**: A line chart that visualizes the overall sales performance over the 24-month period, helping to identify seasonal patterns or growth trends.
2.  **Average Sales by Category**: A bar chart that compares the mean sales figures across different product categories (Electronics, Grocery, and Fashion) to determine which categories are most profitable on average.
3.  **Sales Distribution by Region**: A box plot that shows the distribution of sales data for each region, highlighting the median, quartiles, and potential outliers in regional performance.

### Technologies Used

* **Python**: Core programming language for data analysis.
* **Pandas**: For data loading, manipulation, and cleaning.
* **Matplotlib & Seaborn**: For creating high-quality, insightful data visualizations.

### How to Run This Project

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/your-repository-name.git](https://github.com/your-username/your-repository-name.git)
    ```
2.  **Navigate to the project directory:**
    ```bash
    cd your-repository-name
    ```
3.  **Install the required libraries:**
    ```bash
    pip install pandas matplotlib seaborn
    ```
4.  **Ensure `retail_sales.csv` is in the same directory.**
5.  **Run the script:**
    ```bash
    python Retail_Sales_Insights_Project.py
    ```
The script will print a summary of the dataset to the console and display the three visualizations in separate windows.