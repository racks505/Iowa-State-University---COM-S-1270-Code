# Noah Sauer 9/26/2025
# Lab Week 4 - 
# financial calculations for calculationtest.py

def annualPercentageRate():
    # CITATION - URL: https://www.calculatorsoup.com/calculators/finance/annual-percentage-rate-calculator.php
    # CITATION - Author: CalculatorSoup.com
    # CITATION - Date Written/ Posted: 08/15/2023
    # CITATION - Date Accessed: 9/15/2025
    loan_amount = float(input("Please input the loan amount: "))
    interest_charges = float(input("Please input the interest charges: "))
    fees = float(input("Please input the fees: "))
    days_in_term = float(input("Please input the number of days in the term: "))
    apr = (((interest_charges + fees) / loan_amount) / days_in_term) * 100
    print("The Annual Percentage Rate is:", apr, "%")


def compoundAmount():
    # CITATION - URL: https://www.calculatorsoup.com/calculators/finance/compound-interest-calculator.php
    # CITATION - Author: CalculatorSoup.com
    # CITATION - Date Written/ Posted: 08/15/2023
    # CITATION - Date Accessed: 9/15/2025
    principal = float(input("Please input the principal amount: "))
    rate = float(input("Please input the annual interest rate (as a percentage): "))
    number_compounds = float(input("Please input the number of times interest is compounded per year: "))
    time = float(input("Please input the number of years the money is invested or borrowed for: "))
    accrued_amount = (principal * (1 + (rate/100) / number_compounds)**(number_compounds* time))
    print("The accrued amount is:", accrued_amount)
