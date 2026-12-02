import turtle

screen = turtle.Screen()
screen.setup(1200, 540)
screen.bgcolor("#252321")
screen.title("Living Room Replica")
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def polygon(points, color, outline="#292725"):
    t.penup()
    t.goto(points[0])
    t.pencolor(outline)
    t.fillcolor(color)
    t.pendown()
    t.begin_fill()
    for point in points:
        t.goto(point)
    t.goto(points[0])
    t.end_fill()
    t.penup()

def rect(x, y, w, h, color, outline="#292725"):
    polygon([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],color,outline)

def circle(x,y,r,color,outline="#292725"):
    t.penup()
    t.goto(x,y-r)
    t.pencolor(outline)
    t.fillcolor(color)
    t.pendown()
    t.begin_fill()
    t.circle(r)
    t.end_fill()
    t.penup()

# CEILING
rect(-450,155,900,47,"#d4c6ad")
rect(-450,148,900,8,"#aa9b82")

# WALL
rect(-450,-190,900,345,"#a99c85")

# STONE WALL PATTERN
for y in range(-180,155,30):
    offset = 0
    if (y // 30) % 2 == 0:
        offset = 20
    for x in range(-450+offset,450,65):
        polygon([
            (x,y),(x+60,y),(x+60,y+26),
            (x,y+26)
        ], "#b7aa95" if (x+y)%3 else "#998d7c",
        "#807666")

# CEILING LIGHTS
circle(-105,180,12,"#fff4d5")
circle(-105,180,6,"#fffdf0")
circle(110,180,12,"#fff4d5")
circle(110,180,6,"#fffdf0")

# LEFT DARK WALL
rect(-450,-110,125,310,"#171719")

# RIGHT DOOR
rect(330,-200,115,390,"#dedbd5")
rect(340,-195,95,375,"#f0eee9")
rect(350,-185,75,350,"#dedbd7")

# DOOR PANELS
rect(358,0,59,140,"#f1efeb")
rect(358,-145,59,115,"#f1efeb")
circle(407,-110,4,"#35332f")

# LEFT WOODEN SHELF
rect(-315,-190,38,360,"#9d6e39")
rect(-309,-190,27,360,"#c18c4f")

for y in [-130,-55,20,95]:
    rect(-309,y,27,5,"#76502d")

# RIGHT WOODEN SHELF
rect(265,-190,42,360,"#9d6e39")
rect(270,-190,30,360,"#c18c4f")

for y in [-130,-55,20,95]:
    rect(270,y,30,5,"#76502d")

# BOOKS / STORAGE ON SHELVES
for x in [-306,-298,-290]:
    rect(x,-125,4,65,"#392e29")
    rect(x,15,4,60,"#4b3930")

for x in [274,282,290]:
    rect(x,-125,4,65,"#382c25")
    rect(x,15,4,60,"#47372e")

# DARTBOARD
circle(-390,110,55,"#151515")
circle(-390,110,45,"#a18a58")
circle(-390,110,37,"#282622")
circle(-390,110,29,"#9d895b")
circle(-390,110,21,"#302d29")
circle(-390,110,13,"#a08b5d")
circle(-390,110,5,"#292724")

# DARTBOARD DIVISIONS
for angle in range(0,360,45):
    t.penup()
    t.goto(-390,110)
    t.setheading(angle)
    t.pendown()
    t.forward(43)
    t.penup()

# TELEVISION FRAME
rect(-125,-20,260,175,"#111214")
rect(-119,-13,248,162,"#080d19")

# TV SCREEN
polygon([
    (-115,-7),(119,-7),(119,143),(-115,143)
], "#202b40")

# TV SCREEN REFLECTION
polygon([
    (-110,130),(-25,143),(10,143),(-85,-7),(-110,-7)
], "#303c53", "#303c53")

polygon([
    (-50,-5),(-10,-5),(20,85),(5,110)
], "#182335", "#182335")

# SCREEN IMAGE DETAILS
polygon([
    (-65,15),(-45,15),(-25,100),(-45,125)
], "#778094")

polygon([
    (50,0),(75,0),(95,110),(75,90)
], "#657084")

# TV BOTTOM BORDER
rect(-125,-23,260,6,"#292929")

# LEFT SPEAKER
rect(-185,-5,35,140,"#101114")
circle(-167,15,8,"#26282a")
circle(-167,70,8,"#26282a")

# RIGHT SPEAKER
rect(155,-5,35,125,"#101114")
circle(172,15,8,"#252729")
circle(172,70,8,"#252729")

# SOUNDBAR
rect(-55,-85,125,35,"#303039")
rect(-50,-81,115,27,"#42414b")

# SOUND EQUIPMENT
for x in [-150,150]:
    rect(x,-100,12,15,"#171719")

# TV CABINET
rect(-175,-190,350,85,"#986b3d")
rect(-170,-184,340,8,"#c18b50")

# CABINET DRAWERS
rect(-165,-185,75,75,"#936338")
rect(-85,-185,170,65,"#68472d")
rect(90,-185,70,75,"#80562f")

# DRAWER HANDLES
circle(-128,-145,5,"#29231d")
circle(125,-145,5,"#29231d")

# CABINET STORAGE
rect(-75,-180,150,48,"#17191c")
rect(-70,-175,140,38,"#202329")

# STORAGE OBJECTS
for x in [-45,0,45]:
    circle(x,-150,12,"#323b40")
    circle(x,-150,7,"#4b5559")

# CABINET TOP
rect(-180,-112,360,12,"#bd8950")
rect(-180,-105,360,5,"#80552e")

# SMALL OBJECTS ON CABINET
circle(-10,-99,5,"#e1b83e")
circle(15,-99,5,"#d4a43d")
circle(35,-99,5,"#a6d3e0")

# DECORATIVE OBJECTS
for x in [65,78,91]:
    rect(x,-102,3,20,"#332b27")
    circle(x+1,-78,5,"#d49d22")

# LEFT GYM EQUIPMENT
rect(-445,-190,22,110,"#17191b")
rect(-435,-100,70,8,"#343638")

# BARBELL
rect(-455,-60,110,8,"#303237")
rect(-415,-85,12,55,"#17191b")
circle(-370,-55,38,"#17191b")
circle(-370,-55,27,"#303236")

# GYM FRAME
rect(-285,-190,12,130,"#26282b")
rect(-270,-190,10,130,"#191b1d")
polygon([
    (-285,-60),(-265,-60),(-240,20),(-260,20)
], "#303338")

# RED PUNCHING BAG
rect(195,-190,65,120,"#a72c20")
rect(200,-180,55,105,"#c83b2c")
polygon([
    (200,-70),(255,-70),(265,-90),(190,-90)
], "#76231e")

# FLOOR
rect(-450,-202,900,12,"#6d5843")

# SMALL FLOOR DETAILS
for x in range(-430,430,60):
    rect(x,-201,35,2,"#887158")

# UPDATE SCREEN
screen.update()
turtle.done()
