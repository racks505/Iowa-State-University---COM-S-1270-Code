# Noah Sauer 9/15/2025
# Lab Week 3 - 

def distanceSpeedTime(speed, time):
    # CITATION - URL: https://www.calculatorsoup.com/calculators/physics/distance-speed-time-calculator.php
    # CITATION - Author: CalculatorSoup.com
    # CITATION - Date Written/ Posted: 08/15/2023
    # CITATION - Date Accessed: 9/15/2025

    distance = speed * time
    return distance

def main():
    speed = float(input("Please input the speed in MPH: "))
    time = float(input("Please input the amount of hours traveled: "))
    answer  = distanceSpeedTime(speed, time)
    print("The distance traveled is:", answer, "miles")

if __name__ == "__main__":
    main()