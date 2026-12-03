
import turtle
import math

screen = turtle.Screen()
screen.setup(1100, 750)
screen.bgcolor("#24272b")
screen.title("Vintage Audiophile Turntable")
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# DRAWING FUNCTIONS

def rect(x,y,w,h,color,outline=None):
    if outline == None:
        outline=color
    t.penup()
    t.goto(x,y)
    t.pencolor(outline)
    t.fillcolor(color)
    t.pensize(1)
    t.pendown()
    t.begin_fill()
    t.goto(x+w,y)
    t.goto(x+w,y+h)
    t.goto(x,y+h)
    t.goto(x,y)
    t.end_fill()
    t.penup()

def poly(points,color,outline=None):
    if outline == None:
        outline=color
    t.penup()
    t.goto(points[0])
    t.pencolor(outline)
    t.fillcolor(color)
    t.pendown()
    t.begin_fill()
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()
    t.penup()

def circ(x,y,r,color,outline=None):
    if outline == None:
        outline=color
    t.penup()
    t.goto(x,y-r)
    t.pencolor(outline)
    t.fillcolor(color)
    t.pendown()
    t.begin_fill()
    t.circle(r)
    t.end_fill()
    t.penup()

def line(x1,y1,x2,y2,color,width=1):
    t.penup()
    t.goto(x1,y1)
    t.pencolor(color)
    t.pensize(width)
    t.pendown()
    t.goto(x2,y2)
    t.penup()
    t.pensize(1)

def ellipse(x,y,rx,ry,color,width=1):
    for a in range(0,360,4):
        b=a+4
        aa=math.radians(a)
        bb=math.radians(b)
        line(
            x+rx*math.cos(aa),
            y+ry*math.sin(aa),
            x+rx*math.cos(bb),
            y+ry*math.sin(bb),
            color,width
        )

# BACKGROUND SHADOW

ellipse(0,-150,390,60,"#17191b",3)

# RUBBER FEET

for x in [-300,300]:
    for y in [-225,175]:
        circ(x,y,22,"#111214")
        circ(x,y,16,"#35383a")
        circ(x,y,9,"#191b1d")

# WOODEN CABINET BODY

poly([
    (-365,-190),(330,-190),
    (370,-155),(370,165),
    (330,200),(-365,200)
],"#704728")

# Cabinet front face

rect(-365,-190,695,345,"#875a35")

# Wood grain

for y in range(-175,150,13):
    line(-350,y,320,y+2,"#714728",1)

for x in range(-330,300,75):
    line(x,-180,x+8,140,"#9c7048",1)

# Cabinet side panel

poly([
    (330,-190),(370,-155),
    (370,165),(330,200)
],"#543821")

for y in range(-150,160,30):
    line(342,y,360,y+15,"#755033")

# Front decorative wood strips

rect(-365,-190,695,9,"#573921")
rect(-365,148,695,8,"#a5794d")

line(-355,135,320,135,"#ad8256",2)
line(-355,-165,320,-165,"#573a25",2)

# Wooden veneer grain details

for x in range(-340,300,38):
    line(x,-150,x+12,-120,"#a67b50")
    line(x+10,-80,x+25,-65,"#674529")
    line(x+5,20,x+18,45,"#a4774c")
    line(x,100,x+20,115,"#b18459")

# METAL TOP PLATE

poly([
    (-340,125),(300,125),
    (335,155),(-305,155)
],"#777b7d")

poly([
    (-340,125),(300,125),
    (300,130),(-340,130)
],"#a5a5a1")

# MAIN TURNTABLE PLATTER

# Outer shadow
ellipse(-40,8,220,174,"#17191b",5)

# Outer metal platter
ellipse(-40,18,215,170,"#353a3d",5)
ellipse(-40,18,209,164,"#8b8e8c",3)
ellipse(-40,18,202,157,"#45494b",3)

# Platter outer rim highlights

ellipse(-40,18,198,153,"#b2b4b0",2)
ellipse(-40,18,193,148,"#242729",2)

# Rubber mat

ellipse(-40,18,185,140,"#111315",3)
ellipse(-40,18,180,135,"#25282a",2)

# Vinyl record

ellipse(-40,18,175,130,"#090b0d",2)

# Vinyl grooves

for r in range(125,43,-4):
    ellipse(-40,18,r*1.34,r,"#34383a")

for r in range(122,45,-9):
    ellipse(-40,18,r*1.34,r,"#111416")

# Vinyl subtle reflections

ellipse(-40,18,165,123,"#44484a")
ellipse(-40,18,158,117,"#181b1d")
ellipse(-40,18,145,108,"#383c3e")
ellipse(-40,18,138,102,"#17191b")
ellipse(-40,18,110,82,"#34383b")
ellipse(-40,18,104,77,"#111416")

# Record centre label

circ(-40,18,43,"#d2a85c")
circ(-40,18,39,"#b98139")
circ(-40,18,34,"#e0bb76")
circ(-40,18,29,"#b17a37")

# Label decorative rings

ellipse(-40,18,31,23,"#e8c98c",2)
ellipse(-40,18,24,18,"#80532b",1)

# Label text-like decorative marks

for angle in range(0,360,45):
    a=math.radians(angle)
    circ(
        -40+22*math.cos(a),
        18+16*math.sin(a),
        1.5,
        "#664321"
    )

# Centre spindle

circ(-40,18,9,"#999c9d")
circ(-40,18,6,"#d3d5d2")
circ(-40,18,3,"#55595b")
circ(-40,18,1.5,"#eeeeeb")

