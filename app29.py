import turtle
import time

# Setup
t = turtle.Turtle()
s = turtle.Screen()
colors = ('red', 'orange', 'yellow', 'green', 'blue', 'purple')
s.bgcolor('black')
t.speed(0)
t.hideturtle()

# Store steps: each step is (distance, turn angle, color, width)
steps = []

# Draw and record
for x in range(150):
    distance = x
    angle = 120
    color = colors[x % len(colors)]
    width = x / 100 + 1

    t.pencolor(color)
    t.width(width)
    t.forward(distance)
    t.left(angle)

    steps.append((distance, angle, width))

# Pause before erasing
time.sleep(1)

# Reset turtle to starting position
t.penup()
t.home()
t.setheading(0)
t.pendown()

# Erase by replaying same steps in black
for distance, angle, width in steps:
    t.pencolor('black')
    t.width(width + 2)  # Slightly thicker to cover
    t.forward(distance)
    t.left(angle)

# Exit on click
s.exitonclick()
