import turtle
import time
import random
from apple import Apple
from snake import Snake
    # Setup screen
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("blue")
screen.title("🐍 Snake Eats Apple 🍎")
screen.tracer(0)

snake = Snake()
apple = Apple()
score = 0
speed = 20

# Controls
turtle.listen()
turtle.onkeypress(snake.up, "Up")
turtle.onkeypress(snake.down, "Down")
turtle.onkeypress(snake.left, "Left")
turtle.onkeypress(snake.right, "Right")

score = 0
# Game loop
game_on = True
while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move(speed)

    # Eat apple
    if snake.head.distance(apple) < 15:
        apple.refresh()
        snake.grow()
        score += 1
        screen.title(f"Score: {score}")

    # Wall collision
    if abs(snake.head.xcor()) > 290 or abs(snake.head.ycor()) > 290:
        screen.title(f"Game Over! Final Score: {score}")
        break

    # Tail collision
    for seg in snake.segments[1:]:
        if snake.head.distance(seg) < 10:
            screen.title(f"Game Over! Final Score: {score}")
            game_on = False
            break

screen.mainloop()