# TONEARM BASE

circ(235,125,38,"#24282a")
circ(235,125,32,"#777c7d")
circ(235,125,26,"#303437")
circ(235,125,18,"#a3a5a2")
circ(235,125,12,"#45494b")
circ(235,125,5,"#d1d1cb")

# Tonearm mounting bolts

for angle in range(0,360,90):
    a=math.radians(angle)
    circ(
        235+29*math.cos(a),
        125+29*math.sin(a),
        3,
        "#d5d5d0"
    )

# Tonearm support

rect(225,95,20,15,"#737879")
rect(230,90,10,10,"#b3b6b3")

# Main tonearm tube

line(235,125,175,87,"#b8babb",9)
line(235,125,175,87,"#e2e2df",4)
line(175,87,100,48,"#999e9f",8)
line(175,87,100,48,"#e1e2df",3)

# Tonearm reflection

line(232,128,174,91,"#ffffff",1)
line(172,90,102,51,"#d7dcda",1)

# Tonearm counterweight

circ(250,135,23,"#44494b")
circ(250,135,18,"#85898a")
circ(250,135,13,"#333739")
ellipse(250,135,17,17,"#b8bab6",2)

# Counterweight markings

for angle in range(0,360,30):
    a=math.radians(angle)
    line(
        250+16*math.cos(a),
        135+16*math.sin(a),
        250+20*math.cos(a),
        135+20*math.sin(a),
        "#d9d9d4"
    )

# Counterweight rear cap

circ(270,135,7,"#aeb1af")
circ(270,135,3,"#424648")

# Tonearm headshell

poly([
    (100,48),(75,38),(60,20),
    (70,10),(91,25),(108,42)
],"#858a8b")

poly([
    (75,35),(65,23),(73,18),(91,31)
],"#c4c7c4")

# Cartridge

poly([
    (65,22),(83,9),(90,-5),
    (69,-11),(54,5)
],"#272c30")

poly([
    (65,18),(79,5),(85,-3),
    (68,-5),(58,6)
],"#60686a")

# Cartridge details

circ(73,5,3,"#c6a24f")
line(70,-8,62,-23,"#d5d5d0",2)
line(62,-23,60,-27,"#ffffff",1)

# Stylus tip

circ(60,-28,2,"#e0d6b7")

# Anti-skating control

circ(190,145,12,"#555b5d")
circ(190,145,8,"#a8aaa6")
circ(190,145,3,"#383c3e")

# Anti-skating dial marks

for angle in range(0,360,45):
    a=math.radians(angle)
    line(
        190+9*math.cos(a),
        145+9*math.sin(a),
        190+11*math.cos(a),
        145+11*math.sin(a),
        "#deded7"
    )

# TONEARM REST

rect(265,50,35,9,"#4a4e50")
rect(272,58,8,17,"#9da09d")
circ(276,76,5,"#b7b9b4")

# Tonearm locking clip

poly([
    (267,70),(285,70),(287,76),
    (270,78)
],"#b9bdb9")

# CONTROL PANEL

rect(-310,-140,195,65,"#272a2c")
rect(-305,-135,185,55,"#363a3b")

# Control panel edge

line(-303,-82,-122,-82,"#8d9290",2)
line(-303,-130,-122,-130,"#151719",2)

# Start / stop button

circ(-260,-108,17,"#171a1b")
circ(-260,-108,13,"#b5b8b5")
circ(-260,-108,9,"#33383a")
circ(-260,-108,5,"#9b9e9c")

# Button indicator

circ(-260,-108,2,"#e3d5a4")

# Speed selection buttons

for x in [-205,-170]:
    circ(x,-108,12,"#17191b")
    circ(x,-108,9,"#858988")
    circ(x,-108,5,"#373c3e")
    circ(x,-108,2,"#d0d0cb")

# Control markings

line(-220,-88,-220,-94,"#d2d1c9",1)
line(-185,-88,-185,-94,"#d2d1c9",1)

# Pitch adjustment slider

rect(-300,-158,165,5,"#111416")
rect(-230,-162,10,13,"#b8bcb9")
rect(-228,-160,6,9,"#656a6b")

line(-295,-155,-290,-155,"#d5d5d0")
line(-140,-155,-135,-155,"#d5d5d0")

# SPEED CONTROL

circ(300,-105,24,"#25292b")
circ(300,-105,20,"#a3a6a3")
circ(300,-105,15,"#353a3c")
circ(300,-105,9,"#737879")
circ(300,-105,4,"#d2d4ce")

# Knob grooves

for angle in range(0,360,30):
    a=math.radians(angle)
    line(
        300+16*math.cos(a),
        -105+16*math.sin(a),
        300+19*math.cos(a),
        -105+19*math.sin(a),
        "#e0e0da"
    )

# CONTROL INDICATOR

circ(300,-65,5,"#c4a45d")
circ(300,-65,2,"#f3dc9b")

# POWER SOCKET / BACK PANEL

rect(-320,170,75,12,"#343638")
rect(-310,173,55,6,"#181a1b")

# Decorative screws

for x in [-340,310]:
    for y in [-175,135]:
        circ(x,y,4,"#c3bca9")
        line(x-2,y,x+2,y,"#55595a")

# METAL EDGE TRIM

line(-360,190,330,190,"#d1b18a",3)
line(-360,-190,330,-190,"#48301f",3)

# FINAL REFLECTIONS

line(-350,155,-320,155,"#e1bd8d",2)
line(-350,-185,-300,-185,"#aa8057",2)

# UPDATE

screen.update()
turtle.done()
