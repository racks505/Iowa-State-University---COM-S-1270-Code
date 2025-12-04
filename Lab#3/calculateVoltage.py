# Noah Sauer 9/15/2025
# Lab Week 3 - 

def calculateVoltage(current, resistance):
    #CITATION - URL: https://www.electronics-tutorials.ws/dccircuits/dcp_1.html
    #CITATION - Author: Electronics Tutorials
    #CITATION - Date Written/ Posted: 08/15/2023
    #CITATION - Date Accessed: 9/15/2025
    voltage = current * resistance
    return voltage

def main():
    current = float(input("Please input the current: "))
    resistance = float(input("Please input the resistance: "))
    answer  = calculateVoltage(current, resistance)
    print("The voltage is:", answer, "Volts")

if __name__ == "__main__":
    main()
