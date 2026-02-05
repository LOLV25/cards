import turtle
import time

# Pantalla
pantalla = turtle.Screen()
pantalla.bgcolor("black")
pantalla.title("Para ti, Justine Mabel ♡")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# Texto
def mensaje():
    t.penup()
    t.goto(0, 220)
    t.color("white")
    t.write(
        "Para ti, Justine Mabel 🌻\nTe amo ♡",
        align="center",
        font=("Arial", 20, "bold")
    )

# Pétalo
def petalo():
    t.color("#FFD700")
    t.begin_fill()
    t.circle(120, 60)
    t.left(120)
    t.circle(120, 60)
    t.end_fill()

# Flor completa (poco a poco)
def flor():
    t.penup()
    t.goto(0, 0)
    t.setheading(0)
    t.pendown()
    for _ in range(12):
        petalo()
        t.left(30)
        time.sleep(0.25)

# Centro
def centro():
    t.penup()
    t.goto(0, -20)
    t.setheading(0)
    t.color("#5A2D0C")
    t.begin_fill()
    t.circle(40)
    t.end_fill()

# Tallo
def tallo():
    t.penup()
    t.goto(0, -40)
    t.setheading(-90)
    t.pendown()
    t.color("green")
    t.width(8)
    t.forward(250)

# Hoja
def hoja():
    t.penup()
    t.goto(0, -140)
    t.setheading(30)
    t.color("green")
    t.begin_fill()
    t.circle(60, 60)
    t.left(120)
    t.circle(60, 60)
    t.end_fill()

# Animación
mensaje()
time.sleep(1)
flor()
centro()
tallo()
hoja()

turtle.done()
