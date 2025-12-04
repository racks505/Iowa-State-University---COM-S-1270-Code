# Noah Sauer 9/15/2025
# Lab Week 3 - 

def annualPercentageRate(loan_amount, interest_charges, fees, days_in_term):
    # CITATION - URL: https://www.calculatorsoup.com/calculators/finance/annual-percentage-rate-calculator.php
    # CITATION - Author: CalculatorSoup.com
    # CITATION - Date Written/ Posted: 08/15/2023
    # CITATION - Date Accessed: 9/15/2025
    apr = (((interest_charges + fees) / loan_amount) / days_in_term) * 100
    return apr

def main():
    loan_amount = float(input("Please input the loan amount: "))
    interest_charges = float(input("Please input the interest charges: "))
    fees = float(input("Please input the fees: "))
    days_in_term = float(input("Please input the number of days in the term: "))
    answer  = annualPercentageRate(loan_amount, interest_charges, fees, days_in_term)
    print("The Annual Percentage Rate is:", answer, "%")

if __name__ == "__main__":
    main()
