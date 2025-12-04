# Noah Sauer 9/15/2025
# Lab Week 3 - 

def velocityAccelerationTime(initial_velocity, acceleration, time):
    # CITATION - URL: https://www.calculatorsoup.com/calculators/physics/velocity-acceleration-time-calculator.php
    # CITATION - Author: CalculatorSoup.com
    # CITATION - Date Written/ Posted: 08/15/2023
    # CITATION - Date Accessed: 9/15/2025
    final_velocity = initial_velocity + (acceleration * time)
    return final_velocity

def main():
    initial_velocity = float(input("Please input the initial velocity (M/S): "))
    acceleration = float(input("Please input the accelaration (M/S2): "))
    time = float(input("Please input the amount of time (Seconds): "))
    answer  = velocityAccelerationTime(initial_velocity, acceleration, time)
    print("The final velocity is:", answer, "M/S")

if __name__ == "__main__":
    main()