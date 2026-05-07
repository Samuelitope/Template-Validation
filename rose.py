import turtle
import math

# Configurar pantalla
screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# --------------------
# Dibujar flor (rosa)
# --------------------
t.penup()
t.goto(0, 100)
t.pendown()
t.color("red")

for i in range(360):
    angle = math.radians(i)
    r = 150 * math.sin(2 * angle)  # pétalos
    x = r * math.cos(angle)
    y = r * math.sin(angle)
    t.goto(x, y + 100)

# --------------------
# Dibujar tallo
# --------------------
t.penup()
t.goto(0, 100)
t.setheading(270)
t.pendown()
t.color("green")
t.width(8)
t.forward(250)

# --------------------
# Dibujar hojas
# --------------------
def hoja():
    t.color("green")
    t.begin_fill()
    t.circle(50, 60)
    t.left(120)
    t.circle(50, 60)
    t.end_fill()

# Hoja izquierda
t.penup()
t.goto(0, -20)
t.setheading(210)
t.pendown()
hoja()

# Hoja derecha
t.penup()
t.goto(0, -80)
t.setheading(330)
t.pendown()
hoja()

turtle.done()
