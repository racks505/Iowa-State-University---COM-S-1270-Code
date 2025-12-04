# Noah Sauer 9/15/2025
# Lab Week 3 - 

from turtle import Turtle, Screen

def tridecagonTurtle(s, x, y, t):
    t.penup()
    t.goto(x, y)
    t.pendown()
    for _ in range(13):
        t.forward(s)
        t.left(360 / 13)


def main():
    screen = Screen()
    t = Turtle()
    t.hideturtle()
    side_length = float(screen.textinput("Side Length", "Please input the side length: "))
    x_coord = float(screen.textinput("X Cord","Please input the x coordinate of the starting point: "))
    y_coord = float(screen.textinput("Y Cord", "Please input the y coordinate of the starting point: "))
    tridecagonTurtle(side_length, x_coord, y_coord, t)
    t.hideturtle()
    t.getscreen().exitonclick()

if __name__ == "__main__":
    main()