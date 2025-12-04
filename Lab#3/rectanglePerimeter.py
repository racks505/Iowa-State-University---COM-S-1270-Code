# Noah Sauer 9/15/2025
# Lab Week 3 - 

def rectanglePerimeter(length, height):
    # CITATION - URL: https://mathmonks.com/rectangle/perimeter-of-rectangle
    # CITATION - Author: MathMonks.com
    # CITATION - Date Written/ Posted: 08/03/2023
    # CITATION - Date Accessed: 9/15/2025
    perimeter = 2 * (length + height)
    return perimeter

def main():
    length = float(input("Please input the length of the rectangle: "))
    height = float(input("Please input the height of the rectangle: "))
    answer  = rectanglePerimeter(length, height)
    print("The perimeter of the rectangle is:", answer)

if __name__ == "__main__":
    main()