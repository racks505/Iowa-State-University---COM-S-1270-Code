# Noah Sauer 9/15/2025
# Lab Week 3 - 

def calculateResistance(voltage, current):
    #CITATION - URL: https://www.electronics-tutorials.ws/dccircuits/dcp_3.html
    #CITATION - Author: Electronics Tutorials
    #CITATION - Date Written/ Posted: 08/15/2023
    #CITATION - Date Accessed: 9/15/2025
    resistance = voltage / current
    return resistance

def main():
    voltage = float(input("Please input the voltage in volts: "))
    current = float(input("Please input the current in amperes: "))
    answer  = calculateResistance(voltage, current)
    print("The resistance is:", answer, "Ohms")

if __name__ == "__main__":
    main()
