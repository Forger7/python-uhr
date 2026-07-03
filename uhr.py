import turtle
import time

# Bildschirm einrichten
screen = turtle.Screen()
screen.title("Meine Nix-Python Flake Uhr")
screen.bgcolor("black")
screen.setup(width=400, height=400)

# Turtle für den Text einrichten
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.color("cyan")

try:
    while True:
        t.clear()
        aktuelle_zeit = time.strftime("%H:%M:%S")
        t.write(aktuelle_zeit, align="center", font=("Arial", 40, "bold"))
        time.sleep(1)
except turtle.Terminator:
    print("Uhr wurde geschlossen.")
