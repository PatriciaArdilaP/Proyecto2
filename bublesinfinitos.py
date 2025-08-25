import turtle
ventana = turtle.Screen()
ventana.bgcolor("black")  
import turtle
t = turtle.Turtle()
t.speed(0)
t.color('seagreen')

# Escribe tu código aquí

i = 0 # Acumulador
while True:
    t.forward(i)
    t.right(91)
    i = i + 1  

turtle.done()