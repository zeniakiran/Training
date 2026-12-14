# ================================================
# ACTIVITY - NEON MANDALA

# PART 1 - SET UP THE SCREEN
# Create a screen where the drawing will appear.
# Set the background color to black.
# Give the drawing window a title.

import turtle

canvas = turtle.Screen()
canvas.bgcolor("black")
canvas.title("Neon Mandala")


# PART 2 - CREATE THE DRAWING PEN
# Create a turtle object to draw the pattern.
# Set the drawing speed to the fastest.
# Hide the turtle arrow so only the drawing is visible.

pen = turtle.Turtle()
pen.speed("fastest")
pen.hideturtle()


# PART 3 - DRAW THE OUTER COLOR SPIRAL
# forward() moves the pen forward.
# right(91) turns the pen 91 degrees.
# The loop repeats 80 times.
# The distance increases with every round.
# The colors change one by one using the color list.

spiral_colors = ["red", "orange", "yellow", "lime", "cyan", "violet", "pink", "white"]

for count in range(80):
    pen.color(spiral_colors[count % len(spiral_colors)])
    pen.width(2)
    pen.forward(count * 2)
    pen.right(91)


# PART 4 - DRAW A FILLED STAR
# Lift the pen and move it to a new position.
# Set the direction of the pen to 90 degrees.
# Put the pen down to start drawing.
# Choose the border and filling colors.
# Draw a 5-pointed star and fill it with yellow.

pen.penup()
pen.goto(0, -60)
pen.setheading(90)
pen.pendown()

pen.color("gold", "yellow")
pen.begin_fill()

for count in range(5):
    pen.forward(130)
    pen.right(144)

pen.end_fill()


# PART 5 - DRAW THE INNER PETAL RING
# Move the pen to the center of the screen.
# Create a list of colors for the petals.
# The outer loop repeats 36 times.
# The inner loop draws a square-shaped petal.
# Each petal is filled with a different color.
# Turn the pen 10 degrees after drawing each petal.

pen.penup()
pen.goto(0, 0)
pen.pendown()

flower_colors = ["cyan", "lime", "violet", "orange", "deeppink"]

for count in range(36):

    pen.color(flower_colors[count % len(flower_colors)],
              flower_colors[(count + 2) % len(flower_colors)])

    pen.begin_fill()

    for side in range(4):
        pen.forward(55)
        pen.right(90)

    pen.end_fill()
    pen.right(10)


# KEEP THE DRAWING WINDOW OPEN
turtle.done()