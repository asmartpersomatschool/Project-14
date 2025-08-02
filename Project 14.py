#Write a program to draw a square using a turtle library?
import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")  # Set the background color to black
screen.title("Colorful Square")

# Create a turtle object
pen = turtle.Turtle()
pen.speed(1)  # Set the drawing speed (1 is slow, 10 is fast, 0 is fastest)
pen.pensize(3) # Set the pen thickness

colors = ["red", "orange", "yellow", "green"] # Define a list of colors for the sides
side_length = 150 # Define the length of each side of the square

# Draw the square with different colored sides
for i in range(4):
    pen.pencolor(colors[i])  # Set the pen color for the current side
    pen.forward(side_length)  # Move the turtle forward
    pen.right(90)  # Turn the turtle 90 degrees right

# Keep the window open until closed manually
turtle.done()