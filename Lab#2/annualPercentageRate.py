# Noah Sauer 9/8/2025
# Lab Week 2 - 
# CITATION - URL: https://www.calculatorsoup.com/calculators/finance/annual-percentage-rate-calculator.php
# CITATION - Author: CalculatorSoup.com
# CITATION - Date Written/ Posted: 08/15/2023
# CITATION - Date Accessed: 9/8/2025

loan_amount = float(input("Please input the loan amount: "))
interest_charges = float(input("Please input the interest charges: "))
fees = float(input("Please input the fees: "))
days_in_term = float(input("Please input the number of days in the term: "))
apr = (((interest_charges + fees) / loan_amount) / days_in_term) * 100
print("The Annual Percentage Rate is:", apr, "%")