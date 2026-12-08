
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


def analyze_daily_sales(df):
    """Analyze daily sales performance."""

    print("\n========== DAILY SALES ANALYSIS ==========")

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    daily_sales = df.groupby("Date")["Sales"].sum().sort_index()

    highest_date = daily_sales.idxmax()
    lowest_date = daily_sales.idxmin()
    average_daily_sales = daily_sales.mean()

    print("\nHighest Sales Date:")
    print(highest_date.strftime("%Y-%m-%d"))
    print(f"Sales: {daily_sales.max():.2f}")

    print("\nLowest Sales Date:")
    print(lowest_date.strftime("%Y-%m-%d"))
    print(f"Sales: {daily_sales.min():.2f}")

    print(f"\nAverage Daily Sales: {average_daily_sales:.2f}")
    print(f"Total Sales Days: {daily_sales.count()}")

    daily_output = daily_sales.reset_index()
    daily_output.columns = ["Date", "Total_Sales"]

    daily_output.to_csv(
        OUTPUT_DIR / "daily_sales_analysis.csv",
        index=False
    )


def analyze_shopping_hours(df):
    """Identify peak shopping hours."""

    print("\n========== SHOPPING HOURS ANALYSIS ==========")

    df["Time"] = pd.to_datetime(
        df["Time"],
        format="%H:%M:%S",
        errors="coerce"
    )

    df["Hour"] = df["Time"].dt.hour

    hourly_analysis = df.groupby("Hour").agg(
        Total_Sales=("Sales", "sum"),
        Transactions=("Invoice ID", "nunique"),
        Average_Sales=("Sales", "mean")
    ).reset_index()

    peak_row = hourly_analysis.loc[
        hourly_analysis["Transactions"].idxmax()
    ]

    least_row = hourly_analysis.loc[
        hourly_analysis["Transactions"].idxmin()
    ]

    print("\nPeak Shopping Hour:")
    print(f"{int(peak_row['Hour'])}:00")
    print(f"Transactions: {int(peak_row['Transactions'])}")
    print(f"Sales: {peak_row['Total_Sales']:.2f}")

    print("\nLeast Busy Hour:")
    print(f"{int(least_row['Hour'])}:00")
    print(f"Transactions: {int(least_row['Transactions'])}")

    hourly_analysis.to_csv(
        OUTPUT_DIR / "hourly_sales_analysis.csv",
        index=False
    )

    print("\nHourly analysis saved successfully!")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df = load_data()

    analyze_daily_sales(df)
    analyze_shopping_hours(df)

    print("\nTIME ANALYSIS COMPLETED!")


if __name__ == "__main__":
    main()
