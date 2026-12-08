
from src import data_cleaning
from src import sales_analysis
from src import customer_analysis
from src import time_analysis
from src import branch_analysis
from src import product_analysis
from src import payment_analysis
from src import visualizations


def main():

    print("\n========================================")
    print(" SUPERMARKET SALES ANALYSIS PROJECT")
    print("========================================")

    print("\nSTEP 1: DATA CLEANING")
    data_cleaning.main()

    print("\nSTEP 2: SALES ANALYSIS")
    sales_analysis.main()

    print("\nSTEP 3: CUSTOMER ANALYSIS")
    customer_analysis.main()

    print("\nSTEP 4: TIME ANALYSIS")
    time_analysis.main()

    print("\nSTEP 5: BRANCH ANALYSIS")
    branch_analysis.main()

    print("\nSTEP 6: PRODUCT ANALYSIS")
    product_analysis.main()

    print("\nSTEP 7: PAYMENT ANALYSIS")
    payment_analysis.main()

    print("\nSTEP 8: DATA VISUALIZATION")
    visualizations.main()

    print("\n========================================")
    print(" PROJECT COMPLETED SUCCESSFULLY!")
    print("========================================")


if __name__ == "__main__":
    main()
