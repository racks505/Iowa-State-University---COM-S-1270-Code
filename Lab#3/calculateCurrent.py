# Noah Sauer 9/15/2025
# Lab Week 3 - 

def calculateCurrent(voltage, resistance):
    #CITATION - URL: https://www.electronics-tutorials.ws/dccircuits/dcp_2.html
    #CITATION - Author: Electronics Tutorials
    #CITATION - Date Written/ Posted: 08/15/2023
    #CITATION - Date Accessed: 9/15/2025
    current = voltage / resistance
    return current

def main():
    voltage = float(input("Please input the voltage in Volts: "))
    resistance = float(input("Please input the resistance in Ohms: "))
    answer  = calculateCurrent(voltage, resistance)
    print("The current is:", answer, "Amperes")

if __name__ == "__main__":
    main()