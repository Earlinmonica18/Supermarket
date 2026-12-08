
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "outputs" / "cleaned_supermarket_sales.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_cleaned_data():
    """Load cleaned supermarket sales data."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            "Cleaned dataset not found. Run data_cleaning.py first."
        )

    df = pd.read_csv(INPUT_FILE)

    return df


def analyze_sales(df):
    """Calculate overall sales performance."""

    print("\n========== SALES PERFORMANCE ANALYSIS ==========")

    total_revenue = df["Sales"].sum()
    total_transactions = df["Invoice ID"].nunique()
    total_quantity = df["Quantity"].sum()
    average_sales = df["Sales"].mean()
    total_gross_income = df["gross income"].sum()

    print(f"\nTotal Revenue: {total_revenue:.2f}")
    print(f"Total Transactions: {total_transactions}")
    print(f"Total Quantity Sold: {total_quantity}")
    print(f"Average Sales per Transaction: {average_sales:.2f}")
    print(f"Total Gross Income: {total_gross_income:.2f}")

    # Save summary
    summary = pd.DataFrame({
        "Metric": [
            "Total Revenue",
            "Total Transactions",
            "Total Quantity Sold",
            "Average Sales per Transaction",
            "Total Gross Income"
        ],
        "Value": [
            total_revenue,
            total_transactions,
            total_quantity,
            average_sales,
            total_gross_income
        ]
    })

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "sales_summary.csv"
    summary.to_csv(output_file, index=False)

    print("\nSales summary saved successfully!")
    print("File:", output_file)


def main():
    df = load_cleaned_data()
    analyze_sales(df)

    print("\nSALES ANALYSIS COMPLETED!")


if __name__ == "__main__":
    main()
