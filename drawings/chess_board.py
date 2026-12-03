
import turtle
import math

screen = turtle.Screen()
screen.setup(1100, 850)
screen.bgcolor("#242321")
screen.title("Detailed Wooden Chessboard")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

def poly(points, shade, outline="#21170f", width=2):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.pensize(width)
    t.pencolor(outline)
    t.fillcolor(shade)
    t.begin_fill()
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()
    t.penup()

def line(x1, y1, x2, y2, shade, width=2):
    t.penup()
    t.goto(x1, y1)
    t.pendown()
    t.pensize(width)
    t.pencolor(shade)
    t.goto(x2, y2)
    t.penup()

def ellipse(x, y, rx, ry, shade, outline=None):
    t.penup()
    t.goto(x + rx, y)
    t.pendown()
    t.pensize(2)
    t.pencolor(outline if outline else shade)
    t.fillcolor(shade)
    t.begin_fill()
    for i in range(73):
        a = math.radians(i * 5)
        t.goto(x + rx * math.cos(a), y + ry * math.sin(a))
    t.end_fill()
    t.penup()

# Board shadow
poly([(-365,-220),(365,-220),(410,-175),(-320,-175)],
     "#100e0c")

# Main wooden base
poly([(-390,-205),(390,-205),(435,-155),(-345,-155)],
     "#54321f")

poly([(-390,-205),(390,-205),(390,-165),(-390,-165)],
     "#754727")

# Base trim
line(-380,-194,380,-194,"#bd8750",3)
line(-380,-176,380,-176,"#2e1b11",3)

# Board outer wooden frame
poly([(-370,-165),(370,-165),(410,-120),(-330,-120)],
     "#754728")

# Frame highlights
line(-360,-155,365,-155,"#d9a46c",3)
line(-320,-128,405,-128,"#b77b43",3)

# Board dimensions
left = -310
bottom = -105
size = 77
depth_x = 5
depth_y = 3

# Chessboard squares
for row in range(8):
    for col in range(8):
        x = left + col * size
        y = bottom + row * size

        if (row + col) % 2 == 0:
            shade = "#e4bc82"
        else:
            shade = "#59351f"

        poly([(x,y),(x+size,y),
              (x+size+depth_x,y+size+depth_y),
              (x+depth_x,y+size+depth_y)],
             shade, "#352116", 1)

# Fine board grid
for i in range(9):
    x = left + i * size
    line(x,bottom,x+depth_x,bottom+8*size+depth_y,
         "#2a1b12",1)

for i in range(9):
    y = bottom + i * size
    line(left,y,left+8*size+depth_x,y+depth_y,
         "#2a1b12",1)

# Decorative coordinate markers instead of text
for i in range(8):
    x = left + i * size + size/2
    ellipse(x,-143,3,3,"#e8c18c")
    ellipse(-342,bottom+i*size+size/2,3,3,"#e8c18c")

# Piece drawing
def piece(x, y, kind, shade_name):
    white = shade_name == "white"

    if white:
        main = "#ead8b8"
        dark = "#a58b68"
        light = "#fff0d1"
        outline = "#70543a"
    else:
        main = "#292521"
        dark = "#11100f"
        light = "#61564b"
        outline = "#090807"

    # Shadow
    ellipse(x+5,y-7,23,9,"#17120e")

    # Base foot
    ellipse(x,y,24,9,dark,outline)
    ellipse(x,y+3,22,8,main,outline)
    ellipse(x,y+6,17,5,light,outline)

    # Pawn
    if kind == "p":
        poly([(x-11,y+8),(x+11,y+8),
              (x+8,y+30),(x-8,y+30)],
             main,outline)

        ellipse(x,y+34,9,9,main,outline)
        ellipse(x-3,y+37,3,3,light)

    # Rook
    elif kind == "r":
        poly([(x-13,y+8),(x+13,y+8),
              (x+10,y+40),(x-10,y+40)],
             main,outline)

        poly([(x-17,y+39),(x+17,y+39),
              (x+17,y+49),(x-17,y+49)],
             main,outline)

        for i in range(3):
            xx = x-12+i*12
            poly([(xx-4,y+49),(xx+4,y+49),
                  (xx+4,y+61),(xx-4,y+61)],
                 main,outline,1)

    # Knight
    elif kind == "n":
        poly([(x-12,y+8),(x+12,y+8),
              (x+9,y+28),(x-9,y+28)],
             main,outline)

        poly([(x-10,y+27),(x+9,y+27),
              (x+12,y+42),(x+2,y+50),
              (x-10,y+43)],
             main,outline)

        poly([(x-8,y+43),(x+5,y+47),
              (x+13,y+63),(x+4,y+70),
              (x-8,y+60)],
             main,outline)

        ellipse(x+4,y+65,3,3,outline)

    # Bishop
    elif kind == "b":
        poly([(x-12,y+8),(x+12,y+8),
              (x+8,y+37),(x-8,y+37)],
             main,outline)

        ellipse(x,y+40,12,7,main,outline)
        ellipse(x,y+51,9,9,main,outline)
        ellipse(x,y+62,5,5,light,outline)
        line(x-5,y+48,x+5,y+54,outline,2)

    # Queen
    elif kind == "q":
        poly([(x-13,y+8),(x+13,y+8),
              (x+9,y+43),(x-9,y+43)],
             main,outline)

        ellipse(x,y+46,12,6,main,outline)

        for i in range(5):
            a = math.radians(200+i*35)
            xx = x+12*math.cos(a)
            yy = y+52+12*math.sin(a)
            ellipse(xx,yy,4,4,light,outline)

        ellipse(x,y+63,7,6,main,outline)

    # King
    elif kind == "k":
        poly([(x-14,y+8),(x+14,y+8),
              (x+9,y+45),(x-9,y+45)],
             main,outline)

        ellipse(x,y+47,13,7,main,outline)
        ellipse(x,y+58,9,9,main,outline)

        # Crown cross
        line(x,y+64,x,y+83,light,4)
        line(x-9,y+75,x+9,y+75,light,4)

    # Decorative rings
    line(x-9,y+13,x+9,y+13,light,1)

    if kind != "p":
        line(x-7,y+20,x+7,y+20,dark,1)

# Piece arrangement
back = ["r","n","b","q","k","b","n","r"]

for col in range(8):
    x = left + col*size + size/2
    y = bottom + size/2

    piece(x,y,"p","white")
    piece(x,y+6*size,"p","black")

    piece(x,y-size,back[col],"white")
    piece(x,y+7*size,back[col],"black")

# Board center decoration instead of text
ellipse(0,205,20,9,"#b38a59")
ellipse(0,205,12,5,"#352116")
ellipse(0,205,5,2,"#d9b27c")

# Wood grain on the frame
for i in range(12):
    x = -320 + i*55
    line(x,-151,x+18,-148,"#d5a16a",1)

# Decorative corner details
for x in [-370,370]:
    for y in [-190,-180]:
        ellipse(x,y,2,2,"#d7b17b")

# Additional frame engravings
for i in range(7):
    x = -280 + i*80
    line(x,-160,x+25,-160,"#a87545",1)
    ellipse(x+12,-160,2,2,"#e0b47b")

screen.update()
turtle.done()
