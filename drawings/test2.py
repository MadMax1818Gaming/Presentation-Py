
import turtle
import math

screen = turtle.Screen()
screen.setup(1200, 560)
screen.bgcolor("#211f1d")
screen.title("Detailed Living Room Replica")
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# DRAWING FUNCTIONS

def rect(x, y, w, h, color, outline=None):
    if outline == None:
        outline = color
    t.penup()
    t.goto(x, y)
    t.pencolor(outline)
    t.fillcolor(color)
    t.pendown()
    t.begin_fill()
    t.goto(x+w, y)
    t.goto(x+w, y+h)
    t.goto(x, y+h)
    t.goto(x, y)
    t.end_fill()
    t.penup()

def poly(points, color, outline=None):
    if outline == None:
        outline = color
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

def circ(x, y, r, color, outline=None):
    if outline == None:
        outline = color
    t.penup()
    t.goto(x, y-r)
    t.pencolor(outline)
    t.fillcolor(color)
    t.pendown()
    t.begin_fill()
    t.circle(r)
    t.end_fill()
    t.penup()

def line(x1, y1, x2, y2, color, thickness=1):
    t.penup()
    t.goto(x1, y1)
    t.pencolor(color)
    t.pensize(thickness)
    t.pendown()
    t.goto(x2, y2)
    t.penup()
    t.pensize(1)

def ellipse(x, y, rx, ry, color):
    for i in range(0, 360, 10):
        a = math.radians(i)
        b = math.radians(i+10)
        line(
            x+rx*math.cos(a),
            y+ry*math.sin(a),
            x+rx*math.cos(b),
            y+ry*math.sin(b),
            color, 2
        )

# CEILING

rect(-450, 190, 900, 50, "#d4c5ac")
rect(-450, 185, 900, 7, "#a99b84")
rect(-450, 178, 900, 4, "#e2d4bd")

# Ceiling light reflections

for x in [-105, 115]:
    circ(x, 177, 13, "#b4a991")
    circ(x, 179, 10, "#fff2d3")
    circ(x, 181, 5, "#ffffff")
    circ(x-3, 183, 2, "#ffffff")

# WALL BASE

rect(-450, -195, 900, 375, "#a99e8d")

# STONE BRICK WALL

stone_colors = [
    "#bcb19e",
    "#a99e8c",
    "#c3b8a5",
    "#a69a88",
    "#b4a994",
    "#968b7c",
    "#c0b4a1"
]

for row in range(0, 12):
    y = -190 + row*31
    offset = 0
    if row % 2 == 1:
        offset = 28

    for col in range(0, 15):
        x = -450 + col*64 + offset

        if x < 450:
            color = stone_colors[(row*3+col*5) % 7]

            poly([
                (x,y),
                (x+59,y),
                (x+59,y+27),
                (x,y+27)
            ], color, "#817969")

            # Tiny surface scratches
            line(x+8,y+7,x+21,y+7,"#c8bdab")
            line(x+30,y+18,x+45,y+18,"#8d8375")

# LEFT DARK WALL

rect(-450, -80, 130, 270, "#151516")
rect(-443, -75, 116, 260, "#19191a")

# LEFT WALL BORDER

rect(-327, -190, 8, 380, "#72512e")
rect(-320, -190, 5, 380, "#b07e43")

# RIGHT WALL BORDER

rect(264, -190, 8, 380, "#75532e")
rect(272, -190, 5, 380, "#bd8950")

# DARTBOARD

circ(-390, 100, 57, "#111111")
circ(-390, 100, 53, "#282522")
circ(-390, 100, 47, "#a58b58")
circ(-390, 100, 42, "#242321")
circ(-390, 100, 35, "#b49b68")
circ(-390, 100, 29, "#262321")
circ(-390, 100, 22, "#b49a62")
circ(-390, 100, 16, "#252321")
circ(-390, 100, 10, "#b29a67")
circ(-390, 100, 5, "#242321")

# Dartboard divisions

