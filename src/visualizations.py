
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "outputs" / "cleaned_supermarket_sales.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "charts"

# Chart style
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["figure.dpi"] = 120


def load_data():
    """Load cleaned supermarket sales data."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            "Cleaned dataset not found. Run data_cleaning.py first."
        )

    return pd.read_csv(INPUT_FILE)


def save_chart(filename):
    """Save the current chart."""

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, bbox_inches="tight")
    plt.close()

    print(f"Chart saved: {filename}")


def create_visualizations(df):
    """Generate all supermarket sales charts."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("\n========== GENERATING SALES CHARTS ==========")

    # 1. Sales by Branch
    branch_sales = df.groupby("Branch")["Sales"].sum().sort_values(
        ascending=False
    )

    sns.barplot(x=branch_sales.index, y=branch_sales.values)
    plt.title("Total Sales by Branch")
    plt.xlabel("Branch")
    plt.ylabel("Total Sales")
    save_chart("sales_by_branch.png")

    # 2. Sales by Product Line
    product_sales = df.groupby("Product line")["Sales"].sum().sort_values(
        ascending=False
    )

    sns.barplot(x=product_sales.values, y=product_sales.index)
    plt.title("Sales by Product Category")
    plt.xlabel("Total Sales")
    plt.ylabel("Product Category")
    save_chart("sales_by_product.png")

    # 3. Sales by Payment Method
    payment_sales = df.groupby("Payment")["Sales"].sum().sort_values(
        ascending=False
    )

    sns.barplot(x=payment_sales.index, y=payment_sales.values)
    plt.title("Sales by Payment Method")
    plt.xlabel("Payment Method")
    plt.ylabel("Total Sales")
    save_chart("sales_by_payment.png")

    # 4. Sales by Customer Type
    customer_sales = df.groupby("Customer type")["Sales"].sum()

    plt.figure()
    plt.pie(
        customer_sales.values,
        labels=customer_sales.index,
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Sales by Customer Type")
    save_chart("sales_by_customer_type.png")

    # 5. Sales by Gender
    gender_sales = df.groupby("Gender")["Sales"].sum()

    plt.figure()
    plt.pie(
        gender_sales.values,
        labels=gender_sales.index,
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Sales by Gender")
    save_chart("sales_by_gender.png")

    # 6. Average Rating by Branch
    branch_rating = df.groupby("Branch")["Rating"].mean().sort_values(
        ascending=False
    )

    sns.barplot(x=branch_rating.index, y=branch_rating.values)
    plt.title("Average Customer Rating by Branch")
    plt.xlabel("Branch")
    plt.ylabel("Average Rating")
    save_chart("rating_by_branch.png")

    # 7. Product Quantity
    product_quantity = df.groupby("Product line")["Quantity"].sum().sort_values(
        ascending=False
    )

    sns.barplot(x=product_quantity.values, y=product_quantity.index)
    plt.title("Quantity Sold by Product Category")
    plt.xlabel("Quantity Sold")
    plt.ylabel("Product Category")
    save_chart("product_quantity.png")

    # 8. Daily Sales Trend
    daily_df = df.copy()
    daily_df["Date"] = pd.to_datetime(
        daily_df["Date"], errors="coerce"
    )

    daily_sales = daily_df.groupby("Date")["Sales"].sum().sort_index()

    plt.figure()
    plt.plot(daily_sales.index, daily_sales.values, marker="o")
    plt.title("Daily Sales Trend")
    plt.xlabel("Date")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    save_chart("daily_sales_trend.png")

    # 9. Peak Shopping Hours
    time_df = df.copy()
    time_df["Time"] = pd.to_datetime(
        time_df["Time"], format="%H:%M:%S", errors="coerce"
    )
    time_df["Hour"] = time_df["Time"].dt.hour

    hourly_sales = time_df.groupby("Hour")["Invoice ID"].nunique()

    plt.figure()
    sns.barplot(x=hourly_sales.index, y=hourly_sales.values)
    plt.title("Transactions by Shopping Hour")
    plt.xlabel("Hour of Day (24-hour format)")
    plt.ylabel("Number of Transactions")
    save_chart("peak_shopping_hours.png")

    # 10. Branch Performance
    branch_performance = df.groupby("Branch").agg(
        Total_Sales=("Sales", "sum"),
        Total_Quantity=("Quantity", "sum")
    ).reset_index()

    branch_melted = branch_performance.melt(
        id_vars="Branch",
        value_vars=["Total_Sales", "Total_Quantity"],
        var_name="Metric",
        value_name="Value"
    )

    plt.figure()
    sns.barplot(
        data=branch_melted,
        x="Branch",
        y="Value",
        hue="Metric"
    )
    plt.title("Branch Performance Comparison")
    plt.xlabel("Branch")
    plt.ylabel("Value")
    save_chart("branch_performance.png")

    # 11. Product Line Performance
    product_performance = df.groupby("Product line")["Sales"].sum().sort_values(
        ascending=False
    )

    plt.figure()
    sns.barplot(
        x=product_performance.values,
        y=product_performance.index
    )
    plt.title("Product Line Performance")
    plt.xlabel("Total Sales")
    plt.ylabel("Product Category")
    save_chart("product_line_performance.png")

    print("\nAll 11 charts generated successfully!")


def main():
    df = load_data()
    create_visualizations(df)

    print("\nVISUALIZATION PROCESS COMPLETED!")


if __name__ == "__main__":
    main()
