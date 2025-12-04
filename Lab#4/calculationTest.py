# Noah Sauer 9/26/2025
# Lab Week 4 - 
# lets users calculate things from different modules that I made in lab 3

import myShapes, myPhysics

def main():
    while True:
        success = calculations()
        if success:
            break
        repeat = input("Would you like to perform another calculation? (yes/no): ")
        if repeat.lower() != "yes":
            print("Exiting the program. Goodbye!")
            break

def calculations():
    input_direction = input("Would you like to calculate Shapes, Physics, OhmsLaw, or Finance?: ")
    if input_direction.lower() == "shapes":
        second_input = input("Would you like to calculate Circle Area, Rectangle Area, Circle Circumference, or Rectangle Perimeter?: ")
        if second_input.lower() == "circle area":
            radius = float(input("Please input the radius: "))
            myShapes.areaOfCircle(radius)
        elif second_input.lower() == "rectangle area":
            base = float(input("Please input the base of the rectangle: "))
            height = float(input("Please input the height of the rectangle: "))
            myShapes.areaOfRectangle(base, height)
        elif second_input.lower() == "circle circumference":
            radius = float(input("Please input the radius: "))
            myShapes.circleCircumference(radius)
        elif second_input.lower() == "rectangle perimeter":
            length = float(input("Please input the length of the rectangle: "))
            height = float(input("Please input the height of the rectangle: "))
            myShapes.rectanglePerimeter(length, height)
        else:
            print("Error please try again")
            return False
    elif input_direction.lower() == "physics":
        second_input = input("Would you like to calculate Velocity Acceleration Time or Distance Speed Time?: ")
        if second_input.lower() == "velocity acceleration time":
            myPhysics.velocityAccelerationTime()
        elif second_input.lower() == "distance speed time":
            myPhysics.distanceSpeedTime()
        else:
            print("Error please try again")
            return False
    elif input_direction.lower() == "ohmslaw":
        second_input = input("Would you like to calculate Voltage or Current?: ")
        if second_input.lower() == "voltage":
            myPhysics.calculateVoltage()
        elif second_input.lower() == "current":
            myPhysics.calculateCurrent()
        else:
            print("Error please try again")
            return False
    elif input_direction.lower() == "finance":
        second_input = input("Would you like to calculate Annual Percentage Rate or Compound Amount?: ")
        if second_input.lower() == "annual percentage rate":
            myPhysics.annualPercentageRate()
        elif second_input.lower() == "compound amount":
            myPhysics.compoundAmount()
        else:
            print("Error please try again")
            return False
    else:
        print("Error please try again")
        return False
if __name__ == "__main__":
    main()