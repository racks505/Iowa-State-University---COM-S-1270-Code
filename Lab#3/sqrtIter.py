# Noah Sauer 9/15/2025
# Lab Week 3 - 
# CITATION - URL; https://www.cuemath.com/algebra/square-root-of-2/
# CITATION - Author: Cuemath
# CITATION - Date Written/ Posted: 06/15/2023
# CITATION - Date Accessed: 9/15/2025

def sqrtIntr(x, iterations):
    y = (x + 1) / 2
    for i in range(iterations):
        y = (y + (x / y)) / 2
    return y

def main():
    x = float(input("Please input a number to find the square root of: "))
    iterations = int(input("Please input the number of iterations: "))
    answer  = sqrtIntr(x, iterations)
    print("The square root is approximately:", answer)

if __name__ == "__main__":
    main()