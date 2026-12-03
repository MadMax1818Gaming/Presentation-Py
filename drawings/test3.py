
import turtle
import math

screen = turtle.Screen()
screen.setup(1200, 700)
screen.bgcolor("#191b20")
screen.title("Modern Living Room")
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# DRAWING TOOLS

def poly(points, color, outline=None):
    if outline == None:
        outline = color
    t.penup()
    t.goto(points[0])
    t.pencolor(outline)
    t.fillcolor(color)
    t.pensize(1)
    t.pendown()
    t.begin_fill()
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()
    t.penup()

def rect(x,y,w,h,color,outline=None):
    poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],color,outline)

def line(x1,y1,x2,y2,color,width=1):
    t.penup()
    t.goto(x1,y1)
    t.pencolor(color)
    t.pensize(width)
    t.pendown()
    t.goto(x2,y2)
    t.penup()
    t.pensize(1)

def circ(x,y,r,color,outline=None):
    if outline == None:
        outline = color
    t.penup()
    t.goto(x,y-r)
    t.pencolor(outline)
    t.fillcolor(color)
    t.pendown()
    t.begin_fill()
    t.circle(r)
    t.end_fill()
    t.penup()

def ellipse(x,y,rx,ry,color,width=2):
    for a in range(0,360,5):
        b = a+5
        aa = math.radians(a)
        bb = math.radians(b)
        line(
            x+rx*math.cos(aa),
            y+ry*math.sin(aa),
            x+rx*math.cos(bb),
            y+ry*math.sin(bb),
            color,width
        )

def rounded_box(x,y,w,h,r,color):
    poly([
        (x+r,y),(x+w-r,y),(x+w,y+r),
        (x+w,y+h-r),(x+w-r,y+h),
        (x+r,y+h),(x,y+h-r),(x,y+r)
    ],color)

# BACK WALL

rect(-500,-160,1000,450,"#77716a")

# Wall lighting gradients
for i in range(15):
    y = 100-i*16
    rect(-495,y,990,16,"#77716a" if i%2 else "#7c766d")

# Ceiling
rect(-500,250,1000,100,"#b7a995")
rect(-500,240,1000,10,"#918675")

# Ceiling decorative trim
rect(-500,238,1000,4,"#ded1b8")
rect(-500,232,1000,3,"#817968")

# Wall paneling
rect(-490,-155,980,5,"#4c4944")

for x in range(-470,480,95):
    rect(x,-145,3,360,"#625e57")
    rect(x+4,-145,1,360,"#91897c")

# Wall baseboard
rect(-500,-160,1000,13,"#51463b")
rect(-500,-151,1000,3,"#9b8060")

# LEFT WINDOW

# Window shadow
rect(-465,-15,265,235,"#373a3e")

# Outer wooden frame
rect(-458,-5,250,220,"#684a35")
rect(-451,2,236,205,"#c09a6b")

# Glass
rect(-443,10,220,188,"#435c6c")

# Sky
rect(-439,14,212,180,"#708b9b")

# Sky highlights
poly([
    (-439,90),(-330,155),(-230,110),
    (-227,194),(-439,194)
],"#91a6ad")

# Distant scenery
poly([
    (-439,14),(-439,72),(-390,115),
    (-350,72),(-310,115),(-275,55),
    (-227,100),(-227,14)
],"#485d5a")

# Distant building silhouettes
rect(-430,15,35,75,"#59676a")
rect(-385,15,45,105,"#49595c")
rect(-325,15,32,68,"#5c6a68")
rect(-278,15,40,90,"#526260")

# Window reflections
poly([
    (-435,190),(-420,190),(-330,15),
    (-350,15)
],"#829ca5")

poly([
    (-270,190),(-260,190),(-230,115),
    (-230,95)
],"#829ca5")

# Window divider
rect(-337,5,8,200,"#805b3d")
rect(-450,95,235,7,"#805b3d")

# Window frame highlights
line(-450,200,-220,200,"#e2bd8b",3)
line(-450,4,-220,4,"#483629",3)

# Curtains
poly([
    (-470,235),(-420,235),(-425,180),
    (-430,80),(-420,-10),(-470,-10)
],"#c3b5a0")

poly([
    (-215,235),(-175,235),(-180,180),
    (-175,80),(-185,-10),(-220,-10)
],"#c3b5a0")

for x in [-460,-450,-440,-430]:
    line(x,210,x-5,20,"#a99a84",2)

