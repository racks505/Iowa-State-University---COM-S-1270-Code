# Noah Sauer 9/15/2025
# Lab Week 3 - 

import math

m = math

def areaOfCircle(radius):
    # CITATION - URL: https://mathmonks.com/circle/area-of-a-circle
    # CITATION - Author: MathMonks.com
    # CITATION - Date Written/ Posted: 08/03/2023
    # CITATION - Date Accessed: 9/15/2025
    area = m.pi * (radius ** 2)
    return area

def main():
    radius = float(input("Please input the radius: "))
    answer  = areaOfCircle(radius)
    print("The area of the circle is:", answer)

if __name__ == "__main__":
    main()
