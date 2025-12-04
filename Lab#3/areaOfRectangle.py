# Noah Sauer 9/15/2025
# Lab Week 3 - 

def areaOfRectangle(base, height):
    # CITATION - URL: https://mathmonks.com/rectangle/area-of-rectangle
    # CITATION - Author: MathMonks.com
    # CITATION - Date Written/ Posted: 08/03/2023
    # CITATION - Date Accessed: 9/15/2025
    area = base * height
    return area

def main():
    base = float(input("Please input the base of the rectangle: "))
    height = float(input("Please input the height of the rectangle: "))
    answer  = areaOfRectangle(base, height)
    print("The area of the rectangle is:", answer)

if __name__ == "__main__":
    main()

