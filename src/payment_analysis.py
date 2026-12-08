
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


def analyze_payment_methods(df):
    """Analyze supermarket payment methods."""

    print("\n========== PAYMENT METHOD ANALYSIS ==========")

    payment_analysis = df.groupby("Payment").agg(
        Total_Sales=("Sales", "sum"),
        Total_Transactions=("Invoice ID", "nunique"),
        Total_Quantity=("Quantity", "sum"),
        Average_Sales=("Sales", "mean")
    ).reset_index()

    payment_analysis = payment_analysis.round(2)

    print("\nPayment Method Performance:")
    print(payment_analysis.to_string(index=False))

    # Highest revenue payment method
    top_revenue = payment_analysis.loc[
        payment_analysis["Total_Sales"].idxmax()
    ]

    print("\nHighest Revenue Payment Method:")
    print(f"Payment: {top_revenue['Payment']}")
    print(f"Total Sales: {top_revenue['Total_Sales']:.2f}")

    # Most popular payment method by transaction count
    popular_payment = payment_analysis.loc[
        payment_analysis["Total_Transactions"].idxmax()
    ]

    print("\nMost Popular Payment Method:")
    print(f"Payment: {popular_payment['Payment']}")
    print(
        f"Transactions: {int(popular_payment['Total_Transactions'])}"
    )

    # Save payment analysis
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "payment_method_analysis.csv"

    payment_analysis.to_csv(output_file, index=False)

    print("\nPayment analysis saved successfully!")
    print("File:", output_file)


def main():
    df = load_data()
    analyze_payment_methods(df)

    print("\nPAYMENT ANALYSIS COMPLETED!")


if __name__ == "__main__":
    main()
