from turtle import Turtle

START_POSITION = [-20, 0, 20]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake():
    
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for position in START_POSITION:
            self.add_segment(position)
    
    def add_segment(self, position):
        segment = Turtle(shape="square")
        segment.color("white")
        segment.penup()
        segment.goto(x=position,y=0)
        self.segments.append(segment)
    
    def move(self):
        for snakes in range(len(self.segments) - 1, 0,-1):
            xcord = self.segments[snakes - 1].xcor()
            ycord = self.segments[snakes - 1].ycor()
            self.segments[snakes].goto(xcord, ycord)
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.seth(UP)
    
    def down(self):
        if self.head.heading() != UP:
            self.head.seth(DOWN)
    
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.seth(LEFT)
    
    def right(self):
        if self.head.heading() != LEFT:
            self.head.seth(RIGHT)

    def grow(self):
        self.add_segment(self.segments[-1].xcor())
    
