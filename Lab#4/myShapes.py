# Noah Sauer 9/26/2025
# Lab Week 4 - 
# shape calculations for calculationtest.py

import math
m = math

def areaOfCircle(radius):
    # CITATION - URL: https://mathmonks.com/circle/area-of-a-circle
    # CITATION - Author: MathMonks.com
    # CITATION - Date Written/ Posted: 08/03/2023
    # CITATION - Date Accessed: 9/15/2025
    area = m.pi * (radius ** 2)
    print("The area of the circle is:", area)


def areaOfRectangle(base, height):
    # CITATION - URL: https://mathmonks.com/rectangle/area-of-rectangle
    # CITATION - Author: MathMonks.com
    # CITATION - Date Written/ Posted: 08/03/2023
    # CITATION - Date Accessed: 9/15/2025
    area = base * height
    print("the area of the rectangle is", area)


def circleCircumference(radius):
    # CITATION - URL: https://mathisfun.com/geometry/circle.html
    # CITATION - Author: MathIsFun.com
    # CITATION - Date Accessed: 9/15/2025
    circumference = 2 * m.pi * radius
    print("The circumference is:", circumference)


def rectanglePerimeter(length, height):
    # CITATION - URL: https://mathmonks.com/rectangle/perimeter-of-rectangle
    # CITATION - Author: MathMonks.com
    # CITATION - Date Written/ Posted: 08/03/2023
    # CITATION - Date Accessed: 9/15/2025
    perimeter = 2 * (length + height)
    print("The perimeter of the rectangle is:", perimeter)
