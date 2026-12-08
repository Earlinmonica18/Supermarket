
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset and output paths
DATASET_PATH = BASE_DIR / "dataset" / "supermarket_sales - Sheet1.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
CLEANED_FILE = OUTPUT_DIR / "cleaned_supermarket_sales.csv"


def load_data():
    """Load the original supermarket sales dataset."""
    print("\nLoading supermarket sales dataset...")

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    print("Dataset loaded successfully!")
    print("Original shape:", df.shape)

    return df


def clean_data(df):
    """Clean and prepare the supermarket sales data."""

    print("\nStarting data cleaning...")

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Remove extra spaces from text columns
    text_columns = df.select_dtypes(include=["object", "str"]).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    # Remove duplicate rows
    duplicate_count = df.duplicated().sum()
    df = df.drop_duplicates()

    print("Duplicate rows removed:", duplicate_count)

    # Convert date using month-first format (MM/DD/YYYY)
    df["Date"] = pd.to_datetime(
        df["Date"],
        format="%m/%d/%Y",
        errors="coerce"
    )

    # Convert time using 12-hour format
    parsed_time = pd.to_datetime(
        df["Time"],
        format="%I:%M:%S %p",
        errors="coerce"
    )

    df["Time"] = parsed_time.dt.strftime("%H:%M:%S")

    # Check missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nCleaning completed!")
    print("Cleaned shape:", df.shape)

    return df


def save_cleaned_data(df):
    """Save the cleaned dataset."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(CLEANED_FILE, index=False)

    print("\nCleaned dataset saved successfully!")
    print("File location:", CLEANED_FILE)


def main():
    df = load_data()
    cleaned_df = clean_data(df)
    save_cleaned_data(cleaned_df)

    print("\nDATA CLEANING PROCESS COMPLETED!")


if __name__ == "__main__":
    main()
