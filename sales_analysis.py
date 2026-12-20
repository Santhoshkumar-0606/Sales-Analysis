import os
import pandas as pd
import matplotlib.pyplot as plt

# Task 5: Data Analysis on CSV Files
# Prepared by: Santhosh Kumar R.

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "sales_data.csv")
CHART_DIR = os.path.join(BASE, "charts")
os.makedirs(CHART_DIR, exist_ok=True)

def main():
    df = pd.read_csv(CSV_FILE, parse_dates=["Order_Date"])
    print("\\nFIRST FIVE ROWS")
    print(df.head())
    print("\\nMISSING VALUES")
    print(df.isnull().sum())

    df = df.drop_duplicates().dropna(
        subset=["Order_Date", "Product", "Category", "Region", "Quantity", "Unit_Price"]
    )
    df["Sales"] = df["Quantity"] * df["Unit_Price"]

    print("\\nOVERALL SUMMARY")
    print(f"Total sales: Rs. {df['Sales'].sum():,.2f}")
    print(f"Total quantity sold: {df['Quantity'].sum()}")
    print(f"Number of records: {len(df)}")

    product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)
    category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    monthly_sales = df.groupby("Month")["Sales"].sum()

    print("\\nSALES BY PRODUCT\\n", product_sales)
    print("\\nSALES BY CATEGORY\\n", category_sales)
    print("\\nSALES BY REGION\\n", region_sales)
    print("\\nMONTHLY SALES\\n", monthly_sales)

    product_sales.plot(kind="bar", title="Sales by Product", ylabel="Sales (Rs.)", figsize=(8, 5))
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, "sales_by_product.png"))
    plt.close()

    category_sales.plot(kind="pie", autopct="%1.1f%%", title="Sales by Category", ylabel="", figsize=(7, 7))
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, "sales_by_category.png"))
    plt.close()

    region_sales.plot(kind="bar", title="Sales by Region", ylabel="Sales (Rs.)", figsize=(8, 5))
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, "sales_by_region.png"))
    plt.close()

    monthly_sales.plot(kind="line", marker="o", title="Monthly Sales Trend", ylabel="Sales (Rs.)", figsize=(8, 5))
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, "monthly_sales_trend.png"))
    plt.close()

    print("\\nKEY INSIGHTS")
    print("Top product:", product_sales.idxmax())
    print("Top category:", category_sales.idxmax())
    print("Top region:", region_sales.idxmax())
    print("Best month:", monthly_sales.idxmax())
    print("\\nCompleted! Charts are saved in the charts folder.")

if __name__ == "__main__":
    main()