for x in [-208,-198,-188]:
    line(x,210,x-3,20,"#a99a84",2)

# Curtain rod
rect(-480,237,320,6,"#44372c")
circ(-480,240,5,"#d0b084")
circ(-160,240,5,"#d0b084")

# RIGHT WALL ART

rect(260,35,185,175,"#443a31")
rect(268,43,169,159,"#d0c4ac")
rect(274,49,157,147,"#283a3e")

# Abstract landscape painting
poly([
    (275,50),(275,120),(315,155),
    (350,100),(390,155),(430,105),(430,50)
],"#607c78")

poly([
    (275,50),(275,85),(330,115),
    (370,75),(430,105),(430,50)
],"#344d49")

circ(390,155,17,"#d7bb86")

# Painting frame highlights
line(269,200,436,200,"#e4d4b9",2)
line(269,44,436,44,"#78654e",2)

# FLOOR

rect(-500,-320,1000,165,"#755b42")

# Floor shadow gradient
for i in range(10):
    rect(-500,-165-i*15,1000,15,
         "#72573f" if i%2 else "#806449")

# Wooden floor boards
for x in range(-500,510,100):
    line(x,-320,x,-160,"#594633",2)

for y in [-185,-220,-255,-290]:
    line(-500,y,500,y,"#554431",2)

# Wood grain
for x in range(-480,500,70):
    line(x,-205,x+30,-203,"#a0815d")
    line(x+10,-255,x+48,-253,"#9a7954")
    line(x+5,-300,x+25,-298,"#a0815d")

# FLOOR REFLECTIONS
poly([
    (-150,-160),(170,-160),(250,-320),
    (-210,-320)
],"#907353")

# AREA RUG

poly([
    (-170,-280),(260,-280),(320,-170),
    (-230,-170)
],"#343b3c")

poly([
    (-145,-260),(240,-260),(285,-180),
    (-200,-180)
],"#565d59")

# Rug border
line(-170,-280,260,-280,"#a58d6c",3)
line(260,-280,320,-170,"#a58d6c",3)
line(320,-170,-230,-170,"#a58d6c",3)
line(-230,-170,-170,-280,"#a58d6c",3)

# Rug decorative pattern
for x in range(-150,230,35):
    line(x,-240,x+15,-225,"#858779")
    line(x+15,-225,x+30,-240,"#858779")

# TELEVISION UNIT

# Shadow
rect(-85,-100,420,20,"#292724")

# Console legs
poly([(-55,-140),(-35,-140),(-25,-105),(-48,-105)],"#392e25")
poly([(300,-140),(320,-140),(330,-105),(308,-105)],"#392e25")

# Cabinet main structure
rect(-90,-120,430,95,"#61452f")
rect(-85,-115,420,83,"#9a7049")

# Top surface
poly([
    (-95,-23),(345,-23),(365,-38),(-75,-38)
],"#c39a69")

# Wood grain
for y in [-55,-80,-105]:
    line(-75,y,330,y,"#805b3b")

for x in range(-60,320,45):
    line(x,-110,x+8,-48,"#ae8254")

# Cabinet compartments
rect(-70,-112,120,66,"#49372a")
rect(-64,-106,108,54,"#302b27")

rect(65,-112,120,66,"#49372a")
rect(71,-106,108,54,"#302b27")

rect(200,-112,120,66,"#49372a")
rect(206,-106,108,54,"#302b27")

# Interior shelves
rect(-64,-85,108,4,"#98734c")
rect(71,-85,108,4,"#98734c")
rect(206,-85,108,4,"#98734c")

# Stored books
for x in [-55,-43,-31,80,93,106,215,230]:
    rect(x,-105,7,18,"#56493a")
    line(x+3,-103,x+3,-89,"#b49b76")

# Decorative storage boxes
rect(120,-104,35,17,"#53615e")
rect(250,-104,40,17,"#51463d")

# Cabinet handles
for x in [5,140,275]:
    rect(x,-73,18,4,"#c6a16d")
    circ(x+9,-71,3,"#e0bf8b")

# Television
rect(-35,10,310,180,"#17191c")
rect(-29,16,298,168,"#34383c")
rect(-23,22,286,156,"#101b2b")

# TV screen image
rect(-18,27,276,146,"#263c4a")

# Mountain landscape on screen
poly([
    (-18,27),(-18,83),(25,125),
    (65,80),(105,130),(155,73),
    (200,122),(258,75),(258,27)
],"#526d72")

