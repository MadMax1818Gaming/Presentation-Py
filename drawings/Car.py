
import turtle
import math

screen = turtle.Screen()
screen.setup(1100, 750)
screen.bgcolor("#171b22")
screen.title("Koenigsegg Regera")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

def poly(points, color, outline="#11151b", width=2):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.pensize(width)
    t.color(outline, color)
    t.begin_fill()
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()
    t.penup()

def line(x1,y1,x2,y2,color,width=2):
    t.penup()
    t.goto(x1,y1)
    t.pendown()
    t.pensize(width)
    t.pencolor(color)
    t.goto(x2,y2)
    t.penup()

def ellipse(x,y,rx,ry,color,outline=None):
    t.penup()
    t.goto(x+rx,y)
    t.pendown()
    t.pensize(2)
    t.color(outline or color,color)
    t.begin_fill()
    for i in range(73):
        a=math.radians(i*5)
        t.goto(x+rx*math.cos(a),y+ry*math.sin(a))
    t.end_fill()
    t.penup()

def circle_ring(x,y,r,color,width=2):
    t.penup()
    t.goto(x,y-r)
    t.pendown()
    t.pensize(width)
    t.pencolor(color)
    t.circle(r)
    t.penup()

def text(x,y,value,size,color):
    t.penup()
    t.goto(x,y)
    t.pencolor(color)
    t.write(value,align="center",
            font=("Arial",size,"bold"))

# Floor shadow
ellipse(0,-165,405,35,"#0c1016")

# Rear wing and supports
poly([(-340,-38),(-275,-28),(-270,-18),
      (-340,-23)],"#202933")

poly([(-325,-30),(-315,15),(-302,15),(-300,-30)],
     "#303c48")

poly([(-220,-34),(-210,12),(-197,12),(-195,-34)],
     "#303c48")

poly([(-365,12),(-310,24),(-260,24),
      (-215,15),(-220,4),(-320,5)],
     "#111820")

line(-357,13,-225,15,"#657687",2)

# Rear diffuser
poly([(-375,-92),(-280,-120),(-220,-126),
      (-200,-108),(-240,-84),(-350,-72)],
     "#111820")

for i in range(6):
    x=-345+i*22
    poly([(x,-93),(x+8,-116),(x+13,-116),
          (x+12,-90)],"#36434e")

# Main lower body
poly([(-400,-75),(-390,-105),(-340,-126),
      (-250,-143),(-80,-150),(110,-143),
      (265,-126),(345,-101),(395,-65),
      (410,-27),(370,7),(290,22),
      (185,38),(-155,39),(-270,23),
      (-360,5),(-405,-24)],
     "#b51f32")

# Main red body panels
poly([(-398,-52),(-375,-76),(-320,-91),
      (-250,-100),(-110,-105),(70,-103),
      (225,-88),(335,-65),(390,-42),
      (370,-10),(300,10),(175,22),
      (-150,22),(-270,8),(-360,-10)],
     "#df3045")

# Upper body
poly([(-365,-12),(-310,25),(-225,61),
      (-125,89),(20,103),(145,88),
      (235,55),(320,15),(385,-22),
      (345,-42),(250,-55),(100,-61),
      (-100,-59),(-260,-45)],
     "#c92439")

# Front nose
poly([(385,-22),(420,-37),(432,-58),
      (402,-76),(350,-69),(315,-49),
      (345,-25)],"#e33a4b")

# Front splitter
poly([(355,-81),(408,-72),(433,-60),
      (427,-80),(385,-91),(340,-91)],
     "#141c25")

line(365,-84,425,-72,"#667784",2)

# Rear body highlight
poly([(-390,-47),(-366,-66),(-318,-83),
      (-290,-78),(-325,-55)],"#ed5360")

# Side lower carbon panel
poly([(-290,-91),(-180,-112),(70,-116),
      (230,-98),(305,-78),(265,-68),
      (90,-83),(-110,-83)],
     "#222d38")

line(-255,-101,220,-100,"#5c6975",2)

# Rear wheel arch body
poly([(-335,-80),(-323,-25),(-290,13),
      (-240,32),(-190,23),(-154,-17),
      (-145,-72),(-180,-104),(-265,-110)],
     "#d72a40")

# Front wheel arch body
poly([(115,-86),(122,-28),(160,15),
      (212,28),(263,10),(290,-30),
      (296,-72),(265,-105),(175,-109)],
     "#d72a40")

# Wheels
def wheel(x,y,r):
    ellipse(x,y+2,r+5,r+5,"#080b10")
    ellipse(x,y,r,r,"#151a20")
    ellipse(x,y,r-5,r-5,"#05070a")

    circle_ring(x,y,r-7,"#707b83",3)
    circle_ring(x,y,r-12,"#343f49",2)

    for i in range(10):
        a=math.radians(i*36)
        x1=x+8*math.cos(a)
        y1=y+8*math.sin(a)
        x2=x+(r-14)*math.cos(a)
        y2=y+(r-14)*math.sin(a)
        line(x1,y1,x2,y2,"#a9b2b9",3)

    ellipse(x,y,11,11,"#89949d")
    ellipse(x,y,6,6,"#303942")

    for i in range(5):
        a=math.radians(i*72)
        ellipse(x+5*math.cos(a),y+5*math.sin(a),
                1.8,1.8,"#171b20")

    circle_ring(x,y,r-2,"#c3cbd0",1)

    # Brake disc
    circle_ring(x,y,r-18,"#59636b",2)

    for i in range(12):
        a=math.radians(i*30)
        ellipse(x+(r-24)*math.cos(a),
                y+(r-24)*math.sin(a),1.5,1.5,"#d0d2d2")

