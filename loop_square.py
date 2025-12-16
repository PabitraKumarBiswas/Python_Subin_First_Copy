import turtle

turtle.shape("turtle")
turtle.speed(1)
turtle.color("blue")

for i in range(4):
    turtle.forward(300)
    turtle.left(90)

# turtle.backward(500)

turtle.exitonclick()