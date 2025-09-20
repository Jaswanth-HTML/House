import turtle

turtle.Screen().bgcolor("Blue")

sc = turtle.Screen()
sc.setup(600, 600)

con = turtle.Turtle()

# roof of the house
con.forward(100)

con.left(120)
con.forward(100)

con.left(120)
con.forward(100)
con.fillcolor("Green")

# Main part of the house
con.left(30)

con.forward(100)

con.left(90)
con.forward(100)

con.left(90)
con.forward(100)

con.left(90)
con.forward(100)
con.fillcolor("Yellow")

# Windows of the house
con.penup()
con.goto(35, -50)

con.pendown()
con.forward(20)

con.left(90)
con.forward(20)

con.left(90)
con.forward(20)

con.left(90)
con.forward(20)
con.fillcolor("Red")

# door of the window
con.penup()
con.goto(80, -100)

con.pendown()
con.forward(40)

con.left(90)
con.forward(20)

con.left(90)
con.forward(40)
con.fillcolor("Orange")