poly([
    (-18,27),(35,75),(70,40),
    (110,92),(160,40),(200,82),
    (258,35),(258,27)
],"#263d42")

# Snowy mountain peaks
poly([
    (25,125),(45,104),(37,110),(65,80),
    (54,110),(68,102)
],"#d5d7cc")

poly([
    (105,130),(120,105),(110,112),
    (155,73),(139,112),(160,100)
],"#e0dfd1")

# Screen sky
circ(215,140,12,"#e5c88d")

# Screen reflection
poly([
    (-10,165),(20,170),(100,27),
    (65,27)
],"#354d5c")

# TV bezel reflections
line(-27,180,270,180,"#66696a",2)
line(-30,15,270,15,"#56595b",2)

# TV indicator
circ(260,12,2,"#6faaa1")

# TV stand
rect(80,-5,80,15,"#26282b")
poly([
    (95,-5),(145,-5),(165,-20),(75,-20)
],"#34373a")

# SOUND BAR
rect(25,-42,190,16,"#202326")
rect(29,-39,182,10,"#35393b")

for x in range(35,205,8):
    line(x,-37,x,-31,"#4a4e50")

# SOUND BAR LED
circ(207,-34,2,"#80b9bd")

# LEFT SPEAKER
rect(-115,10,36,135,"#151719")
rect(-111,14,28,127,"#25292c")

circ(-97,112,11,"#555b5d")
circ(-97,112,7,"#22272a")
circ(-97,112,3,"#85898a")

circ(-97,53,14,"#515658")
circ(-97,53,9,"#24292b")
circ(-97,53,4,"#888d8d")

# RIGHT SPEAKER
rect(290,10,36,135,"#151719")
rect(294,14,28,127,"#25292c")

circ(308,112,11,"#555b5d")
circ(308,112,7,"#22272a")
circ(308,112,3,"#85898a")

circ(308,53,14,"#515658")
circ(308,53,9,"#24292b")
circ(308,53,4,"#888d8d")

# SPEAKER CABLES
line(-95,10,-80,-45,"#242426",2)
line(308,10,330,-50,"#242426",2)

# HOUSE PLANT LEFT

# Pot shadow
ellipse(-340,-155,35,9,"#43362a")

# Pot
poly([
    (-375,-155),(-365,-210),
    (-315,-210),(-305,-155)
],"#986448")

poly([
    (-370,-160),(-310,-160),
    (-315,-205),(-365,-205)
],"#bd8056")

ellipse(-340,-155,35,7,"#d09b6d")

# Plant soil
ellipse(-340,-155,29,5,"#47372a")

# Plant stems
line(-340,-155,-350,-40,"#53654a",3)
line(-340,-155,-310,-65,"#53654a",3)
line(-340,-155,-385,-80,"#53654a",3)
line(-340,-155,-325,-25,"#53654a",3)
line(-340,-155,-370,-20,"#53654a",3)

# Leaves
poly([
    (-350,-75),(-390,-55),(-380,-30),
    (-355,-45),(-340,-75)
],"#4d7553")

poly([
    (-330,-80),(-295,-45),(-300,-20),
    (-330,-45),(-340,-75)
],"#62885c")

poly([
    (-365,-65),(-405,-35),(-397,-15),
    (-365,-40)
],"#668b59")

poly([
    (-330,-48),(-320,-5),(-300,12),
    (-315,-30)
],"#52744c")

poly([
    (-350,-45),(-355,-5),(-380,15),
    (-370,-25)
],"#719265")

poly([
    (-340,-25),(-350,15),(-340,35),
    (-330,0)
],"#729467")

poly([
    (-340,-70),(-355,-110),(-380,-105),
    (-360,-85)
],"#496c49")

# SOFA

# Sofa shadow
ellipse(190,-200,300,38,"#262522")

# Sofa rear body
rounded_box(-5,-75,455,115,25,"#626b68")

# Back cushions
rounded_box(15,-30,125,110,18,"#858d86")
rounded_box(150,-30,125,110,18,"#78847e")
rounded_box(285,-30,125,110,18,"#858d86")

# Cushion shadows
line(135,-20,135,65,"#555f5b",3)
line(270,-20,270,65,"#555f5b",3)

# Cushion highlights
line(25,65,110,65,"#a8afa4",2)
line(165,65,250,65,"#9da79d",2)
line(300,65,385,65,"#a8afa4",2)

