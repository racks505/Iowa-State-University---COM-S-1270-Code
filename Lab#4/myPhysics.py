# Noah Sauer 9/26/2025
# Lab Week 4 - 
# physics calculations for calculationtest.py

def velocityAccelerationTime():
    # CITATION - URL: https://www.calculatorsoup.com/calculators/physics/velocity-acceleration-time-calculator.php
    # CITATION - Author: CalculatorSoup.com
    # CITATION - Date Written/ Posted: 08/15/2023
    # CITATION - Date Accessed: 9/15/2025
    time = float(input("Please input the amount of time (Seconds): "))
    initial_velocity = float(input("Please input the initial velocity (M/S): "))
    acceleration = float(input("Please input the accelaration (M/S2): "))
    final_velocity = initial_velocity + (acceleration * time)
    print("The final velocity is:", final_velocity, "M/S")


def distanceSpeedTime():
    # CITATION - URL: https://www.calculatorsoup.com/calculators/physics/distance-speed-time-calculator.php
    # CITATION - Author: CalculatorSoup.com
    # CITATION - Date Written/ Posted: 08/15/2023
    # CITATION - Date Accessed: 9/15/2025
    speed = float(input("Please input the speed in MPH: "))
    time = float(input("Please input the amount of hours traveled: "))
    distance = speed * time
    print("The distance traveled is:", distance, "miles")

