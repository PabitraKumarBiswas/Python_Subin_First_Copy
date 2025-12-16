import turtle

turtle.shape("turtle")
turtle.speed(1)
turtle.color("blue")

for side_length in range (200, 700, 50):
    for i in range(4):
        turtle.forward(side_length)
        turtle. left(90)
turtle.exitonclick()