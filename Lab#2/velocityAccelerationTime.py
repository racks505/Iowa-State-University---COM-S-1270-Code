# Noah Sauer 9/8/2025
# Lab Week 2 - 
# CITATION - URL: https://www.calculatorsoup.com/calculators/physics/velocity-acceleration-time-calculator.php
# CITATION - Author: CalculatorSoup.com
# CITATION - Date Written/ Posted: 08/15/2023
# CITATION - Date Accessed: 9/8/2025

initial_velocity = float(input("Please input the initial velocity (M/S): "))
acceleration = float(input("Please input the accelaration (M/S2): "))
time = float(input("Please input the amount of time (Seconds): "))
final_velocity = initial_velocity + (acceleration * time)
print("The final velocity is:", final_velocity)