for angle in range(0,360,18):
    a = math.radians(angle)
    line(
        -390,100,
        -390+43*math.cos(a),
        100+43*math.sin(a),
        "#d0b77c",1
    )

# Dartboard outer markings

for angle in range(0,360,30):
    a = math.radians(angle)
    circ(
        -390+49*math.cos(a),
        100+49*math.sin(a),
        1.5,
        "#e0c68b"
    )

# Dartboard darts

poly([(-375,120),(-368,126),(-380,126)],"#d2c6a5")
poly([(-375,120),(-368,126),(-375,113)],"#b5a27c")

# LEFT BOOKSHELF

rect(-318,-190,39,370,"#946b3e")
rect(-314,-190,30,370,"#b9854a")
rect(-310,-190,4,370,"#d1a36a")

for y in [-145,-65,15,95,165]:
    rect(-314,y,30,5,"#704a29")
    rect(-314,y+5,30,3,"#d0a16a")

# Books on left shelf

book_colors = [
    "#423a31","#5c4632","#252d36",
    "#6d563b","#302c28","#765b3b"
]

for shelf in range(0,4):
    y = -135+shelf*80
    for book in range(0,4):
        x = -310+book*7
        h = 28+(book%3)*8
        rect(x,y,5,h,book_colors[(book+shelf)%6])
        line(x+2,y+5,x+2,y+h-5,"#b39a75")

# RIGHT BOOKSHELF

rect(268,-190,42,370,"#966c3c")
rect(274,-190,30,370,"#c18d4c")
rect(302,-190,5,370,"#80552f")

for y in [-145,-65,15,95,165]:
    rect(274,y,30,5,"#74502e")
    rect(274,y+5,30,3,"#d0a06b")

for shelf in range(0,4):
    y = -135+shelf*80
    for book in range(0,4):
        x = 276+book*7
        h = 25+(book%3)*9
        rect(x,y,5,h,book_colors[(book+shelf+2)%6])
        line(x+2,y+5,x+2,y+h-5,"#b39a75")

# TELEVISION MOUNTING AREA

# TV shadow
rect(-137,-33,280,190,"#77766f")

# Television outer frame
rect(-135,-30,270,183,"#111214")
rect(-130,-25,260,173,"#252528")
rect(-125,-20,250,163,"#070a12")

# TV screen
rect(-121,-15,242,153,"#1a2538")

# Screen dark image
rect(-117,-11,234,145,"#1b2638")

# Movie image - curtains

poly([
    (-115,-10),(-95,-10),(-78,100),
    (-90,125),(-115,105)
], "#424b5b")

poly([
    (-90,-10),(-50,-10),(-40,95),
    (-55,125),(-80,115)
], "#707a8c")

poly([
    (60,-10),(95,-10),(110,115),
    (90,125),(70,90)
], "#424c5e")

poly([
    (85,-10),(115,-10),(115,120),
    (100,110)
], "#303b4d")

# Bright hanging fabric

poly([
    (-45,115),(-20,120),(5,95),
    (10,-10),(-20,-10),(-30,60)
], "#87909b")

poly([
    (-25,100),(-10,115),(0,80),
    (0,-10),(-30,-10)
], "#b0b5ba")

# TV image dark shadows

poly([
    (-5,-10),(30,-10),(20,35),
    (8,55),(-5,45)
], "#111a29")

poly([
    (35,20),(50,60),(60,75),
    (48,90),(30,60)
], "#111723")

# Screen reflection

poly([
    (-110,130),(-70,138),(-15,130),
    (15,135),(45,138),(100,128),
    (115,130),(115,138),(-110,138)
], "#354052")

line(-105,128,105,128,"#536174",1)

# TV frame reflections

line(-127,145,120,145,"#333b46",2)
line(-125,-21,120,-21,"#48494a",2)

# TV indicator light

circ(-123,-26,2,"#e4e2d5")
circ(116,-26,2,"#777c84")

# TV bottom logo area

rect(-20,-28,40,3,"#383a3c")

# LEFT SPEAKER

rect(-190,-5,38,140,"#151719")
rect(-186,-1,30,132,"#0c0e10")

