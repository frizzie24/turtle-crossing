from turtle import Turtle

STARTING_POSITION = (0, -280)

class Player(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.setheading(90)
        self.penup()
        self.reset_position()

    def move_turtle(self):
        self.forward(15)

    def reset_position(self):
        self.goto(STARTING_POSITION)