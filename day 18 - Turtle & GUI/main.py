#####Turtle Intro######
import turtle as t
import random
import colorgram

tim = t.Turtle()
tim.shape("turtle")

def draw_box():
    for i in range(4):
        tim.forward(100)
        tim.right(90)

def dotted_line():
    for d in range(5):
        tim.forward(10)
        tim.penup()
        tim.forward(10)
        tim.pendown()

def draw_shape(sides):
    angle = 360 / sides
    for i in range(sides):
        tim.forward(100)
        tim.right(angle)
#draw_shape(sides)
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    tuple = (r, g, b)
    return tuple

def random_walk():
    tim.width(15)
    tim.speed(10)
    heading = [0, 90, 180, 270]
    for i in range(200):
        tim.color(random_color())
        tim.seth(random.choice(heading))
        tim.forward(20)

def spirograph(increment):
    heading = 0
    tim.speed("fastest")
    while heading < 360:
        tim.seth(heading)
        tim.color(random_color())
        tim.circle(100)
        heading += increment

def painting(rows, columns):
    color_list = [(252, 251, 246), (253, 247, 251), (236, 251, 243), (200, 10, 35), (247, 236, 37), (240, 244, 251), (239, 231, 3), (36, 216, 77), (223, 159, 61), (39, 79, 185), (28, 39, 159), (210, 73, 16), (17, 151, 18), (239, 39, 152), (65, 9, 27), (188, 14, 9), (216, 25, 127), (218, 140, 198), (223, 161, 7), (59, 12, 7)]
    tim.penup()
    tim.speed(0)
    tim.teleport(-250, -250)
    xcoord = -250
    ycoord = -250
    dots = 1
    while dots != (rows * columns + 1):
        tim.dot(20, random.choice(color_list))
        if dots % columns == 0:
            ycoord += 50
            xcoord = -250
            tim.sety(ycoord)
            tim.setx(xcoord)
        else:
            xcoord += 50
            tim.setx(xcoord)
        dots += 1
    tim.hideturtle()

#THIS WAS USED ONCE TO PULL THE COLORS FROM THE JPG AND CREATE THE LIST IN THE ABOVE DEFINITION
# colors = colorgram.extract("hirstspots.jpg", 20)
# rgb_colors = []
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r, g, b)
#     rgb_colors.append(new_color)
#print(rgb_colors)

t.colormode(255)
painting(10,10)
screen = t.Screen()
screen.exitonclick()
