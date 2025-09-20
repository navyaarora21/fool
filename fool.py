import turtle
import math

# to bbg from babydoll

screen = turtle.Screen()
screen.bgcolor("black")  

pen = turtle.Turtle()
pen.speed(10)
pen.width(3)

def draw_heart(radius, color, x_offset, y_offset):
    pen.color(color)
    pen.pensize(3)
    pen.penup()
    
    pen.goto(x_offset, y_offset)
    pen.pendown()
    
    pen.begin_fill()
    
    for t in range(200):
        angle = t * 2 * math.pi / 200
        x = radius * (16 * math.sin(angle) ** 3) + x_offset
        y = radius * (13 * math.cos(angle) - 5 * math.cos(2 * angle) - 2 * math.cos(3 * angle) - math.cos(4 * angle)) + y_offset
        pen.goto(x, y)
    
    pen.end_fill()
    pen.penup()

# Function to display text inside the heart
def draw_text(x_offset, y_offset):
    pen.goto(x_offset - 110, y_offset - 30)  # Shifted left
    pen.color("white")
    pen.write("Happy Valentine's Navya!", font=("Arial", 14, "bold"))

    pen.goto(x_offset - 50, y_offset - 60)  # Adjusted lower and slightly right
    pen.write("I Love You", font=("Arial", 18, "bold"))

# Function to draw a rose
def draw_flower(x_offset, y_offset):
    pen.goto(x_offset, y_offset)  # Rose positioned on the left
    pen.pendown()
    pen.color("white")  # Rose outline color changed to white
    pen.left(90)
    pen.fd(100)
    pen.right(90)

    # Flower base
    pen.fillcolor("red")
    pen.begin_fill()
    pen.circle(10, 180)
    pen.circle(25, 110)
    pen.left(50)
    pen.circle(60, 45)
    pen.circle(20, 170)
    pen.right(24)
    pen.fd(30)
    pen.left(10)
    pen.circle(30, 110)
    pen.fd(20)
    pen.left(40)
    pen.circle(90, 70)
    pen.circle(30, 150)
    pen.right(30)
    pen.fd(15)
    pen.circle(80, 90)
    pen.left(15)
    pen.fd(45)
    pen.right(165)
    pen.fd(20)
    pen.left(155)
    pen.circle(150, 80)
    pen.left(50)
    pen.circle(150, 90)
    pen.end_fill()

    # Petals
    pen.left(150)
    pen.circle(-90, 70)
    pen.left(20)
    pen.circle(75, 105)
    pen.setheading(60)
    pen.circle(80, 98)
    pen.circle(-90, 40)

    # Leaves
    pen.left(180)
    pen.circle(90, 40)
    pen.circle(-80, 98)
    pen.setheading(-83)
    pen.fd(30)
    pen.left(90)
    pen.fd(25)
    pen.left(45)
    pen.fillcolor("green")
    pen.begin_fill()
    pen.circle(-80, 90)
    pen.right(90)
    pen.circle(-80, 90)
    pen.end_fill()

    pen.right(135)
    pen.fd(60)
    pen.left(180)
    pen.fd(85)
    pen.left(90)
    pen.fd(80)

    # Second leaf
    pen.right(90)
    pen.right(45)
    pen.fillcolor("green")
    pen.begin_fill()
    pen.circle(80, 90)
    pen.left(90)
    pen.circle(80, 90)
    pen.end_fill()

    pen.left(135)
    pen.fd(60)
    pen.left(180)
    pen.fd(60)
    pen.right(90)
    pen.circle(200, 60)

# Draw everything in order
pen.speed(1)

rose_x, rose_y = -150, 50  # Rose on the left
heart_x, heart_y = 100, -50  # Heart on the right

draw_flower(rose_x, rose_y)  # Draw rose first on the left
draw_heart(10, "red", heart_x, heart_y)  # Draw heart on the right
draw_text(heart_x, heart_y + 50)  # Adjust text inside the heart

# Hide the turtle
pen.hideturtle()

# Keep the window open
turtle.done()