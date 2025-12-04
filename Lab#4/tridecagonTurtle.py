# Noah Sauer 9/15/2025
# Lab Week 3 - 
# builds off of the original triadecon turtle code but adds user input for multiple shapes

from turtle import Turtle, Screen


def drawMultipleTridecagons(s, x, y, t, nr, sr):
    for i in range(nr):
        tridecagonTurtle(s, x, y - i * sr, t)


def tridecagonTurtle(s, x, y, t):
    t.penup()
    t.goto(x, y)
    t.pendown()
    for _ in range(13):
        t.forward(s)
        t.left(360 / 13)
    t.hideturtle()


def main():
    screen = Screen()
    t = Turtle()
    t.hideturtle()
    side_length = float(screen.textinput("Side Length", "Please input the side length: "))
    x_coord = float(screen.textinput("X Cord","Please input the x coordinate of the starting point: "))
    y_coord = float(screen.textinput("Y Cord", "Please input the y coordinate of the starting point: "))
    number_of_tridecagons = int(screen.textinput("Number of Tridecagons", "Please input the number of tridecagons you would like to draw: "))
    spacing_between = float(screen.textinput("Spacing", "Please input the spacing between each tridecagon: "))
    drawMultipleTridecagons(side_length, x_coord, y_coord, t, number_of_tridecagons, spacing_between)
    # tridecagonTurtle(side_length, x_coord, y_coord, t_input)
    t.hideturtle()
    t.getscreen().exitonclick()

if __name__ == "__main__":
    main()