# Noah Sauer 9/15/2025
# Lab Week 3 - 

def compoundAmount(principal, rate, number_compounds, time):
    # CITATION - URL: https://www.calculatorsoup.com/calculators/finance/compound-interest-calculator.php
    # CITATION - Author: CalculatorSoup.com
    # CITATION - Date Written/ Posted: 08/15/2023
    # CITATION - Date Accessed: 9/15/2025
    accrued_amount = principal * (1 + (rate/100) / number_compounds)**(number_compounds* time)
    return accrued_amount

def main():
    principal = float(input("Please input the principal amount: "))
    rate = float(input("Please input the annual interest rate (as a percentage): "))
    number_compounds = float(input("Please input the number of times interest is compounded per year: "))
    time = float(input("Please input the number of years the money is invested or borrowed for: "))
    answer  = compoundAmount(principal, rate, number_compounds, time)
    print("The accrued amount is:", answer)

if __name__ == "__main__":
    main()