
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


def analyze_product_performance(df):
    """Analyze sales performance by product line."""

    print("\n========== PRODUCT LINE ANALYSIS ==========")

    product_analysis = df.groupby("Product line").agg(
        Total_Sales=("Sales", "sum"),
        Total_Quantity=("Quantity", "sum"),
        Total_Transactions=("Invoice ID", "nunique"),
        Average_Sales=("Sales", "mean"),
        Average_Rating=("Rating", "mean")
    ).reset_index()

    product_analysis = product_analysis.round(2)

    print("\nProduct Line Performance:")
    print(product_analysis.to_string(index=False))

    # Highest revenue category
    top_revenue = product_analysis.loc[
        product_analysis["Total_Sales"].idxmax()
    ]

    print("\nHighest Revenue Product Category:")
    print(f"Category: {top_revenue['Product line']}")
    print(f"Total Sales: {top_revenue['Total_Sales']:.2f}")

    # Highest quantity category
    top_quantity = product_analysis.loc[
        product_analysis["Total_Quantity"].idxmax()
    ]

    print("\nMost Sold Product Category:")
    print(f"Category: {top_quantity['Product line']}")
    print(f"Quantity Sold: {int(top_quantity['Total_Quantity'])}")

    # Save product analysis
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "product_line_analysis.csv"

    product_analysis.to_csv(output_file, index=False)

    print("\nProduct analysis saved successfully!")
    print("File:", output_file)


def main():
    df = load_data()
    analyze_product_performance(df)

    print("\nPRODUCT ANALYSIS COMPLETED!")


if __name__ == "__main__":
    main()
