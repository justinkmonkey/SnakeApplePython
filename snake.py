import turtle
# Snake class
class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        # Create 3 starting segments spaced by 20 pixels
        for i in range(3):
            self.add_segment((-20 * i, 0))

    def add_segment(self, position):
        seg = turtle.Turtle("square")
        seg.color("green")
        seg.penup()
        seg.goto(position)
        self.segments.append(seg)

    def grow(self):
        # Add a new segment at the tail
        tail = self.segments[-1]
        self.add_segment(tail.position())

    def move(self, speed=20):
        # Move segments from tail to head
        for i in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[i - 1].xcor()
            new_y = self.segments[i - 1].ycor()
            self.segments[i].goto(new_x, new_y)
        self.head.forward(speed)

    def up(self):
        if self.head.heading() != 270:
            self.head.setheading(90)

    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)

    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)

    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)
