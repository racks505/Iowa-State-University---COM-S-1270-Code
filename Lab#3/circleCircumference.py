# Noah Sauer 9/15/2025
# Lab Week 3 - 

import math
m = math

def circleCircumference(radius):
    # CITATION - URL: https://mathisfun.com/geometry/circle.html
    # CITATION - Author: MathIsFun.com
    # CITATION - Date Accessed: 9/15/2025
    circumference = 2 * m.pi * radius
    return circumference

def main():
    radius = float(input("Please input the radius: "))
    answer  = circleCircumference(radius)
    print("The circumference is:", answer)

if __name__ == "__main__":
    main()