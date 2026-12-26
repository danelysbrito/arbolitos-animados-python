import turtle, random
from math import sin, cos, pi

pantalla = turtle.Screen()
pantalla.setup(700, 700)
pantalla.bgcolor("#0b1020")
t = turtle.Turtle(visible=False)
t.speed(6)
COLORES = ["#fbbf24", "#f472b6", "#38bdf8", "#f87171", "white"]

def figura(color, puntos):
    t.penup(); t.goto(puntos[-1]); t.pendown()
    t.color(color); t.begin_fill()
    for p in puntos:
        t.goto(p)
    t.end_fill()

# 1. Tronco y 4 pisos de ramas, de abajo hacia arriba
figura("#92400e", [(-25, -290), (25, -290), (25, -220), (-25, -220)])
for i, verde in enumerate(["#14532d", "#166534", "#15803d", "#16a34a"]):
    y, a = -220 + i * 105, 210 - i * 42
    figura(verde, [(-a, y), (a, y), (0, y + 170)])

# 2. Estrella
radios = [42, 18] * 5
figura("#fbbf24", [(r * sin(i * pi / 5), 272 + r * cos(i * pi / 5))
                   for i, r in enumerate(radios)])

# 3. Luces que cambian de color para siempre
luces = [(x * (190 - i * 42), -205 + i * 105)
         for i in range(4) for x in (-.8, -.4, 0, .4, .8)]
def parpadear():
    pantalla.tracer(0)
    for luz in luces:
        t.penup(); t.goto(luz); t.dot(18, random.choice(COLORES))
    pantalla.update()
    pantalla.ontimer(parpadear, 400)

parpadear()
pantalla.mainloop()
