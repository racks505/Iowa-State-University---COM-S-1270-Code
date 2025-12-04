# Noah Sauer 9/26/2025
# assignment 2
# COMS 1270
# this is a simple calculator or lucky number generator that runs that is not countunous but simply runs through once based on user input
# the program also accounts for errors such as dividing by zero or invalid inputs

import random

def luckynumber():
    lowerend = int(input("Please input the lower end of the range: "))
    upperend = int(input("Please input the upper end of the range: "))
    number = random.randint(lowerend, upperend)
    return number

def calculator():
    path2 = input("Would you like to +, -, *, /, //, %, or **: ")
    if path2 == "+":
        num1 = float(input("Please input the first number: "))
        num2 = float(input("Please input the second number: "))
        print("The answer is:", num1 + num2)
    elif path2 == "-":
        num1 = float(input("Please input the first number: "))
        num2 = float(input("Please input the second number: "))
        print("The answer is:", num1 - num2)
    elif path2 == "*":
        num1 = float(input("Please input the first number: "))
        num2 = float(input("Please input the second number: "))
        print("The answer is:", num1 * num2)
    elif path2 == "/":
        num1 = float(input("Please input the first number: "))
        num2 = float(input("Please input the second number: "))
        if num2 == 0:
            print("Error, cannot divide by zero")
        else:
            print("The answer is:", num1 / num2)
    elif path2 == "//":
        num1 = float(input("Please input the first number: "))
        num2 = float(input("Please input the second number: "))
        if num2 == 0:
            print("Error, cannot divide by zero")
        else:
            print("The answer is:", num1 // num2)
    elif path2 == "%":
        num1 = float(input("Please input the first number: "))
        num2 = float(input("Please input the second number: "))
        if num2 == 0:
            print("Error, cannot divide by zero")
        else:
            print("The answer is:", num1 % num2)
    elif path2 == "**":
        num1 = float(input("Please input the first number: "))
        num2 = float(input("Please input the second number: "))
        print("The answer is:", num1 ** num2)
    else:
        print("Error, please try again")
        calculator()

def main():
    print("Lucky Calculator!")
    print()
    print("By Noah Sauer")
    print("COMS 1270")
    print()
    path = input("Would you like to use the calculator or find your lucky number or quit? (Type calc or lucky or quit): ")
    print()
    if path == "lucky":
        luckyout = luckynumber()
        print("Your lucky number is:", luckyout)
    elif path == "calc":
        calculator()
    elif path == "quit":
        print("Goodbye!")
    else:
        print("Error, please try again")
        main()

if __name__ == "__main__":
    main()