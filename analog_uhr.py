import turtle
import time

# Bildschirm einrichten
screen = turtle.Screen()
screen.title("Meine analoge Nix-Turtle-Uhr")
screen.bgcolor("black")
screen.setup(width=600, height=600)

# Automatisches Zeichnen ausschalten (verhindert Flackern)
screen.tracer(0)

# Turtle für das Ziffernblatt
feile = turtle.Turtle()
feile.hideturtle()
feile.speed(0)

def zeichne_ziffernblatt():
    feile.clear()
    
    # Außenkreis
    feile.penup()
    feile.goto(0, -210)
    feile.pendown()
    feile.color("gray")
    feile.pensize(3)
    feile.circle(210)
    
    # Stunden-Striche zeichnen
    feile.color("white")
    for i in range(12):
        feile.penup()
        feile.goto(0, 0)
        # 360 Grad / 12 Stunden = 30 Grad pro Stunde
        feile.setheading(90 - i * 30) 
        feile.forward(190)
        feile.pendown()
        feile.forward(20)

# Separate Turtles für die Zeiger (so können wir sie einzeln bewegen)
zeiger_sek = turtle.Turtle()
zeiger_sek.hideturtle()
zeiger_sek.color("red")
zeiger_sek.pensize(2)

zeiger_min = turtle.Turtle()
zeiger_min.hideturtle()
zeiger_min.color("white")
zeiger_min.pensize(4)

zeiger_std = turtle.Turtle()
zeiger_std.hideturtle()
zeiger_std.color("cyan")
zeiger_std.pensize(6)

def zeichne_zeiger(t, laenge, winkel):
    t.clear()
    t.penup()
    t.goto(0, 0)
    t.setheading(winkel)
    t.pendown()
    t.forward(laenge)

# Das Ziffernblatt müssen wir nur einmal zeichnen
zeichne_ziffernblatt()

# Hauptschleife für die Bewegung
try:
    while True:
        # Aktuelle Zeit holen
        zeit_jetzt = time.localtime()
        stunde = zeit_jetzt.tm_hour % 12
        minute = zeit_jetzt.tm_min
        sekunde = zeit_jetzt.tm_sec

        # Winkel berechnen (90 Grad ist oben bei der 12)
        winkel_sek = 90 - (sekunde * 6)
        winkel_min = 90 - (minute * 6 + sekunde * 0.1)
        winkel_std = 90 - (stunde * 30 + minute * 0.5)

        # Zeiger zeichnen
        zeichne_zeiger(zeiger_std, 100, winkel_std)
        zeichne_zeiger(zeiger_min, 150, winkel_min)
        zeichne_zeiger(zeiger_sek, 180, winkel_sek)

        # Erst jetzt das fertige Bild auf dem Bildschirm anzeigen
        screen.update()
        
        # Kurze Pause vor der nächsten Sekunde
        time.sleep(0.2)

except turtle.Terminator:
    print("Uhr wurde geschlossen.")
