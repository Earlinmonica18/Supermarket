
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


def analyze_branch_performance(df):
    """Analyze performance of each supermarket branch."""

    print("\n========== BRANCH PERFORMANCE ANALYSIS ==========")

    branch_analysis = df.groupby("Branch").agg(
        Total_Sales=("Sales", "sum"),
        Total_Transactions=("Invoice ID", "nunique"),
        Total_Quantity=("Quantity", "sum"),
        Average_Sales=("Sales", "mean"),
        Average_Rating=("Rating", "mean")
    ).reset_index()

    branch_analysis = branch_analysis.round(2)

    print("\nBranch Performance:")
    print(branch_analysis.to_string(index=False))

    # Identify the best branch by total sales
    best_branch = branch_analysis.loc[
        branch_analysis["Total_Sales"].idxmax()
    ]

    print("\nBest Performing Branch:")
    print(f"Branch: {best_branch['Branch']}")
    print(f"Total Sales: {best_branch['Total_Sales']:.2f}")

    # Identify the branch with the most transactions
    busiest_branch = branch_analysis.loc[
        branch_analysis["Total_Transactions"].idxmax()
    ]

    print("\nBranch with Most Transactions:")
    print(f"Branch: {busiest_branch['Branch']}")
    print(
        f"Transactions: {int(busiest_branch['Total_Transactions'])}"
    )

    # Save branch analysis
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "branch_performance_analysis.csv"

    branch_analysis.to_csv(output_file, index=False)

    print("\nBranch analysis saved successfully!")
    print("File:", output_file)


def main():
    df = load_data()
    analyze_branch_performance(df)

    print("\nBRANCH ANALYSIS COMPLETED!")


if __name__ == "__main__":
    main()