# Speaker drivers

circ(-171,105,10,"#303438")
circ(-171,105,7,"#17191c")
circ(-171,105,3,"#55595c")

circ(-171,45,13,"#34383a")
circ(-171,45,9,"#17191a")
circ(-171,45,4,"#53575a")

# Speaker bottom logo

circ(-171,3,2,"#7d817f")

# RIGHT SPEAKER

rect(150,-5,38,140,"#151719")
rect(154,-1,30,132,"#0c0e10")

circ(169,105,10,"#303438")
circ(169,105,7,"#17191c")
circ(169,105,3,"#55595c")

circ(169,45,13,"#34383a")
circ(169,45,9,"#17191a")
circ(169,45,4,"#53575a")

circ(169,3,2,"#7d817f")

# SPEAKER CABLES

line(-170,-5,-155,-65,"#242426",2)
line(170,-5,185,-70,"#242426",2)

# SOUNDBAR

rect(-58,-91,130,39,"#202126")
rect(-55,-88,124,32,"#33343a")
rect(-50,-83,114,22,"#292b31")

for x in range(-45,65,8):
    line(x,-77,x,-69,"#41434a")

# Soundbar mounting brackets

rect(-40,-98,8,7,"#242426")
rect(55,-98,8,7,"#242426")

# TV CABLES

line(-100,-30,-110,-65,"#252425",2)
line(-110,-65,-95,-110,"#252425",2)
line(100,-30,115,-70,"#252425",2)
line(115,-70,100,-110,"#252425",2)

# WOODEN TV CABINET

# Cabinet shadow
rect(-195,-210,405,95,"#30271e")

# Main cabinet
rect(-180,-205,380,92,"#986b3f")
rect(-175,-200,370,8,"#c08a4e")

# Wood grain
for y in [-125,-140,-160,-180]:
    line(-170,y,190,y,"#80572f")

for x in [-150,-100,10,65,145]:
    line(x,-198,x+8,-115,"#b07b43")

# Left cabinet doors

rect(-170,-205,82,75,"#936337")
rect(-164,-198,70,62,"#a47643")
rect(-160,-192,62,50,"#8d6038")

# Door wood details

line(-155,-150,-105,-150,"#bd8a50")
line(-155,-180,-105,-180,"#704a2c")

# Right cabinet door

rect(105,-205,83,75,"#936337")
rect(111,-198,70,62,"#a47643")
rect(116,-192,60,50,"#8d6038")

line(120,-150,175,-150,"#bd8a50")
line(120,-180,175,-180,"#704a2c")

# Cabinet handles

rect(-128,-165,5,15,"#292622")
circ(-126,-151,4,"#28231e")
line(-126,-165,-126,-176,"#3c342b")

rect(140,-165,5,15,"#292622")
circ(142,-151,4,"#28231e")
line(142,-165,142,-176,"#3c342b")

# Centre open storage

rect(-80,-200,175,65,"#29231e")
rect(-75,-195,165,55,"#17191d")

# Centre shelf
rect(-75,-159,165,5,"#bd8b50")
rect(-75,-163,165,3,"#75502e")

# Storage objects and weights

for x in [-55,-20,20,55,80]:
    circ(x,-181,12,"#29343a")
    circ(x,-181,7,"#455057")
    circ(x,-181,3,"#252a2d")

# Horizontal objects
rect(-62,-190,30,8,"#394047")
rect(-25,-190,34,8,"#4a5053")
rect(30,-190,32,8,"#343a40")

# Right open compartment

rect(92,-200,90,60,"#1c1e21")
rect(98,-195,78,48,"#101216")

# Stored items

for x in [110,135,158]:
    ellipse(x,-176,13,6,"#55595b")
    ellipse(x,-174,9,3,"#96928a")

# Lower cabinet sections

rect(-170,-230,340,25,"#79522f")
rect(-165,-225,330,18,"#9a6b3b")

rect(-75,-225,75,18,"#382a20")
rect(15,-225,75,18,"#382a20")

# Cabinet feet

