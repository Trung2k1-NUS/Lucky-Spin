import turtle
import random
import time

# Cài đặt màn hình
screen = turtle.Screen()
screen.title("Flappy Bird với Turtle")
screen.bgcolor("skyblue")
screen.setup(width=500, height=600)
screen.tracer(0)

# Tạo chim
bird = turtle.Turtle()
bird.shape("circle")
bird.color("yellow")
bird.penup()
bird.goto(-100, 0)
bird.dy = 0

# Danh sách ống
pipes = []

# Hàm tạo ống
def create_pipe():
    gap_size = 100
    pipe_width = 40
    
    top_pipe = turtle.Turtle()
    top_pipe.shape("square")
    top_pipe.color("green")
    top_pipe.shapesize(stretch_wid=15, stretch_len=2)
    top_pipe.penup()
    top_pipe.goto(200, random.randint(50, 250) + gap_size)
    pipes.append(top_pipe)
    
    bottom_pipe = turtle.Turtle()
    bottom_pipe.shape("square")
    bottom_pipe.color("green")
    bottom_pipe.shapesize(stretch_wid=15, stretch_len=2)
    bottom_pipe.penup()
    bottom_pipe.goto(200, top_pipe.ycor() - 2 * gap_size - 30)
    pipes.append(bottom_pipe)

# Hàm chim nhảy
def flap():
    bird.dy = 7

screen.listen()
screen.onkey(flap, "space")

# Tạo ống ban đầu
create_pipe()

# Vòng lặp chính
while True:
    bird.dy -= 0.5  # Trọng lực
    bird.sety(bird.ycor() + bird.dy)
    
    for pipe in pipes:
        pipe.setx(pipe.xcor() - 3)
        
        if pipe.xcor() < -250:
            pipe.hideturtle()
            pipes.remove(pipe)
    
    if len(pipes) < 2:
        create_pipe()
    
    if bird.ycor() < -280 or bird.ycor() > 280:
        print("Game Over!")
        break
    
    for pipe in pipes:
        if bird.xcor() + 10 > pipe.xcor() - 20 and bird.xcor() - 10 < pipe.xcor() + 20:
            if bird.ycor() + 10 > pipe.ycor() - 75 and bird.ycor() - 10 < pipe.ycor() + 75:
                print("Game Over!")
                break
    
    screen.update()
    time.sleep(0.02)

turtle.done()
