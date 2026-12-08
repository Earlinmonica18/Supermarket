
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "outputs" / "cleaned_supermarket_sales.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_data():
    """Load cleaned supermarket sales data."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            "Cleaned dataset not found. Run data_cleaning.py first."
        )

    return pd.read_csv(INPUT_FILE)


def analyze_customer_behavior(df):
    """Analyze customer purchasing behavior."""

    print("\n========== CUSTOMER BEHAVIOR ANALYSIS ==========")

    # Sales by customer type
    customer_sales = df.groupby("Customer type")["Sales"].sum()

    print("\nSales by Customer Type:")
    print(customer_sales.round(2))

    # Sales by gender
    gender_sales = df.groupby("Gender")["Sales"].sum()

    print("\nSales by Gender:")
    print(gender_sales.round(2))

    # Customer count
    customer_count = df.groupby("Customer type")["Invoice ID"].nunique()

    print("\nCustomer Count:")
    print(customer_count)

    # Average rating by branch
    branch_rating = df.groupby("Branch")["Rating"].mean()

    print("\nAverage Rating by Branch:")
    print(branch_rating.round(2))

    # Save analysis files
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    customer_sales.to_csv(
        OUTPUT_DIR / "customer_type_analysis.csv",
        header=["Total_Sales"]
    )

    gender_sales.to_csv(
        OUTPUT_DIR / "gender_analysis.csv",
        header=["Total_Sales"]
    )

    customer_count.to_csv(
        OUTPUT_DIR / "customer_count_analysis.csv",
        header=["Customer_Count"]
    )

    branch_rating.to_csv(
        OUTPUT_DIR / "customer_rating_analysis.csv",
        header=["Average_Rating"]
    )

    print("\nCustomer analysis files saved successfully!")


def main():
    df = load_data()
    analyze_customer_behavior(df)

    print("\nCUSTOMER ANALYSIS COMPLETED!")


if __name__ == "__main__":
    main()
