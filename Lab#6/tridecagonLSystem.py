# Noah Sauer 10/16/2025
# Lab Week 6 - Tridecagon L-System
# Builds off Runestone 9.15.2 and uses tridecagonTurtle from previous lab
# https://runestone.academy/ns/books/published/iowastateuniversity_thinkcspy_fall25/Strings/TurtlesandStringsandLSystems.html

import turtle
import random
from tridecagonTurtle import tridecagonTurtle 

def applyRules(ch):
    if ch == 'F':
        return 'F-T+P'
    elif ch == 'T':
        return 'T'
    elif ch == 'P':
        return 'P'
    else:
        return ch

def processString(oldStr):
    newStr = ""
    for ch in oldStr:
        newStr += applyRules(ch)
    return newStr

def createLSystem(numIters, axiom):
    s = axiom
    for i in range(numIters):
        s = processString(s)
    return s

def drawLsystem(t, instructions, angle, distance):
    for cmd in instructions:
        if cmd == 'F':
            t.forward(distance)
        elif cmd == 'B':
            t.backward(distance)
        elif cmd == '+':
            t.right(angle)
        elif cmd == '-':
            t.left(angle)
        elif cmd == 'T':
            tridecagonTurtle(distance, t.xcor(), t.ycor(), t)
        elif cmd == 'P':
            t.penup()
            t.goto(random.randint(-200, 200), random.randint(-200, 200))
            t.pendown()

def main():
    iterations = 4
    axiom = 'F'
    distance = 20
    angle = 60

    inst = createLSystem(iterations, axiom)
    print(inst) 

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(9)
    window = turtle.Screen()

    t.penup()
    t.goto(-200, 0)
    t.pendown()

    drawLsystem(t, inst, angle, distance)
    window.exitonclick()

if __name__ == "__main__":
    main()