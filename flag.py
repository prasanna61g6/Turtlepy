import turtle as t 

#screen setup
t.setup(width=800, height=500)
t.bgcolor("white")
t.title("Indian Flag")

#create turtle object
flag = t.Turtle()
flag.speed(10)

#function to draw rectangle
def draw_rectangle(color, x, y):
    flag.penup()
    flag.goto(x,y)
    flag.pendown()
    flag.fillcolor(color)
    flag.begin_fill()
    for i in range(2):
        flag.forward(400)
        flag.right(90)
        flag.forward(100)
        flag.right(90)
    flag.end_fill()
    
#draw saffron
draw_rectangle("#FF9933", -200, 150)

#draw white
draw_rectangle("white", -200, 50)

#draw green
draw_rectangle("#138808", -200, -50)

#draw Ashoka Chakra
def draw_chakra(cx, cy, r=50):
    flag.color("#000088")
    flag.pensize(2)
    
    #outer ring(start at bottom so = (cx,xy))
    flag.penup()
    flag.goto(cx,cy-r)
    flag.setheading(0)
    flag.pendown()
    flag.circle(r)
    
    #small inner circle
    flag.penup()
    flag.goto(cx, cy - r * 0.08)
    flag.setheading(0)
    flag.pendown()
    flag.circle(r * 0.08)
    
    #24 spikes
    flag.penup()
    flag.goto(cx,cy)
    for i in range(24):
        flag.setheading(i * 15)
        flag.pendown()
        flag.forward(r * 0.92)
        flag.penup()
        flag.goto(cx,cy)
        
draw_chakra(0,0,50)

flag.hideturtle()
t.done()