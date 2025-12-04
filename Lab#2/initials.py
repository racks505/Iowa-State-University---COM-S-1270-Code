# Noah Sauer COMS 1270
from turtle import Turtle
from turtle import Screen

t = Turtle()
s = Screen()

# setup position
s.bgcolor("black")
t.color("white", "blue")
t.pensize(15)
t.penup()
t.right(180)
t.forward(250)
t.left(90)
t.forward(200)
t.left(180)

# N
t.pendown()
t.forward(400)
t.right(155)
t.forward(445)
t.left(155)
t.forward(400)

# S

t.color("yellow", "red")

t.penup()
t.right(90)
t.forward(300)
t.begin_fill()
t.pendown()
t.left(180)
t.forward(200)
t.left(90)
t.forward(200)
t.left(90)
t.forward(200)
t.right(90)
t.forward(200)
t.right(90)
t.forward(200)

# S outline

t.right(90)
t.fd(40)
t.right(90)
t.fd(160)
t.left(90)
t.forward(120)
t.left(90)
t.fd(210)
t.right(90)
t.fd(280)
t.right(90)
t.fd(255)
t.right(90)
t.fd(45)
t.end_fill()

# N outline

t.penup()
t.right(90)
t.fd(310)
t.pendown()
t.color("white", "blue")
t.begin_fill()
t.forward(40)
t.left(90)
t.fd(140)
t.right(155)
t.fd(210)
t.left(65)
t.fd(100)
t.left(90)
t.fd(435)
t.left(90)
t.fd(50)


t.screen.mainloop()