rect(-165,-235,12,8,"#33251b")
rect(160,-235,12,8,"#33251b")

# OBJECTS ON TOP OF CABINET

# Small scattered objects

circ(-92,-104,3,"#d4b77a")
circ(-72,-103,3,"#b5a38a")
rect(-30,-106,18,3,"#302c27")

# Blue model / toy object

rect(8,-105,48,8,"#318db5")
rect(13,-100,38,10,"#57b7d7")
poly([
    (8,-96),(18,-87),(43,-87),(55,-96)
], "#318eb9")

for x in range(15,50,10):
    circ(x,-89,3,"#83d8e9")

# Small coloured objects

circ(-5,-100,3,"#e7b4a0")
circ(5,-99,3,"#3ca9b0")
circ(60,-100,3,"#d7a4b0")

# Mini figures

for x in [58,70,82]:
    line(x,-100,x,-82,"#262321",2)
    circ(x,-79,4,"#e1a92b")
    line(x,-88,x-4,-94,"#e2a52e",2)
    line(x,-88,x+4,-94,"#e2a52e",2)

# RIGHT RED PUNCHING BAG

# Bag shadow
poly([
    (190,-195),(267,-195),(270,-78),
    (260,-65),(195,-75)
], "#4c2924")

# Bag body
poly([
    (198,-195),(263,-195),(267,-95),
    (256,-75),(202,-75),(190,-100)
], "#a32d24")

poly([
    (205,-190),(255,-190),(260,-100),
    (250,-85),(205,-92)
], "#c63c30")

# Bag highlights
poly([
    (205,-100),(218,-85),(220,-180),
    (210,-185)
], "#d44a3d")

line(254,-100,256,-180,"#7d211c",3)

# Bag top
ellipse(230,-85,29,8,"#8c2923")
ellipse(230,-80,24,5,"#c94636")

# Bag hanging straps
line(205,-75,195,-50,"#272727",4)
line(255,-75,265,-50,"#272727",4)

# Bag seam details
line(201,-120,258,-120,"#84251f",1)
line(202,-165,260,-165,"#84251f",1)

# Gym equipment on LEFT

# Weight bench structure
rect(-450,-175,130,8,"#222427")
rect(-450,-165,90,12,"#303438")

# Metal bar
rect(-450,-72,150,7,"#55595b")
line(-450,-68,-300,-68,"#a0a0a0",2)

# Barbell plates
circ(-335,-65,48,"#17191a")
circ(-335,-65,38,"#272a2c")
circ(-335,-65,25,"#151719")
circ(-335,-65,10,"#55585a")
circ(-335,-65,4,"#a4a5a4")

# Plate markings
circ(-335,-65,43,"#252728")
circ(-335,-65,35,"#161819")

# Plate handles
rect(-350,-25,30,7,"#282a2b")
rect(-350,-112,30,7,"#282a2b")

# Barbell collar
rect(-275,-74,12,15,"#303337")
rect(-270,-71,4,9,"#9a9b98")

# Gym frame
rect(-260,-210,12,145,"#242629")
rect(-245,-210,8,145,"#181a1d")

poly([
    (-260,-70),(-245,-70),(-215,20),
    (-230,25)
], "#2a2c30")

# Gym frame joints
circ(-253,-73,6,"#66686a")
circ(-239,-75,5,"#45484a")

# Weight equipment details
rect(-280,-205,24,8,"#17191a")
rect(-290,-190,8,45,"#292c30")

# FLOOR / LOWER FOREGROUND

rect(-450,-240,900,15,"#544536")

for x in range(-440,440,50):
    line(x,-238,x+35,-238,"#77634a",1)

# FINAL SMALL SHADOW DETAILS

rect(-320,-195,8,10,"#30271e")
rect(270,-195,8,10,"#30271e")

# Wall joints around television

line(-130,150,-130,170,"#888171",1)
line(135,150,135,170,"#888171",1)

# Extra stone highlights

for x in range(-440,440,90):
    line(x,160,x+20,160,"#d0c4b1",1)

# DRAWING COMPLETE

screen.update()
turtle.done()