wheel(-245,-102,48)
wheel(215,-102,48)

# Wheel arch inner outlines
circle_ring(-245,-102,56,"#8b1a2a",3)
circle_ring(215,-102,56,"#8b1a2a",3)

# Cockpit roof and glass
poly([(-285,22),(-230,78),(-155,112),
      (-35,132),(70,126),(158,91),
      (215,45),(155,38),(40,48),
      (-115,48)],
     "#151d27")

# Windshield
poly([(-225,67),(-151,105),(-35,119),
      (-10,57),(-145,48)],
     "#263c50")

# Passenger side window
poly([(-2,117),(65,115),(145,83),
      (190,48),(12,52)],
     "#192c3e")

# Window reflections
poly([(-205,68),(-145,97),(-95,103),
      (-65,59),(-142,59)],"#38566d")

poly([(20,105),(65,108),(130,80),
      (100,82),(45,95)],"#49657b")

line(-10,54,-35,118,"#798b98",2)
line(-225,67,-145,48,"#718492",2)

# Roof highlight
line(-150,108,-35,130,"#ec5964",3)
line(-30,132,65,126,"#f36b75",2)

# Door outline
line(-90,45,-65,-67,"#851a2a",2)
line(-65,-67,95,-70,"#f06b74",2)
line(95,-70,120,38,"#861827",2)

# Door handle
line(15,-42,48,-40,"#f4b7b9",3)
ellipse(18,-42,3,2,"#ffb6ba")

# Side air intake
poly([(75,-65),(110,-42),(166,-40),
      (195,-57),(160,-76),(105,-79)],
     "#101821")

poly([(91,-64),(115,-49),(161,-49),
      (177,-58),(155,-68),(113,-70)],
     "#344452")

for i in range(4):
    line(115+i*13,-51,122+i*13,-68,"#73818c",2)

# Front headlights
poly([(365,-18),(407,-30),(419,-45),
      (391,-48),(358,-35)],
     "#f0e9dc")

line(365,-27,410,-39,"#fff6df",3)
line(367,-34,402,-44,"#9cc8d7",2)

# Rear lights
poly([(-385,-39),(-357,-31),(-345,-43),
      (-367,-57),(-392,-53)],
     "#681321")

line(-385,-43,-354,-40,"#ff6470",4)

# Front grille
poly([(370,-59),(414,-58),(421,-69),
      (380,-75),(358,-70)],
     "#11151b")

for i in range(5):
    line(374+i*8,-61,378+i*8,-70,"#68727c",1)

# Side mirror
poly([(158,46),(180,62),(204,57),
      (197,43),(176,39)],
     "#b92336")

ellipse(188,51,11,5,"#dd5260")

# Rear exhaust
ellipse(-354,-78,12,6,"#10151b")
ellipse(-354,-78,7,3,"#89949c")

# Body reflections
line(-345,-13,-250,14,"#fa6b75",2)
line(-250,14,-150,40,"#f56c77",2)
line(180,32,275,5,"#f16a75",2)
line(280,4,352,-25,"#f16a75",2)

# Carbon fibre hood detail
poly([(265,-23),(333,-44),(350,-54),
      (320,-57),(275,-44)],
     "#992033")

line(285,-34,334,-49,"#ec6470",2)

# Hood center seam
line(360,-30,400,-43,"#a61c30",1)

# Small front air vents
for i in range(5):
    line(340+i*8,-53,344+i*8,-63,"#4d1b25",1)

# Rear engine cover details
poly([(-250,26),(-195,52),(-135,67),
      (-105,59),(-165,28)],
     "#a31e31")

line(-220,31,-160,56,"#ef6570",2)

# Side badge
ellipse(-110,-26,5,3,"#e9d2a8")
text(-110,-30,"K",6,"#f5d7a4")

# Fine body panel lines
line(-305,-55,-180,-67,"#8f1c2d",1)
line(120,-12,260,-32,"#8d1b2d",1)
line(230,10,305,-13,"#f76a75",1)

# Front lower details
ellipse(405,-60,4,3,"#d8e3e6")
ellipse(388,-67,3,2,"#ffcfaa")

# Wheels side highlights
line(-280,-102,-265,-105,"#c2cbd0",2)
line(180,-102,195,-105,"#c2cbd0",2)

# Ground reflection
line(-360,-174,360,-174,"#303943",1)

# Title
text(0,220,"KOENIGSEGG REGERA",25,"#e3e8ed")
text(0,190,"SWEDISH HYPERCAR",10,"#8d9ba9")

screen.update()
turtle.done()
