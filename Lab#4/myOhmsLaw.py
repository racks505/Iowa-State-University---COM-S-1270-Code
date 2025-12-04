# Noah Sauer 9/26/2025
# Lab Week 4 - 
# calculations for ohms law for calculationtest.py

def calculateResistance():
    voltage = float(input("Please input the voltage in volts: "))
    current = float(input("Please input the current in amperes: "))
    #CITATION - URL: https://www.electronics-tutorials.ws/dccircuits/dcp_3.html
    #CITATION - Author: Electronics Tutorials
    #CITATION - Date Written/ Posted: 08/15/2023
    #CITATION - Date Accessed: 9/15/2025
    resistance = voltage / current
    print("The resistance is:", resistance, "Ohms")

def calculateVoltage():
    #CITATION - URL: https://www.electronics-tutorials.ws/dccircuits/dcp_1.html
    #CITATION - Author: Electronics Tutorials
    #CITATION - Date Written/ Posted: 08/15/2023
    #CITATION - Date Accessed: 9/15/2025
    current = float(input("Please input the current: "))
    resistance = float(input("Please input the resistance: "))
    voltage = current * resistance
    print("The voltage is:", voltage, "Volts")


def calculateCurrent():
    #CITATION - URL: https://www.electronics-tutorials.ws/dccircuits/dcp_2.html
    #CITATION - Author: Electronics Tutorials
    #CITATION - Date Written/ Posted: 08/15/2023
    #CITATION - Date Accessed: 9/15/2025
    voltage = float(input("Please input the voltage in Volts: "))
    resistance = float(input("Please input the resistance in Ohms: "))
    current = voltage / resistance
    print("The current is:", current, "Amperes")