# Seat cushions
rounded_box(-5,-125,455,80,20,"#707a74")
rounded_box(5,-115,140,60,15,"#929b91")
rounded_box(155,-115,140,60,15,"#87938a")
rounded_box(305,-115,135,60,15,"#929b91")

# Seat divisions
line(150,-110,150,-55,"#626c66",2)
line(300,-110,300,-55,"#626c66",2)

# Sofa arms
rounded_box(-35,-125,55,125,18,"#7e8981")
rounded_box(405,-125,65,125,18,"#6e7973")

# Armrest highlights
line(-15,-20,-15,-85,"#a3aa9f",3)
line(430,-20,430,-85,"#939d94",3)

# Sofa front base
rect(-5,-145,455,22,"#4d5752")
rect(10,-150,420,7,"#68716b")

# Sofa legs
poly([
    (20,-145),(40,-145),(35,-180),(25,-180)
],"#45372b")
poly([
    (400,-145),(420,-145),(415,-180),(405,-180)
],"#45372b")

# Sofa throw pillows
rounded_box(25,-5,75,70,13,"#c18b65")
rounded_box(315,-5,75,70,13,"#627b83")

# Pillow decorative seams
line(35,5,85,55,"#d3a27a",2)
line(85,5,35,55,"#d3a27a",2)

line(325,5,375,55,"#8fa4a4",2)
line(375,5,325,55,"#8fa4a4",2)

# COFFEE TABLE

# Table shadow
ellipse(55,-255,185,25,"#292723")

# Table legs
poly([
    (-95,-220),(-80,-220),(-65,-280),(-85,-280)
],"#59402c")

poly([
    (165,-220),(180,-220),(195,-280),(175,-280)
],"#59402c")

# Table top
poly([
    (-130,-210),(185,-210),(215,-230),
    (-105,-230)
],"#b38b5f")

poly([
    (-105,-230),(215,-230),(200,-248),
    (-120,-248)
],"#775639")

# Wood details
line(-105,-225,185,-225,"#d0a777",2)
line(-110,-237,195,-237,"#a37a50")

# Coffee table decorations

# Book
rect(-60,-222,65,5,"#bd9a71")
rect(-57,-217,59,3,"#e1d2b8")
rect(-60,-214,65,4,"#5a7480")

# Cup
ellipse(90,-216,12,5,"#ded7c7")
rect(78,-235,24,19,"#e6e0d3")
ellipse(90,-216,12,5,"#f2e9d7")
ellipse(90,-216,7,3,"#674a36")

# Cup handle
ellipse(104,-226,7,7,"#ded7c7")

# Small vase
circ(140,-225,9,"#6f8780")
rect(136,-215,8,13,"#839c93")
circ(140,-201,5,"#a5b3a6")

# FLOOR LAMP RIGHT

# Lamp base
ellipse(435,-155,38,9,"#4d4030")

# Lamp stand
rect(430,-150,9,175,"#38322b")

# Lamp stem highlights
line(432,-140,432,10,"#87735a",2)

# Lamp shade
poly([
    (395,25),(475,25),(460,100),
    (410,100)
],"#c3a77d")

poly([
    (410,100),(460,100),(450,110),
    (420,110)
],"#ddc8a0")

# Lamp glow
circ(435,75,7,"#fff0c5")

# Lamp shade details
line(398,28,472,28,"#a88c66",2)
line(411,98,459,98,"#e6d3ac",2)

# DECORATIVE TABLE PLANT

circ(0,-220,11,"#b7a58b")
rect(-10,-240,20,18,"#92745a")

line(0,-222,-15,-195,"#466b4b",2)
line(0,-222,15,-198,"#466b4b",2)

poly([
    (-15,-195),(-35,-180),(-25,-170),
    (-8,-188)
],"#547c50")

poly([
    (15,-198),(35,-180),(25,-168),
    (8,-190)
],"#68895b")

# FINAL LIGHTING DETAILS

# Warm ceiling lights
for x in [-120,120,350]:
    circ(x,235,13,"#c3b18e")
    circ(x,237,8,"#fff1d2")
    circ(x,239,4,"#ffffff")

# Warm light spill
poly([
    (-145,225),(-95,225),(-35,-155),
    (-200,-155)
],"#837b68")

poly([
    (95,225),(145,225),(230,-155),
    (25,-155)
],"#777363")

# Final furniture highlights
line(-90,-23,340,-23,"#d0a477",2)
line(-35,185,275,185,"#484c50",2)
line(-5,-75,440,-75,"#9da59c",1)

# UPDATE

screen.update()
turtle.done()
