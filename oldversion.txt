<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Python Turtle — Guide interactif</title>
<style>
:root{--bg:#0b1020;--panel:#141d33;--panel2:#1a2742;--text:#edf3ff;--muted:#a9b8d3;--blue:#69a7ff;--cyan:#62e3d1;--line:#2b3b5d;--yellow:#ffd479}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(circle at 80% 0%,#1b3155 0,transparent 35%),var(--bg);color:var(--text);font-family:Arial,sans-serif;line-height:1.6}
header{padding:48px 7% 30px;background:linear-gradient(120deg,#152747dd,#111a30dd);border-bottom:1px solid var(--line)}
.tag{color:var(--cyan);font-weight:bold;letter-spacing:2px;text-transform:uppercase;font-size:.78rem}
h1{font-size:clamp(2.1rem,5vw,3.5rem);line-height:1.08;margin:10px 0}
header p{max-width:760px;color:var(--muted);margin:10px 0 0}
nav{display:flex;gap:8px;flex-wrap:wrap;padding:14px 7%;background:#0c1426;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:5}
.tab{background:var(--panel);color:var(--muted);border:1px solid var(--line);padding:11px 15px;border-radius:10px;cursor:pointer;font-weight:bold}
.tab.active,.tab:hover{background:#203858;color:white;border-color:var(--blue)}
main{width:min(1200px,90%);margin:30px auto 55px}.page{display:none}.page.active{display:block}
h2{font-size:1.7rem;margin:0 0 15px}h3{margin:0 0 7px}
.muted{color:var(--muted)}.toolbar{display:flex;gap:12px;flex-wrap:wrap;margin:18px 0 24px}
input,select{background:var(--panel);border:1px solid var(--line);color:var(--text);padding:13px 15px;border-radius:10px;font-size:1rem}
input{flex:1;min-width:220px}
textarea.code-editor{width:100%;min-height:260px;resize:vertical;background:#080e1c;padding:14px;border-radius:10px;border:1px solid #263653;color:#dceaff;font: .9rem/1.5 Consolas,monospace;white-space:pre;tab-size:4}
.example textarea.code-editor{min-height:230px}
.preview-status{min-height:1.5em;margin:7px 0 0;color:var(--cyan);font-size:.84rem}
.preview-status.error{color:#ff9797}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:17px}
.card{background:linear-gradient(150deg,var(--panel),#10192c);border:1px solid var(--line);border-radius:16px;padding:17px;min-width:0}
.card h3{font-size:1.12rem}.category{font-size:.72rem;text-transform:uppercase;letter-spacing:1px;color:var(--blue);font-weight:bold}
.card p{color:var(--muted);margin:9px 0}
.visual{height:135px;background:#0a1325;border-radius:11px;margin:12px 0;border:1px solid #223451;display:grid;place-items:center;overflow:hidden}
.visual svg{width:100%;height:100%}
code{font-family:Consolas,monospace;color:var(--cyan)}
pre{overflow:auto;background:#080e1c;padding:14px;border-radius:10px;border:1px solid #263653;color:#dceaff;font-size:.9rem;white-space:pre}
.copyrow{display:flex;justify-content:flex-end;margin-top:8px}
button,.button{background:#24466d;color:white;border:1px solid #4775a9;padding:10px 15px;border-radius:9px;cursor:pointer;font-weight:bold}
button:hover,.button:hover{background:#315d8d}
.note{border-left:3px solid var(--cyan);padding:10px 14px;background:#13243a;border-radius:0 10px 10px 0;color:var(--muted);margin:15px 0}
.example{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:18px}
.example .visual{height:210px}
.example pre{min-height:125px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.demo{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:17px}
.demo svg{width:100%;height:auto;background:#091326;border-radius:12px;border:1px solid #263653}
.controls{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.presentation{max-width:900px;margin:auto;text-align:center}
.slide{background:linear-gradient(145deg,#142442,#0d172b);border:1px solid #31496d;border-radius:22px;padding:24px;min-height:420px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:15px}
.slide svg{width:min(100%,650px);height:260px;background:#091326;border-radius:14px}
.slide pre{width:min(100%,650px);text-align:left;margin:0}
.slide-count{color:var(--cyan);font-weight:bold}
.slide-progress{width:min(100%,650px);height:7px;background:#263653;border-radius:99px;overflow:hidden}
.slide-progress span{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--blue),var(--cyan));transition:width .25s ease}
.slide-caption{width:min(100%,650px);margin:0;color:var(--muted);text-align:left}
.slide-controls{display:flex;justify-content:center;gap:12px;align-items:center;margin-top:16px}
.slide-controls button:disabled{opacity:.45;cursor:not-allowed}
.big-art{background:#091326;border:1px solid #263653;border-radius:18px;padding:12px}
.big-art svg{width:100%;height:auto;display:block}
.advanced-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px;margin-top:18px}
.advanced-card{background:linear-gradient(150deg,var(--panel),#10192c);border:1px solid var(--line);border-radius:18px;padding:18px;min-width:0}
.advanced-card .visual{height:240px}
.advanced-card pre{min-height:180px}
.advanced-card .category{margin-bottom:5px}
footer{text-align:center;color:var(--muted);border-top:1px solid var(--line);padding:25px}
@media(max-width:700px){nav{position:static;padding:12px 4%}.tab{flex:1 1 42%}.split{grid-template-columns:1fr}main{width:94%}.slide{min-height:350px;padding:14px}.advanced-card .visual{height:190px}}
</style>
</head>
<body>
<header>
 <div class="tag">Guide visuel • Python</div>
 <h1>Python <span style="color:var(--cyan)">Turtle</span></h1>
 <p>Découvre les commandes, copie des exemples, utilise Turtle dans Tkinter et présente une démonstration étape par étape.</p>
</header>
<nav aria-label="Navigation principale">
 <button class="tab active" data-tab="commands">1. Commandes</button>
 <button class="tab" data-tab="examples">2. Exemples</button>
 <button class="tab" data-tab="tkinter">3. Turtle + Tkinter</button>
 <button class="tab" data-tab="presentation">4. Présentation</button>
 <button class="tab" data-tab="showcase">5. Dessins avancés</button>
</nav>
<main>
<section class="page active" id="commands">
 <h2>Les commandes Turtle</h2>
 <p class="muted">Recherche une commande ou filtre par catégorie. Chaque carte contient une explication, une illustration et un exemple à essayer.</p>
 <div class="toolbar"><input id="search" type="search" placeholder="Rechercher une commande (ex. forward, couleur...)">
 <select id="filter"><option value="all">Toutes les catégories</option><option>Mouvement</option><option>Crayon</option><option>Formes</option><option>Apparence</option><option>Informations</option><option>Fenêtre</option></select></div>
 <div id="sections"></div>
</section>

<section class="page" id="examples">
 <h2>Exemples à copier</h2>
 <p class="muted">Modifie le code Python : l'aperçu du dessin se met à jour automatiquement. Copie ensuite ton code pour l'essayer avec Turtle.</p>
 <p class="muted">L'aperçu reconnaît les commandes Turtle courantes, les couleurs, le remplissage et les boucles <code>range()</code>.</p>
 <div class="grid" id="exampleGrid"></div>
</section>

<section class="page" id="tkinter">
 <h2>Utiliser Turtle dans Tkinter</h2>
 <p class="muted">Tkinter sert à créer une interface graphique. On peut placer une zone Turtle dans une fenêtre Tkinter, puis ajouter des boutons, des textes et d'autres éléments autour.</p>
 <div class="split">
  <div class="demo">
   <h3>Comment les éléments se connectent</h3>
   <svg viewBox="0 0 500 300" role="img" aria-label="Schéma d'une fenêtre Tkinter avec une zone Turtle">
    <rect x="45" y="25" width="410" height="250" rx="12" fill="#172641" stroke="#69a7ff" stroke-width="3"/>
    <rect x="45" y="25" width="410" height="34" rx="10" fill="#29466d"/><circle cx="67" cy="42" r="5" fill="#ff8f8f"/><circle cx="85" cy="42" r="5" fill="#ffd479"/><circle cx="103" cy="42" r="5" fill="#62e3d1"/>
    <rect x="70" y="78" width="360" height="145" rx="8" fill="#091326" stroke="#62e3d1" stroke-width="2"/>
    <path d="M180 160 L320 160 L320 110 L180 110 Z" fill="none" stroke="#69a7ff" stroke-width="4"/>
    <path d="M180 160 L320 110" stroke="#62e3d1" stroke-width="4"/>
    <rect x="160" y="237" width="180" height="25" rx="7" fill="#315d8d"/>
    <text x="250" y="254" fill="white" font-size="13" text-anchor="middle">Bouton Tkinter</text>
    <text x="250" y="96" fill="#edf3ff" font-size="14" text-anchor="middle">Zone de dessin Turtle</text>
    <text x="250" y="17" fill="#edf3ff" font-size="13" text-anchor="middle">Fenêtre Tkinter</text>
   </svg>
   <div class="note">Tkinter crée la fenêtre. Le Canvas fournit la surface de dessin. TurtleScreen et RawTurtle permettent à Turtle de dessiner dans cette surface.</div>
  </div>
  <div class="demo">
   <h3>Code complet : Turtle dans Tkinter</h3>
   <pre id="tkCode">import tkinter as tk
import turtle

# Créer la fenêtre
fenetre = tk.Tk()
fenetre.title("Turtle dans Tkinter")

# Créer une surface de dessin
canvas = tk.Canvas(fenetre, width=500, height=350)
canvas.pack()

# Relier Turtle à la surface
ecran = turtle.TurtleScreen(canvas)
t = turtle.RawTurtle(ecran)

# Dessiner un carré
for i in range(4):
    t.forward(100)
    t.right(90)

# Lancer la fenêtre
fenetre.mainloop()</pre>
   <div class="copyrow"><button class="copy" data-target="tkCode">Copier le code</button></div>
  </div>
 </div>
 <h3 style="margin-top:25px">Ajouter un bouton qui commande la tortue</h3>
 <pre id="buttonCode"># À ajouter après la création de t
def avancer():
    t.forward(30)

bouton = tk.Button(fenetre, text="Avancer", command=avancer)
bouton.pack()</pre>
 <div class="copyrow"><button class="copy" data-target="buttonCode">Copier ce morceau</button></div>
 <div class="note"><strong>À retenir :</strong> avec Tkinter, utilise <code>turtle.RawTurtle(canvas)</code> au lieu de créer une fenêtre Turtle séparée avec <code>turtle.Turtle()</code>. La boucle <code>mainloop()</code> garde l'interface active.</div>
</section>

<section class="page" id="presentation">
 <div class="presentation">
  <h2>Présentation visuelle étape par étape</h2>
  <p class="muted">Utilise les flèches pour faire apparaître le dessin progressivement. Le code se construit en même temps.</p>
  <div class="slide">
   <div class="slide-count" id="slideCount">1 / 7</div>
   <div class="slide-progress" role="progressbar" aria-label="Progression de la présentation" aria-valuemin="1" aria-valuemax="7" aria-valuenow="1"><span id="slideProgress"></span></div>
   <svg id="slideArt" viewBox="0 0 650 260" aria-label="Dessin Turtle qui se construit"></svg>
   <p class="slide-caption" id="slideCaption"></p>
   <pre id="slideCode">import turtle

t = turtle.Turtle()</pre>
  </div>
  <div class="slide-controls">
   <button id="prevSlide">← Précédent</button>
   <button id="nextSlide">Suivant →</button>
  </div>
  <p class="muted" id="slideHint">Document de sourse : https://docs.google.com/document/d/1z0zpli5WZXTinaJZv0Hw3dl210cPnVvoKnFuiiZ9_fU/edit?usp=sharing</p>
  <button id="toShowcase" style="margin-top:18px;background:#176c69;border-color:#62e3d1">Voir la puissance de Turtle →</button>
 </div>
</section>

<section class="page" id="showcase">
 <h2>La puissance de Turtle</h2>
 <p class="muted">Modifie le code et observe le dessin en direct. Les deux exemples avancés représentent une voiture et un chien.</p>
 <div class="note">L'aperçu comprend les commandes Turtle courantes et les boucles <code>range()</code>. Une commande non prise en charge est signalée sous l'éditeur.</div>
 <div class="advanced-grid" id="advancedGrid"></div>
 <div class="note"><strong>À retenir :</strong> les boucles, les angles et les couleurs transforment quelques instructions simples en motifs complexes.</div>
</section>
</main>
<footer>Guide pédagogique Python Turtle • Exemples conçus pour être copiés et testés.</footer>
<script>
const items=[
["forward(distance)","Mouvement","Avance la tortue dans la direction où elle regarde.","t.forward(100)","Avance de 100 unités.","forward"],
["backward(distance)","Mouvement","Recule sans changer sa direction.","t.backward(60)","Recule de 60 unités.","backward"],
["right(angle)","Mouvement","Tourne vers la droite du nombre de degrés indiqué.","t.right(90)","Tourne de 90° à droite.","right"],
["left(angle)","Mouvement","Tourne vers la gauche du nombre de degrés indiqué.","t.left(45)","Tourne de 45° à gauche.","left"],
["goto(x, y)","Mouvement","Va à une coordonnée précise. Le crayon doit être levé pour ne pas tracer le trajet.","t.goto(80, 40)","Va à x=80, y=40.","goto"],
["setx(x)","Mouvement","Change seulement la coordonnée horizontale.","t.setx(120)","Place la tortue à x=120.","coords"],
["sety(y)","Mouvement","Change seulement la coordonnée verticale.","t.sety(-50)","Place la tortue à y=-50.","coords"],
["home()","Mouvement","Ramène la tortue au centre et à sa direction initiale.","t.home()","Retour au point de départ.","home"],
["setheading(angle)","Mouvement","Fixe la direction : 0° droite, 90° haut, 180° gauche, 270° bas.","t.setheading(90)","Regarde vers le haut.","heading"],
["circle(radius)","Formes","Dessine un cercle ou un arc avec le rayon donné.","t.circle(50)","Cercle de rayon 50.","circle"],
["dot(size, color)","Formes","Dessine un point rempli à la position actuelle.","t.dot(18, 'red')","Point rouge de taille 18.","dot"],
["stamp()","Formes","Imprime une copie de la forme de la tortue à sa position.","t.stamp()","Laisse une empreinte.","stamp"],
["penup()","Crayon","Lève le crayon : la tortue bouge sans tracer.","t.penup()","Déplacement sans ligne.","penup"],
["pendown()","Crayon","Baisse le crayon pour recommencer à tracer.","t.pendown()","Les déplacements dessinent.","pendown"],
["pensize(width)","Crayon","Change l'épaisseur du trait.","t.pensize(5)","Trait de 5 unités.","thick"],
["pencolor(color)","Crayon","Change la couleur du trait.","t.pencolor('blue')","Le trait devient bleu.","color"],
["fillcolor(color)","Crayon","Choisit la couleur de remplissage d'une forme.","t.fillcolor('orange')","Intérieur orange.","fill"],
["begin_fill() / end_fill()","Crayon","Encadre les instructions qui dessinent une forme à remplir.","t.begin_fill()\\nfor i in range(4):\\n    t.forward(80)\\n    t.right(90)\\nt.end_fill()","Remplit le carré.","fill"],
["speed(value)","Apparence","Règle la vitesse : 1 lent, 10 rapide, 0 instantané.","t.speed(5)","Vitesse moyenne.","speed"],
["shape(name)","Apparence","Change le curseur : 'turtle', 'arrow', 'circle', 'square' ou 'triangle'.","t.shape('turtle')","Curseur en forme de tortue.","shape"],
["shapesize(w, l)","Apparence","Modifie la hauteur et la longueur du curseur.","t.shapesize(2, 3)","Curseur agrandi.","shape"],
["hideturtle()","Apparence","Cache le curseur sans effacer le dessin.","t.hideturtle()","Le curseur disparaît.","hide"],
["showturtle()","Apparence","Affiche de nouveau le curseur.","t.showturtle()","Le curseur réapparaît.","show"],
["write(text)","Apparence","Écrit du texte à la position actuelle.","t.write('Bonjour!')","Écrit Bonjour!","write"],
["position() / pos()","Informations","Retourne les coordonnées actuelles (x, y).","print(t.position())","Affiche les coordonnées.","coords"],
["xcor() et ycor()","Informations","Retourne séparément la coordonnée x ou y.","print(t.xcor())\\nprint(t.ycor())","Affiche x puis y.","coords"],
["heading()","Informations","Retourne l'angle actuel de la tortue.","print(t.heading())","Affiche l'angle.","heading"],
["isdown()","Informations","Indique si le crayon est baissé : True ou False.","print(t.isdown())","Vérifie l'état du crayon.","penup"],
["clear()","Fenêtre","Efface les dessins de cette tortue.","t.clear()","Efface ses dessins.","clear"],
["reset()","Fenêtre","Efface le dessin et réinitialise la tortue.","t.reset()","Recommence à zéro.","reset"],
["bgcolor(color)","Fenêtre","Change la couleur de fond de la fenêtre Turtle.","turtle.bgcolor('lightblue')","Fond bleu pâle.","bg"],
["title(text)","Fenêtre","Change le titre de la fenêtre de dessin.","turtle.title('Mon dessin')","Change le titre.","title"],
["screensize(w, h)","Fenêtre","Définit la taille de la zone de dessin.","turtle.screensize(600, 400)","Zone de 600 × 400.","screen"],
["exitonclick()","Fenêtre","Ferme la fenêtre lorsque l'utilisateur clique dessus.","turtle.exitonclick()","Un clic ferme la fenêtre.","click"],
["done()","Fenêtre","Garde la fenêtre Turtle active à la fin du programme.","turtle.done()","À placer à la fin.","done"]
];
function art(kind){
let s='<svg viewBox="0 0 300 135" xmlns="http://www.w3.org/2000/svg"><defs><marker id="a" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6" fill="#62e3d1"/></marker></defs>';
const turtle=(x=150,y=67,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r})"><ellipse rx="16" ry="11" fill="#69a7ff"/><circle cx="14" cy="0" r="7" fill="#62e3d1"/><path d="M-7 -8 L-15 -15 M-7 8 L-15 15 M2 -9 L0 -17 M2 9 L0 17" stroke="#69a7ff" stroke-width="5" stroke-linecap="round"/></g>`;
const arrow=(x1,y1,x2,y2)=>`<path d="M${x1} ${y1} L${x2} ${y2}" stroke="#62e3d1" stroke-width="4" fill="none" marker-end="url(#a)"/>`;
if(['forward','backward'].includes(kind))s+=arrow(50,67,250,67)+turtle(kind==='backward'?215:80,67,kind==='backward'?180:0);
else if(['right','left','heading'].includes(kind))s+='<path d="M95 95 A55 55 0 0 1 205 95" stroke="#62e3d1" stroke-width="4" fill="none" marker-end="url(#a)"/>'+turtle(150,70,90);
else if(kind==='circle')s+='<circle cx="150" cy="67" r="43" fill="none" stroke="#62e3d1" stroke-width="4"/>'+turtle(193,67);
else if(kind==='dot')s+='<circle cx="150" cy="67" r="13" fill="#62e3d1"/>';
else if(['penup','pendown','thick'].includes(kind))s+='<path d="M55 45 L245 45 M55 95 L245 95" stroke="#69a7ff" stroke-width="'+(kind==='thick'?9:3)+'" stroke-dasharray="'+(kind==='penup'?'7 8':'0')+'"/>'+turtle(150,45);
else if(['color','fill'].includes(kind))s+='<rect x="95" y="27" width="110" height="80" fill="'+(kind==='fill'?'#ffb45f':'none')+'" stroke="#62e3d1" stroke-width="5"/>'+turtle(150,18);
else if(kind==='write')s+='<text x="150" y="78" text-anchor="middle" fill="#62e3d1" font-size="26">Bonjour!</text>';
else if(kind==='coords')s+='<path d="M40 105 H260 M150 120 V15" stroke="#7185a7" stroke-width="2"/><circle cx="205" cy="45" r="7" fill="#62e3d1"/>';
else s+=turtle();
return s+'</svg>';
}
function renderCommands(){const q=document.getElementById('search').value.toLowerCase(),f=document.getElementById('filter').value;const arr=items.filter(x=>(f==='all'||x[1]===f)&&x.join(' ').toLowerCase().includes(q));const groups=[...new Set(arr.map(x=>x[1]))];document.getElementById('sections').innerHTML=groups.map(g=>`<section><h2>${g}</h2><div class="grid">${arr.filter(x=>x[1]===g).map(x=>`<article class="card"><div class="category">${x[1]}</div><h3><code>${x[0]}</code></h3><div class="visual">${art(x[5])}</div><p>${x[2]}</p><pre>${x[3].replaceAll('\\\\n','\n')}</pre><p class="muted">${x[4]}</p></article>`).join('')}</div></section>`).join('')||'<p>Aucune commande trouvée.</p>';}
document.getElementById('search').addEventListener('input',renderCommands);document.getElementById('filter').addEventListener('change',renderCommands);renderCommands();
const examples=[
{title:"Un carré coloré",desc:"Utilise une boucle pour tracer quatre côtés et remplir la forme.",code:`import turtle\n\nturtle.bgcolor("#091326")\nt = turtle.Turtle()\nt.pencolor("#62e3d1")\nt.fillcolor("orange")\nt.begin_fill()\nfor i in range(4):\n    t.forward(100)\n    t.right(90)\nt.end_fill()\nt.hideturtle()\n\nturtle.done()`,kind:"square"},
{title:"Une étoile",desc:"Les angles permettent de créer une étoile à cinq branches.",code:`import turtle\n\nturtle.bgcolor("#091326")\nt = turtle.Turtle()\nt.pencolor("gold")\nt.pensize(4)\nfor i in range(5):\n    t.forward(150)\n    t.right(144)\nt.hideturtle()\n\nturtle.done()`,kind:"star"},
{title:"Une spirale",desc:"La distance augmente à chaque répétition pour créer une spirale.",code:`import turtle\n\nturtle.bgcolor("#091326")\nt = turtle.Turtle()\nt.pencolor("#62e3d1")\nt.speed(0)\nfor i in range(80):\n    t.forward(i * 2)\n    t.right(91)\nt.hideturtle()\n\nturtle.done()`,kind:"spiral"},
{title:"Un cercle multicolore",desc:"Change la couleur à chaque tour de boucle.",code:`import turtle\n\nturtle.setup(420, 420)\nturtle.bgcolor("#091326")\nt = turtle.Turtle()\nt.speed(0)\ncolors = ["red", "orange", "yellow", "green", "blue", "purple"]\nfor i in range(120):\n    t.pencolor(colors[i % 6])\n    t.circle(80)\n    t.right(3)\nt.hideturtle()\n\nturtle.done()`,kind:"flower"}
];
class PreviewError extends Error{}
function splitArguments(text){const args=[];let start=0,depth=0,quote=null,escaped=false;for(let i=0;i<text.length;i++){const ch=text[i];if(quote){if(ch===quote&&!escaped)quote=null;if(ch==="\\\\"&&!escaped)escaped=true;else escaped=false;continue;}if(ch==="'"||ch==='"'){quote=ch;continue;}if(ch==="("||ch==="[")depth++;else if(ch===")"||ch==="]")depth--;else if(ch===","&&depth===0){args.push(text.slice(start,i).trim());start=i+1;}}if(text.slice(start).trim())args.push(text.slice(start).trim());return args;}
function previewNumber(expression,env){const text=expression.trim();if(!/^[\dA-Za-z_+\-*/%().\s]+$/.test(text))throw new PreviewError(`Expression numérique non prise en charge : ${text}`);const names=[...new Set(text.match(/[A-Za-z_]\w*/g)||[])];for(const name of names)if(!Object.prototype.hasOwnProperty.call(env,name)||typeof env[name]!=="number")throw new PreviewError(`Variable numérique inconnue : ${name}`);let value;try{value=Function(...names,`"use strict"; return (${text});`)(...names.map(name=>env[name]));}catch(error){throw new PreviewError(`Expression invalide : ${text}`);}if(typeof value!=="number"||!Number.isFinite(value))throw new PreviewError(`Valeur numérique invalide : ${text}`);return value;}
function previewValue(expression,env){const text=expression.trim();if((text.startsWith('"')&&text.endsWith('"'))||(text.startsWith("'")&&text.endsWith("'"))){if(text[0]==='"'){try{return JSON.parse(text);}catch(error){throw new PreviewError("Texte Python invalide.");}}return text.slice(1,-1).replaceAll("\\'","'").replaceAll("\\\\","\\");}if(text.startsWith("[")&&text.endsWith("]"))return splitArguments(text.slice(1,-1)).map(value=>previewValue(value,env));const indexed=text.match(/^([A-Za-z_]\w*)\s*\[(.*)\]$/);if(indexed){const list=env[indexed[1]],index=previewNumber(indexed[2],env);if(!Array.isArray(list)||!Number.isInteger(index)||index<0||index>=list.length)throw new PreviewError(`Index invalide : ${text}`);return list[index];}if(Object.prototype.hasOwnProperty.call(env,text))return env[text];return previewNumber(text,env);}
function previewColor(value){if(typeof value!=="string"||!CSS.supports("color",value))throw new PreviewError(`Couleur invalide : ${value}`);return value;}
function interpretTurtle(source){
 const lines=source.split(/\r?\n/).map(raw=>({indent:(raw.match(/^[ \t]*/)[0].replaceAll("\t","    ")).length,text:raw.trim()})),env=Object.create(null),shapes=[];
 let x=0,y=0,heading=0,penDown=true,penColor="#000000",fillColor="#000000",background="#ffffff",penWidth=1,fillActive=false,currentPath=[[0,0]],commands=0;
 const position=()=>[x,y];
 const flushPath=(fill="none",closed=false)=>{if(currentPath.length>1)shapes.push({type:"path",points:currentPath,stroke:penColor,fill,width:penWidth,closed});currentPath=penDown?[position()]:[];};
 const moveTo=(nx,ny)=>{if(!Number.isFinite(nx)||!Number.isFinite(ny))throw new PreviewError("Coordonnée non finie.");x=nx;y=ny;if(penDown)currentPath.push(position());else currentPath=[position()];};
 const statement=line=>{
  if(++commands>30000)throw new PreviewError("Aperçu limité à 30 000 commandes.");
  if(line==="import turtle"||line==="t = turtle.Turtle()"||line==="turtle.done()"||line==="t.hideturtle()"||/^turtle\.setup\(.+\)$/.test(line)||/^t\.speed\(.+\)$/.test(line))return;
  const assignment=line.match(/^([A-Za-z_]\w*)\s*=\s*(.+)$/);if(assignment){env[assignment[1]]=previewValue(assignment[2],env);return;}
  const call=line.match(/^(turtle|t)\.(\w+)\((.*)\)$/);if(!call)throw new PreviewError(`Instruction non prise en charge : ${line}`);
  const target=call[1],method=call[2],args=splitArguments(call[3]).map(value=>previewValue(value,env));
  if(target==="turtle"&&method==="bgcolor"){if(args.length!==1)throw new PreviewError("bgcolor() attend une couleur.");background=previewColor(args[0]);return;}
  if(target==="turtle"&&method==="setup")return;
  if(target!=="t")throw new PreviewError(`Instruction non prise en charge : ${line}`);
  const oneNumber=()=>{if(args.length!==1||typeof args[0]!=="number")throw new PreviewError(`${method}() attend un nombre.`);return args[0];};
  if(method==="forward"||method==="backward"){const distance=oneNumber()*(method==="backward"?-1:1),radians=heading*Math.PI/180;moveTo(x+distance*Math.cos(radians),y+distance*Math.sin(radians));}
  else if(method==="right"||method==="left"){const angle=oneNumber();heading+=(method==="right"?-angle:angle);}
  else if(method==="setheading"){heading=oneNumber();}
  else if(method==="goto"){if(args.length!==2||args.some(value=>typeof value!=="number"))throw new PreviewError("goto() attend les coordonnées x et y.");moveTo(args[0],args[1]);}
  else if(method==="setx"||method==="sety"){const value=oneNumber();moveTo(method==="setx"?value:x,method==="sety"?value:y);}
  else if(method==="home"){moveTo(0,0);heading=0;}
  else if(method==="penup"){flushPath();penDown=false;currentPath=[];}
  else if(method==="pendown"){penDown=true;currentPath=[position()];}
  else if(method==="pencolor"){flushPath();penColor=previewColor(args[0]);}
  else if(method==="fillcolor"){if(args.length!==1)throw new PreviewError("fillcolor() attend une couleur.");fillColor=previewColor(args[0]);}
  else if(method==="pensize"){const width=oneNumber();if(width<=0)throw new PreviewError("pensize() doit être supérieur à zéro.");flushPath();penWidth=width;}
  else if(method==="begin_fill"){if(args.length)throw new PreviewError("begin_fill() ne prend pas d'argument.");flushPath();fillActive=true;}
  else if(method==="end_fill"){if(args.length)throw new PreviewError("end_fill() ne prend pas d'argument.");flushPath(fillActive?fillColor:"none",fillActive);fillActive=false;}
  else if(method==="circle"){const radius=oneNumber();if(radius===0)throw new PreviewError("circle() ne peut pas avoir un rayon nul.");if(penDown)shapes.push({type:"circle",x:x-radius*Math.sin(heading*Math.PI/180),y:y+radius*Math.cos(heading*Math.PI/180),radius:Math.abs(radius),stroke:penColor,fill:fillActive?fillColor:"none",width:penWidth});}
  else if(method==="dot"){if(args.length<1||args.length>2||typeof args[0]!=="number"||args[0]<=0)throw new PreviewError("dot() attend une taille positive et une couleur facultative.");const color=args.length===2?previewColor(args[1]):penColor;shapes.push({type:"circle",x,y,radius:args[0]/2,stroke:color,fill:color,width:penWidth});}
  else if(method==="clear"){shapes.length=0;currentPath=penDown?[position()]:[];fillActive=false;}
  else throw new PreviewError(`Commande Turtle non prise en charge : t.${method}()`);
 };
 function executeBlock(start,end,indent){let i=start;while(i<end){const line=lines[i];if(!line.text||line.text.startsWith("#")){i++;continue;}if(line.indent<indent)return i;if(line.indent>indent)throw new PreviewError(`Indentation inattendue à la ligne ${i+1}.`);const loop=line.text.match(/^for\s+([A-Za-z_]\w*)\s+in\s+range\((.*)\):$/);if(!loop){statement(line.text);i++;continue;}const rangeArgs=splitArguments(loop[2]).map(value=>previewNumber(value,env));if(rangeArgs.length<1||rangeArgs.length>3)throw new PreviewError("Utilise range(n), range(début, fin) ou range(début, fin, pas).");const begin=rangeArgs.length===1?0:rangeArgs[0],finish=rangeArgs.length===1?rangeArgs[0]:rangeArgs[1],step=rangeArgs.length===3?rangeArgs[2]:1;if(step===0)throw new PreviewError("Le pas de range() ne peut pas être zéro.");let bodyStart=i+1;while(bodyStart<end&&(!lines[bodyStart].text||lines[bodyStart].text.startsWith("#")))bodyStart++;if(bodyStart>=end||lines[bodyStart].indent<=indent)throw new PreviewError(`La boucle ligne ${i+1} doit contenir un bloc indenté.`);const bodyIndent=lines[bodyStart].indent;let bodyEnd=bodyStart;while(bodyEnd<end){const bodyLine=lines[bodyEnd];if(bodyLine.text&&bodyLine.indent<=indent)break;bodyEnd++;}let iterations=0;for(let value=begin;step>0?value<finish:value>finish;value+=step){if(++iterations>10000)throw new PreviewError("Boucle limitée à 10 000 répétitions.");env[loop[1]]=value;executeBlock(bodyStart,bodyEnd,bodyIndent);}i=bodyEnd;}return i;}
 const first=lines.findIndex(line=>line.text&&!line.text.startsWith("#"));if(first>=0){if(lines[first].indent!==0)throw new PreviewError("Le code doit commencer sans indentation.");executeBlock(first,lines.length,0);}
 flushPath();return{shapes,background,commands};
}
function renderTurtlePreview(source,svg){const drawing=interpretTurtle(source),width=520,height=320,padding=20,xs=[],ys=[];for(const shape of drawing.shapes){if(shape.type==="path"){for(const point of shape.points){xs.push(point[0]);ys.push(point[1]);}}else{xs.push(shape.x-shape.radius,shape.x+shape.radius);ys.push(shape.y-shape.radius,shape.y+shape.radius);}}if(!xs.length){xs.push(-1,1);ys.push(-1,1);}const minX=Math.min(...xs),maxX=Math.max(...xs),minY=Math.min(...ys),maxY=Math.max(...ys),scale=Math.min((width-padding*2)/(maxX-minX||1),(height-padding*2)/(maxY-minY||1)),originX=(width-(maxX-minX)*scale)/2,originY=(height-(maxY-minY)*scale)/2,mapX=value=>originX+(value-minX)*scale,mapY=value=>height-originY-(value-minY)*scale,ns="http://www.w3.org/2000/svg";while(svg.firstChild)svg.removeChild(svg.firstChild);const bg=document.createElementNS(ns,"rect");bg.setAttribute("width",width);bg.setAttribute("height",height);bg.setAttribute("fill",drawing.background);svg.appendChild(bg);svg.setAttribute("viewBox",`0 0 ${width} ${height}`);for(const shape of drawing.shapes){const element=document.createElementNS(ns,shape.type);if(shape.type==="path"){const d=shape.points.map((point,index)=>`${index?"L":"M"}${mapX(point[0]).toFixed(2)} ${mapY(point[1]).toFixed(2)}`).join(" ")+(shape.closed?" Z":"");element.setAttribute("d",d);element.setAttribute("fill",shape.fill);element.setAttribute("stroke",shape.stroke);element.setAttribute("stroke-width",(shape.width*scale).toFixed(2));element.setAttribute("stroke-linejoin","round");element.setAttribute("stroke-linecap","round");}else{element.setAttribute("cx",mapX(shape.x).toFixed(2));element.setAttribute("cy",mapY(shape.y).toFixed(2));element.setAttribute("r",(shape.radius*scale).toFixed(2));element.setAttribute("fill",shape.fill);element.setAttribute("stroke",shape.stroke);element.setAttribute("stroke-width",(shape.width*scale).toFixed(2));}svg.appendChild(element);}return drawing.commands;}
function attachLivePreview(editorId,svgId,statusId){const editor=document.getElementById(editorId),svg=document.getElementById(svgId),status=document.getElementById(statusId);let timer;const update=()=>{try{const commands=renderTurtlePreview(editor.value,svg);status.textContent=`Aperçu actualisé (${commands} instructions).`;status.classList.remove("error");}catch(error){if(!(error instanceof PreviewError))throw error;status.textContent=`Aperçu non actualisé : ${error.message}`;status.classList.add("error");}};editor.addEventListener("input",()=>{clearTimeout(timer);timer=setTimeout(update,180);});update();}
function escapeHtml(text){return text.replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;");}
document.getElementById('exampleGrid').innerHTML=examples.map((e,i)=>`<article class="example"><h3>${e.title}</h3><p class="muted">${e.desc}</p><div class="visual"><svg id="exampleArt${i}" viewBox="0 0 520 320" role="img" aria-label="Aperçu modifiable de ${e.title}"></svg></div><textarea class="code-editor" id="ex${i}" spellcheck="false" aria-label="Code Python de ${e.title}">${escapeHtml(e.code)}</textarea><p class="preview-status" id="exampleStatus${i}" aria-live="polite"></p><div class="copyrow"><button class="copy" data-target="ex${i}">Copier le code</button></div></article>`).join('');
examples.forEach((e,i)=>attachLivePreview(`ex${i}`,`exampleArt${i}`,`exampleStatus${i}`));
document.addEventListener('click',e=>{const b=e.target.closest('.copy');if(!b)return;const el=document.getElementById(b.dataset.target),text=el instanceof HTMLTextAreaElement?el.value:el.innerText;navigator.clipboard.writeText(text).then(()=>{b.textContent='Copié !';setTimeout(()=>b.textContent='Copier le code',1300)}).catch(()=>{b.textContent='Sélectionne le code';});});
function showTab(id){document.querySelectorAll('.page').forEach(p=>p.classList.toggle('active',p.id===id));document.querySelectorAll('.tab').forEach(b=>b.classList.toggle('active',b.dataset.tab===id));window.scrollTo({top:0,behavior:'smooth'});}
document.querySelectorAll('.tab').forEach(b=>b.addEventListener('click',()=>showTab(b.dataset.tab)));document.getElementById('toShowcase').addEventListener('click',()=>showTab('showcase'));
const squareSetup='import turtle\n\nturtle.bgcolor("#091326")\nt = turtle.Turtle()\nt.speed(3)\nt.pencolor("#62e3d1")';
const slides=[
{code:squareSetup,caption:"On prépare la tortue et la couleur du trait.",draw:0},
{code:squareSetup+'\nt.forward(100)',caption:"Premier côté : la tortue avance de 100 unités.",draw:1},
{code:squareSetup+'\nt.forward(100)\nt.right(90)\nt.forward(100)',caption:"Après un quart de tour, le deuxième côté apparaît.",draw:2},
{code:squareSetup+'\nt.forward(100)\nt.right(90)\nt.forward(100)\nt.right(90)\nt.forward(100)',caption:"La tortue tourne et trace le troisième côté.",draw:3},
{code:squareSetup+'\nt.forward(100)\nt.right(90)\nt.forward(100)\nt.right(90)\nt.forward(100)\nt.right(90)\nt.forward(100)',caption:"Le quatrième côté rejoint le point de départ : le carré est fermé.",draw:4},
{code:'import turtle\n\nturtle.bgcolor("#091326")\nt = turtle.Turtle()\nt.speed(3)\nt.pencolor("#62e3d1")\nt.fillcolor("orange")\nt.begin_fill()\nfor i in range(4):\n    t.forward(100)\n    t.right(90)\nt.end_fill()',caption:"Une boucle répète les quatre côtés et begin_fill() colore l'intérieur.",draw:5},
{code:'import turtle\n\nturtle.bgcolor("#091326")\nt = turtle.Turtle()\nt.speed(3)\nt.pencolor("#62e3d1")\nt.fillcolor("orange")\nt.begin_fill()\nfor i in range(4):\n    t.forward(100)\n    t.right(90)\nt.end_fill()\n\nturtle.done()',caption:"Le dessin est terminé et la fenêtre Turtle reste ouverte.",draw:6}
];let slide=0;
function drawSlide(n){const paths=['','<path d="M320 130 L420 130"','<path d="M320 130 L420 130 L420 230"','<path d="M320 130 L420 130 L420 230 L320 230"','<path d="M320 130 L420 130 L420 230 L320 230 Z"','<path d="M320 130 L420 130 L420 230 L320 230 Z"','<path d="M320 130 L420 130 L420 230 L320 230 Z"'],filled=n>=5,x=n===0?320:n===1?420:n===2?420:320,y=n===0||n===1?130:n===2||n===3?230:130,rotation=n===2||n===3?90:0;document.getElementById('slideArt').innerHTML='<rect width="650" height="260" fill="#091326"/>'+ (n?`${paths[n]} fill="${filled?'#ffb45f':'none'}" stroke="#62e3d1" stroke-width="5" stroke-linejoin="round"/>`:'')+`<g transform="translate(${x} ${y}) rotate(${rotation})"><path d="M-8 -7 L9 0 L-8 7 Z" fill="#69a7ff" stroke="#edf3ff" stroke-width="1.5"/></g>`;document.getElementById('slideCode').textContent=slides[n].code;document.getElementById('slideCaption').textContent=slides[n].caption;document.getElementById('slideCount').textContent=(n+1)+' / '+slides.length;document.getElementById('slideProgress').style.width=((n+1)/slides.length*100)+'%';document.querySelector('.slide-progress').setAttribute('aria-valuenow',n+1);document.getElementById('prevSlide').disabled=n===0;document.getElementById('nextSlide').disabled=n===slides.length-1;}
document.getElementById('prevSlide').addEventListener('click',()=>{if(slide>0)drawSlide(--slide)});document.getElementById('nextSlide').addEventListener('click',()=>{if(slide<slides.length-1)drawSlide(++slide)});document.addEventListener('keydown',e=>{if(!document.getElementById('presentation').classList.contains('active'))return;if(e.key==='ArrowRight'&&slide<slides.length-1)drawSlide(++slide);if(e.key==='ArrowLeft'&&slide>0)drawSlide(--slide);});drawSlide(0);
const advanced=[
{title:"Voiture sportive",desc:"Une carrosserie profilée, des vitres, des roues détaillées et des phares, dessinés avec Turtle.",code:`import turtle

turtle.setup(700, 500)
turtle.bgcolor("#091326")
t = turtle.Turtle()
t.speed(0)
t.pensize(3)

# Carrosserie
t.pencolor("#62e3d1")
t.fillcolor("#1976d2")
t.penup()
t.goto(-210, -55)
t.pendown()
t.begin_fill()
t.goto(-190, 5)
t.goto(-115, 5)
t.goto(-65, 65)
t.goto(45, 65)
t.goto(105, 5)
t.goto(165, -5)
t.goto(180, -30)
t.goto(180, -55)
t.goto(-210, -55)
t.end_fill()

# Vitres
t.pencolor("#dceaff")
t.fillcolor("#9cecf1")
t.penup()
t.goto(-102, 14)
t.pendown()
t.begin_fill()
t.goto(-58, 52)
t.goto(-12, 52)
t.goto(-12, 14)
t.goto(-102, 14)
t.end_fill()
t.penup()
t.goto(-1, 14)
t.pendown()
t.begin_fill()
t.goto(-1, 52)
t.goto(38, 52)
t.goto(78, 14)
t.goto(-1, 14)
t.end_fill()

# Roues et moyeux
t.pencolor("#edf3ff")
t.fillcolor("#111827")
t.penup()
t.goto(-125, -80)
t.pendown()
t.begin_fill()
t.circle(30)
t.end_fill()
t.penup()
t.goto(105, -80)
t.pendown()
t.begin_fill()
t.circle(30)
t.end_fill()
t.penup()
t.goto(-125, -50)
t.dot(16, "#62e3d1")
t.goto(105, -50)
t.dot(16, "#62e3d1")

# Portière, poignée, pare-chocs et phares
t.pencolor("#dceaff")
t.pensize(2)
t.penup()
t.goto(-4, 8)
t.pendown()
t.goto(-4, -48)
t.goto(70, -48)
t.goto(70, 8)
t.penup()
t.goto(12, -5)
t.pendown()
t.goto(35, -5)
t.pencolor("#ffd479")
t.pensize(5)
t.penup()
t.goto(164, -20)
t.dot(15, "#ffd479")
t.goto(-195, -26)
t.dot(12, "#ff8f8f")
t.pencolor("#dceaff")
t.pensize(4)
t.penup()
t.goto(155, -57)
t.pendown()
t.goto(180, -57)
t.goto(-210, -57)
t.hideturtle()
turtle.done()`},
{title:"Chien fidèle",desc:"Un chien de profil avec oreilles, museau, collier, pattes, queue et détails du visage.",code:`import turtle

turtle.setup(700, 500)
turtle.bgcolor("#091326")
t = turtle.Turtle()
t.speed(0)
t.pensize(3)

# Queue
t.pencolor("#dceaff")
t.fillcolor("#b87945")
t.penup()
t.goto(-125, 20)
t.pendown()
t.begin_fill()
t.goto(-176, 76)
t.goto(-158, 20)
t.goto(-126, -3)
t.end_fill()

# Pattes arrière et avant
t.pencolor("#dceaff")
t.fillcolor("#9c6238")
t.penup()
t.goto(-112, -15)
t.pendown()
t.begin_fill()
t.goto(-78, -18)
t.goto(-82, -82)
t.goto(-116, -82)
t.goto(-112, -15)
t.end_fill()
t.penup()
t.goto(-48, -18)
t.pendown()
t.begin_fill()
t.goto(-15, -18)
t.goto(-18, -82)
t.goto(-52, -82)
t.goto(-48, -18)
t.end_fill()
t.penup()
t.goto(34, -12)
t.pendown()
t.begin_fill()
t.goto(65, -12)
t.goto(70, -82)
t.goto(38, -82)
t.goto(34, -12)
t.end_fill()
t.penup()
t.goto(76, -10)
t.pendown()
t.begin_fill()
t.goto(103, -8)
t.goto(108, -82)
t.goto(78, -82)
t.goto(76, -10)
t.end_fill()

# Corps
t.pencolor("#f2c078")
t.fillcolor("#d99a58")
t.penup()
t.goto(-135, -24)
t.pendown()
t.begin_fill()
t.goto(-140, 18)
t.goto(-112, 47)
t.goto(-55, 55)
t.goto(26, 48)
t.goto(72, 26)
t.goto(86, -17)
t.goto(53, -31)
t.goto(-105, -34)
t.goto(-135, -24)
t.end_fill()

# Poitrail
t.pencolor("#fff0cf")
t.fillcolor("#fff0cf")
t.penup()
t.goto(40, 30)
t.pendown()
t.begin_fill()
t.goto(71, 23)
t.goto(81, -20)
t.goto(48, -29)
t.goto(29, 5)
t.goto(40, 30)
t.end_fill()

# Tête et museau
t.pencolor("#f2c078")
t.fillcolor("#d99a58")
t.penup()
t.goto(55, 35)
t.pendown()
t.begin_fill()
t.goto(61, 73)
t.goto(92, 94)
t.goto(126, 84)
t.goto(141, 57)
t.goto(132, 31)
t.goto(105, 18)
t.goto(72, 22)
t.goto(55, 35)
t.end_fill()
t.fillcolor("#f4d2a1")
t.penup()
t.goto(119, 56)
t.pendown()
t.begin_fill()
t.goto(153, 55)
t.goto(168, 42)
t.goto(158, 27)
t.goto(130, 31)
t.goto(119, 56)
t.end_fill()

# Oreille, collier et visage
t.pencolor("#8a4f30")
t.fillcolor("#8a4f30")
t.penup()
t.goto(73, 76)
t.pendown()
t.begin_fill()
t.goto(77, 122)
t.goto(108, 89)
t.goto(100, 72)
t.goto(73, 76)
t.end_fill()
t.pencolor("#ff6b7a")
t.fillcolor("#ff6b7a")
t.penup()
t.goto(46, 34)
t.pendown()
t.begin_fill()
t.goto(57, 34)
t.goto(64, 5)
t.goto(52, 2)
t.goto(46, 34)
t.end_fill()
t.pencolor("#091326")
t.penup()
t.goto(123, 69)
t.dot(9, "#091326")
t.goto(163, 46)
t.dot(11, "#091326")
t.pensize(2)
t.goto(145, 30)
t.pendown()
t.goto(132, 23)
t.goto(119, 27)
t.hideturtle()
turtle.done()`}
];
document.getElementById('advancedGrid').innerHTML=advanced.map((item,i)=>`<article class="advanced-card"><div class="category">Dessin avancé ${i+1}</div><h3>${item.title}</h3><p class="muted">${item.desc}</p><div class="visual"><svg id="advancedArt${i}" viewBox="0 0 520 320" role="img" aria-label="Aperçu modifiable de ${item.title}"></svg></div><textarea class="code-editor" id="advancedCode${i}" spellcheck="false" aria-label="Code Python du dessin ${item.title}">${escapeHtml(item.code)}</textarea><p class="preview-status" id="advancedStatus${i}" aria-live="polite"></p><div class="copyrow"><button class="copy" data-target="advancedCode${i}">Copier le code</button></div></article>`).join('');
advanced.forEach((item,i)=>attachLivePreview(`advancedCode${i}`,`advancedArt${i}`,`advancedStatus${i}`));
</script>
</body>
</html>
