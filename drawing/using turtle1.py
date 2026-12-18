import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colorful Spiral")

pen = turtle.Turtle()
pen.speed(0)
pen.width(2)

colors = ["red", "orange", "yellow",

          "green", "cyan", "blue", "purple"]

for i in range(200):
    pen.color(colors[i % len(colors)])
    pen.forward(i * 1.5)
    pen.right(59)

turtle.done()