# Noah Sauer

def studentLoanAmortization(x, y, z):
    monthlyInterestRate = (y / 100) / 12
    numberOfPayments = z * 12
    monthlyPayment = (x * monthlyInterestRate) / (1 - (1 + monthlyInterestRate) ** -numberOfPayments)
    totalPayment = monthlyPayment * numberOfPayments
    totalInterest = totalPayment - x

    for month in range(1, numberOfPayments + 1):
        interestPayment = x * monthlyInterestRate
        principalPayment = monthlyPayment - interestPayment
        x -= principalPayment
        print(f"Month {month}: Payment: ${monthlyPayment:.2f}, Principal: ${principalPayment:.2f}, Interest: ${interestPayment:.2f}, Remaining Balance: ${x:.2f}")
    print(f"Total Payment: ${totalPayment:.2f}, Total Interest Paid: ${totalInterest:.2f}")

def main():
    principal = float(input("Enter the principal amount of the loan: "))
    yearlyInterestRate = float(input("Enter the yearly interest rate (as a percentage): "))
    numberOfYears = int(input("Enter the number of years to pay off the loan: "))
    studentLoanAmortization(principal, yearlyInterestRate, numberOfYears)

if __name__ == "__main__":
    main()