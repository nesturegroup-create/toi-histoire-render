"""Grandpa Part1 v4 HAND-AUTHORED shot by shot, early-demo method. No stage template, no camera formula."""
from engine.studio import *
NAAM='grandpa-part1-v4'
LINES=[['l001', 'You are newborn Pip, lying on your blue blanket.'], ['l002', 'Grandpa holds his stopwatch. Three point five seconds.'], ['l003', 'Nobody else in the room notices his quiet smile.'], ['l004', 'Why would a newborn need timing, Pip?'], ['l005', 'Grandpa writes the number inside a small red notebook.'], ['l006', 'At six months old, plush rabbits land around you.'], ['l007', 'One rabbit lands beside you. You reach softly.'], ['l008', 'The second rabbit lands near the blanket edge.'], ['l009', 'Then a third rabbit drops by your feet.'], ['l010', 'The third rabbit rests near your feet.'], ['l011', 'Grandpa claps twice beside your blanket: tap, tap.'], ['l012', 'Remember those two taps, because they will matter later.'], ['l013', 'At age one, two plush rabbits land together.'], ['l014', 'One lands fast on your left side.'], ['l015', 'The other lands low on your right side.'], ['l016', 'Both rabbits stay close. No looking away.'], ['l017', 'Your tiny hands stay soft, loose, and relaxed.'], ['l018', 'Grandpa whispers, "Egg hands, Pip, soft hands always."'], ['l019', 'Can hands that soft ever become truly strong?'], ['l020', 'Grandpa already knows, but he keeps his secret.'], ['l021', 'At age five, your secret training hides inside chores.'], ['l022', 'Grandpa lowers an empty bucket deep into the well.'], ['l023', 'You pull the rope. The bucket climbs slowly.'], ['l024', 'The bucket rises. Heavy. Cold water sloshing.'], ['l025', 'Red strawberries float on the cold water.'], ['l026', 'A carp splashes up inside the bucket.'], ['l027', 'You lift five kilograms and still keep smiling.'], ['l028', 'Grandpa taps the well stones twice: tap, tap.'], ['l029', '"Every new subscriber adds one kilogram, Pip," he says.'], ['l030', 'Wait, subscribers can make your bucket heavier somehow?'], ['l031', 'Tap subscribe now, and Pip lifts even more.'], ['l032', 'Each kilogram makes the next pull a little harder.'], ['l033', 'At age six, breakfast quietly becomes your training ground.'], ['l034', 'Grandpa sends your pancake plate across the table.'], ['l035', 'The plate lands safely in your hands.'], ['l036', 'Your spoon lands beside the plate.'], ['l037', 'A full glass of milk tips toward you.'], ['l038', 'You steady the glass without spilling one drop.'], ['l039', 'Then three eggs roll quickly across the table.'], ['l040', 'You stop every egg. Soft fingers. Careful.'], ['l041', 'Not one thin shell cracks during breakfast today.'], ['l042', '"Egg hands," Grandpa says, nodding with quiet pride.'], ['l043', 'A blob of jam lands on his nose.'], ['l044', 'He tastes it slowly, pretending to look serious.'], ['l045', 'You laugh so hard the pancakes start shaking.'], ['l046', 'Strong and gentle can live in same hands.'], ['l047', 'At age seven, fallen leaves cover the whole yard.'], ['l048', 'Your broom feels heavier. Strangely heavier.'], ['l049', 'Hidden stones are packed inside the hollow broom handle.'], ['l050', 'Grandpa secretly added two kilograms during the winter.'], ['l051', 'You sweep the leaves faster than you did yesterday.'], ['l052', 'The leaf pile grows into a rustling mountain.'], ['l053', 'Then the empty gas bottle needs moving outside.'], ['l054', 'It weighs twelve kilograms, even without any gas.'], ['l055', 'The bottle stays in front, knees bent carefully.'], ['l056', 'Step by step. Careful steps. Across.'], ['l057', 'Grandpa pretends to nap, eyes closed tight.'], ['l058', 'His red notebook peeks out from his pocket.'], ['l059', 'That notebook again, Pip, what is inside it?'], ['l060', 'At age eight, the bakery run finally begins.'], ['l061', 'Three kilometres stand between you and warm bread.'], ['l062', 'Grandpa clicks his stopwatch and asks, "Ready, Pip?"'], ['l063', 'You sprint past houses. Dogs bark loudly.'], ['l064', 'The postman waves at you from his scooter.'], ['l065', 'His parcel slides sideways toward the busy road.'], ['l066', 'You overtake the scooter. Catch the parcel.'], ['l067', '"How did you do that?" the postman shouts.'], ['l068', 'You hand back the parcel and keep running.'], ['l069', 'The bakery door opens and its bell rings.'], ['l070', 'Fourteen minutes exactly, a brand new personal record.'], ['l071', 'You carry warm bread home, dropping zero crumbs.'], ['l072', 'That night, you lie awake and cannot sleep.'], ['l073', 'His red training chart hangs on the wall.'], ['l074', 'You lean close and read every line.'], ['l075', 'The first line says newborn timing, three point five.'], ['l076', 'The next line says rabbits at six months.'], ['l077', 'Every ordinary chore has a secret level number.'], ['l078', 'Sweeping leaves was already Level Four training, Pip.'], ['l079', 'The well bucket was only Level Three.'], ['l080', 'Breakfast catching reached Level Five without you knowing.'], ['l081', 'The bakery run pushed you to Level Six.'], ['l082', 'Wait, Grandpa planned every single day for years?'], ['l083', 'A blue marble rolls beside the wall chart.'], ['l084', 'It stops near your shoe, perfectly still.'], ['l085', 'Grandpa stands in the doorway, smiling at you.'], ['l086', '"Tomorrow, your school will see Level Seven," he says.'], ['l087', 'Next morning, the schoolyard buzzes with excited voices.'], ['l088', 'Rocco lifts a bench. Heavy bench. Crowd gasps.'], ['l089', 'Everyone at school calls him the Strongest Kid.'], ['l090', 'He points one thick finger straight at you.'], ['l091', '"Tiny Pip cannot lift anything heavy," Rocco laughs.'], ['l092', 'Your fingers remember that first newborn timing.'], ['l093', 'You squeeze the blue marble gently in your pocket.'], ['l094', 'Egg hands, Pip, never angry hands, remember that.'], ['l095', 'Rocco drops the bench and dust flies everywhere.'], ['l096', 'Before you can answer, loud brakes screech nearby.'], ['l097', 'A runaway cart rolls toward the school gate.'], ['l098', 'Zara stands frozen beside the school gate.'], ['l099', 'Wooden crates bounce while the wheels spin wildly.'], ['l100', 'Everyone screams, but nobody else moves forward.'], ['l101', 'Grandpa taps the fence twice: tap, tap.'], ['l102', 'You hear those two taps across the yard.'], ['l103', 'Two taps means trust your training, Pip.'], ['l104', 'You run straight toward the rolling cart.'], ['l105', 'Rocco steps backward with his mouth wide open.'], ['l106', 'Zara reaches one shaking hand toward you.'], ['l107', 'The cart weighs far more than twelve kilograms.'], ['l108', 'Melons inside add twenty kilograms of rolling weight.'], ['l109', 'Can your soft egg hands stop it safely?'], ['l110', 'Grandpa points to the chart. Level Ten.']]
PLANTS={'two taps':('l011','l101'),'egg hands':('l018','l109'),'newborn timing':('l001','l092'),'blue marble':('l083','l093'),'red':('l005','l110')}
NIYAM=dict(shot=(1.,2.6),jumla=9,raftar=(200,235),sfx_min=40,sfx_shuru=4)
P=math.pi
def rabbit(c='#ffb3c1'):
 T=Thing();T.ball(0,0,.16,.16,c,sub=3,sq=(.85,.75,1.05));T.ball(0,-.10,.34,.11,c,sub=3)
 for x in(-.06,.06):T.ball(x,0,.52,.045,c,sub=2,sq=(.55,.35,2.4))
 T.ball(-.04,-.20,.37,.018,'#1c1c2e',sub=2);T.ball(.04,-.20,.37,.018,'#1c1c2e',sub=2);T.ball(0,-.21,.32,.02,'#e5383b',sub=2);return T
def notebook():
 T=Thing();T.box(0,0,0,.34,.035,.46,'#d92323',bevel=.01);T.box(0,-.025,.01,.29,.012,.40,'#fff6e0',bevel=.005)
 for i in range(5):
  T.ball(-.09,-.036,.14-i*.07,.016,'#e5383b',sub=2,sq=(1,.4,1))
  for d in range(i+1):T.ball(-.045+d*.035,-.036,.14-i*.07,.011,'#33405e',sub=2,sq=(1,.4,1))
 return T
def stopwatch():
 T=Thing();T.cyl(0,0,0,.17,.04,'#ffd23a',axis='y',n=32);T.cyl(0,-.028,0,.14,.016,'#ffffff',axis='y',n=32)
 for i in range(12):
  a=i*math.pi/6;T.box(.105*math.sin(a),-.042,.105*math.cos(a),.014,.008,.04 if i%3==0 else .024,'#1c1c2e',bevel=0)
 T.tube([(0,-.05,0),(.055,-.05,.075)],.012,'#d92323',8);T.ball(0,-.052,0,.018,'#1c1c2e',sub=2)
 T.box(0,0,.20,.06,.035,.07,'#33405e',bevel=.01);T.tube([(-.05,0,.25),(0,0,.31),(.05,0,.25)],.012,'#33405e',8);return T
def bucket():
 T=Thing();T.lathe(0,0,0,[(.24,0),(.30,.42),(.34,.48)],'#2f7dc0',n=26);T.cyl(0,0,.43,.31,.025,'#7fd4e8',n=26)
 for x,y in((-.15,-.08),(.02,.12),(.16,-.05),(-.05,-.16)):T.ball(x,y,.52,.09,'#e5383b',sub=2,sq=(.8,.8,1.15));T.ball(x,y,.63,.035,'#2fbf71',sub=2)
 T.tube([(-.32,0,.45),(-.2,0,.78),(0,0,.9),(.2,0,.78),(.32,0,.45)],.016,'#5a4232',8);return T
def carp():
 T=Thing();T.ball(0,0,0,.28,'#ff9f43',sub=3,sq=(1.7,.42,.62));T.add([(.4,0,0),(.68,0,.22),(.68,0,-.22)],[(0,1,2),(0,2,1)],'#e56b1f');T.ball(-.32,-.1,.06,.04,'#1c1c2e',sub=2);return T
def egg():
 T=Thing();T.ball(0,0,.09,.075,'#fff6e0',sub=3,sq=(.82,.82,1.15));return T
def pancake():
 T=Thing();T.cyl(0,0,0,.24,.035,'#f2c879',n=28);T.cyl(0,0,.035,.20,.025,'#e8a94e',n=28);T.box(0,0,.075,.09,.09,.035,'#ffe08a',bevel=.01);return T
def broom():
 T=Thing();T.tube([(0,0,.25),(.12,0,1.25)],.025,'#8a5a2b',8)
 for x in(-.16,-.08,0,.08,.16):T.tube([(0,0,.28),(x,0,0)],.018,'#e8c85a',6)
 T.box(0,0,.30,.34,.07,.09,'#2f9e8f',bevel=.01);return T
def gas():
 T=Thing();T.cyl(0,0,.30,.23,.60,'#e56b1f',n=28);T.ball(0,0,.62,.195,'#f07d28',sub=3,sq=(1,1,.55));T.cyl(0,0,.60,.235,.035,'#b34d12',n=28);T.cyl(0,0,.10,.235,.035,'#b34d12',n=28)
 T.cyl(0,0,.75,.055,.13,'#33405e',n=14);T.tube([(-.11,0,.86),(.11,0,.86)],.022,'#d92323',10);T.tube([(0,-.11,.86),(0,.11,.86)],.022,'#d92323',10);T.ball(0,0,.86,.04,'#ffd23a',sub=2)
 for x in(-.16,.16):T.tube([(x,0,.66),(x,0,.84)],.02,'#33405e',8)
 T.box(0,-.235,.34,.27,.015,.20,'#ffffff',bevel=0);T.box(0,-.245,.34,.18,.008,.05,'#d92323',bevel=0);return T
def parcel():
 T=Thing();T.box(0,0,.18,.52,.36,.36,'#c98a4a',bevel=.02);T.box(0,-.19,.18,.54,.015,.07,'#8a5a2b',bevel=0);T.box(0,-.19,.18,.07,.015,.38,'#8a5a2b',bevel=0);return T
def bread():
 T=Thing();T.ball(0,0,.12,.20,'#e8a94e',sub=3,sq=(1.7,.75,.65));return T
def marble():
 T=Thing();T.ball(0,0,.07,.07,'#2456d6',sub=3);T.ball(-.025,-.045,.115,.02,'#ffffff',sub=2);return T
def cart():
 T=Thing();T.box(0,0,.46,1.5,.82,.16,'#8a5a2b',bevel=.03)
 T.box(0,-.40,.60,1.5,.05,.16,'#7a4a21',bevel=.01);T.box(0,.40,.60,1.5,.05,.16,'#7a4a21',bevel=.01)
 for x in(-.52,.52):
  T.tube([(x,-.46,.21),(x,.46,.21)],.035,'#5a4232',10)
  for y in(-.44,.44):
   T.cyl(x,y,.21,.21,.07,'#33304a',axis='y',n=24)
   T.cyl(x,y-(.045 if y<0 else -.045),.21,.085,.03,'#f3ead8',axis='y',n=16)
   T.ball(x,y-(.06 if y<0 else -.06),.21,.035,'#e5383b',sub=2)
 for x,c in((-.42,'#c98a4a'),(.08,'#a8743a'),(.52,'#c98a4a')):T.box(x,0,.78,.46,.62,.48,c,bevel=.02)
 for x in(-.38,.10,.55):
  T.ball(x,-.18,1.14,.20,'#2fbf71',sub=3,sq=(1,.85,.9));T.ball(x,-.35,1.14,.09,'#1e7a46',sub=2,sq=(.35,.25,1.6))
 return T
def balloon():
 T=Thing();T.ball(0,0,.42,.28,'#e5383b',sub=3,sq=(.92,.92,1.12));T.tube([(0,0,.02),(.04,0,-.7),(0,0,-1.05)],.008,'#5a4232',6);return T
def bench():
 T=Thing();T.box(0,0,.48,1.7,.42,.09,'#8a5a2b',bevel=.02)
 for x in(-.7,.7):T.box(x,0,.22,.09,.36,.44,'#33405e',bevel=.01)
 return T
def blanket():
 T=Thing();T.box(0,0,.10,1.25,.85,.20,'#7fe0ff',bevel=.06);T.box(0,-.30,.22,1.25,.10,.06,'#ffffff',bevel=.02);T.box(0,.28,.22,1.25,.10,.06,'#ffd23a',bevel=.02);return T
def finger():
 # Grandpa hand at right, index finger reaching left, curled fingers + palm + sleeve
 T=Thing();T.tube([(.34,0,.02),(.12,0,.02),(-.08,0,0),(-.24,0,-.02)],.06,'#f2b98a',14);T.ball(-.27,0,-.02,.062,'#f2b98a',sub=3,sq=(1.15,.9,.9));T.ball(-.28,-.04,.025,.034,'#ffe3c8',sub=2,sq=(1,.5,.8))
 T.ball(.36,0,.02,.16,'#f2b98a',sub=3,sq=(1.15,.75,1.0))
 for dz in(-.11,-.04,.03,.10):T.tube([(.34,-.06,dz),(.20,-.11,dz),(.14,-.05,dz-.03)],.04,'#f2b98a',10)
 T.cyl(.58,0,.02,.17,.24,'#0f766e',axis='x',n=18);return T
def babyhands():
 T=Thing()
 for dx in(-.07,.07):
  T.ball(dx,0,0,.065,'#ffd9b8',sub=3,sq=(1,.85,1.1))
  for f in(-.035,0,.035):T.tube([(dx+f,-.045,.045),(dx+f,-.075,-.01),(dx+f,-.04,-.055)],.016,'#ffd9b8',8)
 return T
def splash():
 T=Thing()
 for a in range(10):
  th=a*math.pi/5;T.ball(.30*math.cos(th),.22*math.sin(th),.05+.10*abs(math.sin(th*2)),.035,'#bfefff',sub=2,sq=(.7,.7,1.5))
 T.cyl(0,0,0,.34,.025,'#7fd4e8',n=26);return T
def table():
 T=Thing();T.box(0,0,.78,2.3,.95,.09,'#a8743a',bevel=.02)
 for x in(-1.0,1.0):
  for y in(-.36,.36):T.box(x,y,.38,.09,.09,.76,'#7a4a21',bevel=.01)
 return T
def well():
 T=Thing()
 for row in range(3):
  for i in range(14):
   a=(i+(.5 if row%2 else 0))*math.pi/7;c=('#9aa0b5','#7d8299','#b2b7c9','#6f7288')[(i+row)%4]
   T.box(.82*math.cos(a),.82*math.sin(a),.16+row*.24,.38,.26,.23,c,bevel=.045)
 T.cyl(0,0,.72,.70,.07,'#243447',n=30);T.cyl(0,0,.70,.62,.05,'#2f7dc0',n=30)
 pts=[(.86*math.cos(i*math.pi/16),.86*math.sin(i*math.pi/16),.82) for i in range(33)];T.tube(pts,.055,'#c7cbda',10)
 for x in(-.95,.95):T.box(x,0,1.15,.14,.14,2.3,'#7a4a21',bevel=.02)
 T.box(-.52,0,2.42,1.25,1.05,.10,'#d92323',bevel=.03);T.box(.52,0,2.42,1.25,1.05,.10,'#b91c1c',bevel=.03)
 T.tube([(-.95,0,2.05),(.95,0,2.05)],.06,'#5a3a1c',10);T.cyl(.95,-.18,2.05,.16,.06,'#33405e',axis='y',n=16)
 T.tube([(0,0,2.05),(0,0,.85)],.024,'#e8dcc0',8);return T
def plate():
 T=Thing();T.cyl(0,0,0,.34,.035,'#ffffff',n=32);T.cyl(0,0,.035,.26,.03,'#f2c879',n=28);T.cyl(0,0,.065,.20,.025,'#e8a94e',n=28);return T
def spoon():
 T=Thing();T.ball(0,0,.16,.09,'#cfd6e4',sub=3,sq=(.75,.35,1.25));T.tube([(0,0,.05),(0,0,-.42)],.022,'#aab4c8',8);return T
def milk():
 T=Thing();T.cyl(0,0,.22,.15,.44,'#ffffff',n=24);T.cyl(0,0,.24,.135,.40,'#fffdf5',n=24);T.cyl(0,0,.40,.152,.05,'#38a8ff',n=24);T.cyl(0,0,.46,.15,.03,'#ffffff',n=24);return T
def jam():
 T=Thing();T.ball(0,0,0,.085,'#d90452',sub=3,sq=(1,.75,1.15));T.ball(.05,-.04,.07,.04,'#ff4d8d',sub=2);return T
def kgmeter(n=5):
 T=Thing();T.box(0,0,.30,.16,.07,.72,'#33405e',bevel=.02)
 for i in range(8):T.box(0,-.045,.06+i*.085,.11,.015,.055,'#e5383b' if i<n else '#5b6478',bevel=0)
 T.ball(0,-.06,.72,.075,'#ffd23a',sub=2);return T
def page(level=1):
 # red training chart: picture rows (watch, rabbit, bucket, broom, egg, bread)
 # with level dots and a meter bar in every row, all inside the page
 T=Thing();T.box(0,0,0,.46,.035,.62,'#d92323',bevel=.015);T.box(0,-.028,0,.40,.014,.56,'#fff6e0',bevel=.008,em=.45)
 T.box(0,-.040,.245,.36,.01,.055,'#d92323',bevel=0)
 for i in range(5):T.ball(-.12+i*.06,-.048,.245,.016,'#ffd23a',sub=2)
 icons=['watch','rabbit','bucket','broom','egg','bread']
 for r,ic in enumerate(icons):
  z=.165-r*.082; done=(r+1)<=min(level,6)
  T.box(0,-.038,z-.041,.36,.006,.004,'#d8cdb4',bevel=0)
  x=-.145
  if ic=='watch':
   T.cyl(x,-.045,z,.030,.012,'#ffd23a',axis='y',n=18);T.cyl(x,-.052,z,.022,.006,'#ffffff',axis='y',n=18)
   T.tube([(x,-.056,z),(x+.012,-.056,z+.014)],.004,'#d92323',6)
  elif ic=='rabbit':
   T.ball(x,-.045,z-.008,.026,'#ffb3c1',sub=2,sq=(.9,.4,1))
   for dx in(-.012,.012):T.ball(x+dx,-.045,z+.026,.009,'#ffb3c1',sub=2,sq=(.6,.4,2.2))
  elif ic=='bucket':
   T.box(x,-.045,z-.004,.052,.012,.048,'#2f7dc0',bevel=.004);T.box(x,-.052,z+.020,.056,.006,.010,'#7fd4e8',bevel=0)
  elif ic=='broom':
   T.tube([(x-.02,-.048,z+.028),(x+.008,-.048,z-.006)],.006,'#8a5a2b',6)
   T.box(x+.016,-.048,z-.018,.040,.008,.026,'#e8c85a',bevel=.003)
  elif ic=='egg':
   T.ball(x,-.045,z,.024,'#fff6e0',sub=2,sq=(.82,.4,1.15))
  else:
   T.ball(x,-.045,z,.028,'#e8a94e',sub=2,sq=(1.5,.4,.7))
  for d in range(6):
   T.ball(-.085+d*.032,-.048,z+.012,.0105,'#e5383b' if d<=r else '#c9c4d6',sub=2,sq=(1,.45,1))
  for d in range(6):
   T.box(-.085+d*.032,-.046,z-.018,.026,.008,.016,'#2fbf71' if (done and d<=r) else '#e3dcc8',bevel=0)
 return T
def rope_seg(a,b):
 T=Thing();T.tube([a,b],.028,'#c9a86a',10);return T.at((0,0,0))
def rope():
 T=Thing();T.tube([(-.5,0,.5),(-.15,0,.15),(.2,0,-.15),(.5,0,-.45)],.035,'#c9a86a',10);return T


S=math.sin;C=math.cos
def clamp01(x):return min(1.,max(0.,x))

def rope_between(a,b,thing):
 a=np.asarray(a,float);b=np.asarray(b,float);d=b-a;L=np.linalg.norm(d)
 return thing.at(tuple((a+b)/2),Rz(math.atan2(d[1],d[0]))@Ry(-math.atan2(d[2],math.hypot(d[0],d[1]))),L)
def rope_unit():
 T=Thing();T.box(0,0,0,1.,.02,.02,'#c9a86a',bevel=0);return T
def leaves():
 T=Thing()
 for i in range(44):
  x=-1.7+(i%11)*.34+.07*math.sin(i*2.7);y=-1.0+(i//11)*.42+.06*math.cos(i*1.9)
  pile=max(0.,1-abs(x-.75)/.85)*max(0.,1-abs(y+.55)/.6);z=.035+.30*pile*pile+.012*(i%3)
  c=('#e8a94e','#d96c2c','#c94f2c','#e8c85a')[i%4]
  T.ball(x,y,z,.078,c,sub=2,sq=(1.45,.62,.42));T.ball(x+.03,y+.01,z+.022,.052,c,sub=2,sq=(1.3,.6,.45))
  T.tube([(x-.10,y,z+.014),(x+.11,y+.015*math.sin(i),z+.014)],.006,'#8a4a1c',5)
 return T
def scooter():
 T=Thing();T.box(0,0,.42,1.15,.34,.30,'#38a8ff',bevel=.06);T.box(-.25,0,.68,.55,.30,.12,'#33405e',bevel=.03)
 T.tube([(.55,0,.45),(.72,0,.95)],.035,'#33405e',8);T.tube([(.72,-.28,.98),(.72,.28,.98)],.03,'#33405e',8)
 T.ball(.62,-.30,.98,.07,'#ffd23a',sub=2);return T
CUTS=[1.21, 2.23, 3.51, 4.86, 5.99, 7.18, 9.12, 10.45, 11.73, 12.98, 14.18, 15.33, 16.67, 17.87, 19.03, 20.84, 22.69, 23.85, 24.97, 26.22, 27.55, 28.58, 29.89, 31.74, 33.55, 35.48, 36.85, 38.16, 39.59, 40.96, 42.17, 43.34, 45.28, 46.59, 47.84, 49.02, 50.15, 52.15, 53.4, 54.59, 56.4, 58.2, 60.24, 61.44, 62.6, 63.88, 65.11, 66.41, 67.44, 68.47, 69.7, 70.92, 72.09, 73.54, 74.93, 76.82, 78.53, 80.26, 81.85, 83.76, 85.72, 86.93, 88.1, 90.11, 91.31, 92.46, 94.25, 95.31, 96.34, 98.33, 100.3, 101.47, 102.59, 103.84, 105.05, 106.37, 107.64, 108.83, 109.97, 111.91, 113.14, 114.32, 115.38, 116.4, 117.65, 118.85, 120.8, 122.04, 123.24, 125.25, 127.02, 129.03, 130.16, 131.38, 132.45, 133.59, 134.61, 135.83, 136.91, 137.96, 139.78, 140.94, 142.07, 143.91, 145.71, 147.58, 149.51, 150.69, 151.83, 153.17, 154.23, 155.47, 156.66, 158.38, 160.21, 161.4, 162.54, 164.56, 165.74, 166.87, 168.09, 169.26, 171.16, 172.41, 173.61, 175.59, 176.91, 178.17, 180.2, 182.06, 183.98, 185.23, 186.31, 187.71, 188.95, 190.25, 191.5, 192.65, 193.76, 195.71, 196.93, 198.12, 200.13, 201.17, 202.18, 203.48, 204.73, 205.78, 206.8, 208.05, 209.26, 211.16, 213.0, 214.12, 215.21, 216.4, 217.54, 219.51, 221.22, 223.09, 224.84, 226.04, 227.2, 229.16, 230.22, 231.24, 232.49, 233.7, 235.64, 237.6, 239.65]
class Kahani(Film):
 cuts=[(f's{i+1:03d}',e) for i,e in enumerate(CUTS)];END=239.65
 def people(s):
  s.rabbit,s.notebook,s.watch,s.bucket,s.carp,s.egg,s.broom,s.gas,s.parcel,s.bread,s.marble,s.cart,s.bench=rabbit(),notebook(),stopwatch(),bucket(),carp(),egg(),broom(),gas(),parcel(),bread(),marble(),cart(),bench()
  s.blanket,s.finger,s.babyhands,s.well,s.plate,s.spoon,s.milk,s.jam,s.ropeu,s.splash,s.leaves,s.scooter,s.wheel=blanket(),finger(),babyhands(),well(),plate(),spoon(),milk(),jam(),rope_unit(),splash(),leaves(),scooter(),pahiya(.23,.07)
  s.pages={n:page(n) for n in range(1,11)}
  base=dict(hair='spiky',hair_col='#0f7a7a',top='jacket',top_col='#ff8a2a',inner='#ffffff',trim='#ffd23a',bottom='jeans',bottom_col='#7a4bd0',shoe_col='#ffffff',badge=True)
  return dict(
   pip0=Toon('pip0',size=.62,hair='bowl',hair_col='#0f7a7a',top='tshirt',top_col='#7fe0ff',bottom='shorts',bottom_col='#ffffff'),
   pip1=Toon('pip1',size=.66,hair='bowl',hair_col='#0f7a7a',top='tshirt',top_col='#ffd23a',bottom='shorts',bottom_col='#2fbf71'),
   pip5=Toon('pip5',size=.74,hair='spiky',hair_col='#0f7a7a',top='tshirt',top_col='#2fbf71',bottom='shorts',bottom_col='#33405e'),
   pip6=Toon('pip6',size=.80,hair='spiky',hair_col='#0f7a7a',top='jersey',top_col='#38a8ff',bottom='jeans',bottom_col='#33405e'),
   pip7=Toon('pip7',size=.86,hair='spiky',hair_col='#0f7a7a',top='sweater',top_col='#7a4bd0',bottom='jeans',bottom_col='#1c1c2e'),
   pip8=Toon('pip8',size=.94,acc=('basta',),**base),
   grandpa=Toon('grandpa',size=1.04,wide=1.08,hair='ganja',hair_col='#c9c4d6',age='boodha',top='kurta',top_col='#0f766e',bottom='pyjama',bottom_col='#f6ead2',beard='badi',glasses='#2a2340'),
   mom=Toon('mom',size=.98,hair='juda',hair_col='#3a1c5e',top='kurti',top_col='#ff5f9e',bottom='salwar',bottom_col='#ffd23a',lash=True),
   zara=Toon('zara',size=.86,hair='ponytail',hair_col='#5a2a6a',top='frock',top_col='#ff5f9e',trim='#ffffff',bottom='skirt',bottom_col='#ffd23a',lash=True,acc=('ribbon',)),
   rocco=Toon('rocco',size=1.04,wide=1.30,hair='fade',hair_col='#14141f',top='jersey',top_col='#d92323',bottom='shorts',bottom_col='#1c1c2e'),
   postman=Toon('postman',size=1.0,hair='side',hair_col='#2a1a3e',top='shirt',top_col='#2f7dc0',bottom='suit',bottom_col='#33405e',hat='cap',hat_col='#ffd23a',acc=('basta',)),
   kid1=Toon('kid1',size=.82,hair='bowl',hair_col='#1c1c2e',top='jersey',top_col='#2fbf71',bottom='shorts',bottom_col='#e5383b'),
   kid2=Toon('kid2',size=.84,hair='choti',hair_col='#7a3f1c',top='tshirt',top_col='#38a8ff',bottom='skirt',bottom_col='#7a4bd0',lash=True))
 def go(s,t,T,W,H,place,e0,e1,l0,l1,fov,actors,props=(),light='din',main=None,roll=0.,focus=None):
  k=E3(t/T);return s.scene(place,(lerp(e0,e1,k),lerp(l0,l1,k),fov,roll),light,actors,props=list(props),W=W,H=H,main=main,focus=focus,ap=.003 if focus else 0)
 def A(s,name,pose,mood,pos,ang=P-.25,**fk):
  return (name,pose,face(mood,blink=blink(s.now),**fk),pos,ang)
 # ===== HOOK: rug right side of ghar, baby (1.55,-.35), grandpa (2.6,-.8), mom at table (-1.4,.9)
 def baby(s,t):
  q=leta(t);q.update(hL=dict(p=(-.26,.14,.72+.15*S(t*5.2)),hand='open'),hR=dict(p=(.26,.14,.72+.15*S(t*5.2+P)),hand='open'),
   fL=dict(p=(-.14,.34,.30+.20*max(0,S(t*5.2+1))),pitch=-.6),fR=dict(p=(.14,.34,.30+.20*max(0,S(t*5.2+1+P))),pitch=-.6));return q
 def s001(s,t,T,W,H): # l001a baby big on blanket, grandpa leaning in from right
  A=[s.A('pip0',s.baby(t),'khush',(1.55,-.35,.16),P-.5),s.A('grandpa',{**khada(t),'lean':.42,'head':(.2,-.4,0)},'khush',(2.62,-.82),P+.35)]
  return s.go(t,T,W,H,'ghar',(1.15,-4.52,1.47),(0.95,-4.22,1.4),(1.75,-0.45,0.98),(1.72,-0.45,0.96),46,A,[s.blanket.at((1.55,-.42,.02),k=1.35)],'ghar_din',focus=2.6)
 def s002(s,t,T,W,H): # l001b finger insert: baby hands grip grandpa finger
  A=[s.A('pip0',s.baby(t+1),'hairan',(1.55,-.35,.16),P-.5)]
  im=s.go(t,T,W,H,'ghar',(1.15,-2.35,.95),(.95,-2.1,.9),(1.72,-.5,.58),(1.70,-.5,.57),42,A,
   [s.blanket.at((1.55,-.42,.02),k=1.35),s.finger.at((2.02,-.72,.60),Rz(-.12),1.25),s.babyhands.at((1.66,-.78,.60),Rx(-.4),1.5)],'ghar_din',focus=1.7)
  return FX.sparkle(im,*s.px((1.66,-.85,.68)),80,.5)
 def s003(s,t,T,W,H): # l002a grandpa holds stopwatch up, baby below
  gp=pakad((-.08,.46,1.18),t,two=False);gp.update(lean=.3,head=(.15,-.3,0),hL=dict(p=(-.32,.30,.78),hand='open',dir=(-.4,.3,.6),z='top'))
  A=[s.A('grandpa',gp,'soch',(2.55,-.75),P+.3),s.A('pip0',s.baby(t),'khush',(1.55,-.35,.16),P-.5)]
  return s.go(t,T,W,H,'ghar',(1.7,-3.5,1.55),(1.5,-3.2,1.5),(2.05,-.55,.95),(2.02,-.55,.97),46,A,
   [s.blanket.at((1.55,-.42,.02),k=1.35),s.watch.at((2.28,-1.12,1.28),Rx(-.18),1.7)],'ghar_din',main='grandpa',focus=2.7)
 def s004(s,t,T,W,H): # l002b stopwatch dial insert, 3.5
  A=[s.A('grandpa',pakad((-.08,.46,1.18),t,two=False),'khush',(2.55,-.75),P+.3)]
  im=s.go(t,T,W,H,'ghar',(2.0,-3.17,1.54),(1.88,-2.92,1.52),(2.3,-1.05,1.46),(2.29,-1.05,1.47),40,A,
   [s.watch.at((2.28,-1.12,1.28),Rx(-.18),2.1)],'ghar_din',focus=1.5)
  return FX.pop(im,*s.px((2.28,-1.25,1.32)),t-.15,300)
 def s005(s,t,T,W,H): # l003a wide: mom at table notices nothing, grandpa secret right
  A=[s.A('mom',chal(t*.8),'normal',(-1.55+.45*t,.95),P/2+P-.2),s.A('grandpa',{**khada(t),'lean':.35,'head':(.25,-.35,0)},'shant',(2.6,-.8),P+.35),
     s.A('pip0',s.baby(t),'khush',(1.55,-.35,.16),P-.5)]
  return s.go(t,T,W,H,'ghar',(-.4,-3.55,1.9),(-.15,-3.4,1.85),(.55,.1,.95),(.6,.1,.95),56,A,[s.blanket.at((1.55,-.42,.02),k=1.35)],'ghar_din')
 def s006(s,t,T,W,H): # l003b grandpa quiet smile close
  A=[s.A('grandpa',{**khada(t),'lean':.3,'head':(.3,-.32,.06)},'shant',(2.6,-.8),P+.3)]
  return s.go(t,T,W,H,'ghar',(2.15,-2.6,1.6),(2.02,-2.35,1.57),(2.58,-.75,1.42),(2.58,-.75,1.43),42,A,[],'ghar_din',main='grandpa',focus=1.9)
 def s007(s,t,T,W,H): # l004 question: baby face close, finger beside
  A=[s.A('pip0',s.baby(t+2),'hairan',(1.55,-.35,.16),P-.45),s.A('grandpa',{**khada(t),'lean':.45,'head':(.2,-.45,0)},'soch',(2.62,-.85),P+.4)]
  return s.go(t,T,W,H,'ghar',(1.05,-2.7,1.05),(.9,-2.45,1.0),(1.68,-.45,.66),(1.66,-.45,.65),44,A,
   [s.blanket.at((1.55,-.42,.02),k=1.35),s.finger.at((2.05,-.75,.62),Rz(-.12),1.2)],'ghar_din',focus=2.0)
 def s008(s,t,T,W,H): # l005a grandpa writes in red notebook
  gp=likho(t);gp.update(lean=.28,head=(.1,-.38,0))
  A=[s.A('grandpa',gp,'soch',(2.55,-.75),P+.25),s.A('pip0',s.baby(t),'khush',(1.55,-.35,.16),P-.5)]
  return s.go(t,T,W,H,'ghar',(1.55,-3.45,1.45),(1.38,-3.18,1.42),(2.05,-.55,.9),(2.03,-.55,.92),46,A,
   [s.blanket.at((1.55,-.42,.02),k=1.35),s.notebook.at((2.32,-1.18,.98),Rz(-.1)@Rx(-.35),1.5)],'ghar_din',focus=2.6)
 def s009(s,t,T,W,H): # l005b notebook page insert
  A=[s.A('grandpa',likho(t),'soch',(2.55,-.75),P+.25)]
  im=s.go(t,T,W,H,'ghar',(2.05,-3.12,1.37),(1.95,-2.9,1.34),(2.33,-1.1,1.18),(2.32,-1.1,1.19),40,A,
   [s.notebook.at((2.32,-1.18,.98),Rz(-.1)@Rx(-.35),2.0)],'ghar_din',focus=1.45)
  return FX.sparkle(im,*s.px((2.32,-1.3,1.05)),90,.55)
 # ===== RABBITS: pip1 sits on blanket (1.55,-.35), grandpa (2.65,-.75) throws from right
 def sit1(s,t,mood_hands=True):
  q=baitha(t,.30);q.update(lean=.2+.06*S(t*2.2),head=(.08*S(t*1.8),-.12,0),
   hR=dict(p=(.34,.42,.55+.12*S(t*3.2)),hand='open',dir=(.4,.5,.6),z='top'),
   hL=dict(p=(-.32,.40,.55+.12*S(t*3.2+P)),hand='open',dir=(-.4,.5,.6),z='top'));return q
 def throwgp(s,t):
  q=khada(t);q.update(lean=.22,head=(.1,-.18,0),
   hR=dict(p=(.30,.44,1.30+.18*S(t*3.4)),hand='open',dir=(.3,.4,.8),z='top'),
   hL=dict(p=(-.28,.34,.92),hand='open',dir=(-.4,.4,.6),z='top'));return q
 def s010(s,t,T,W,H): # l006a six months wide, first rabbit in air
  u=E3(min(1,t/T));rx=2.35+(1.05-2.35)*u;rz=.95+.55*S(u*P)
  A=[s.A('pip1',s.sit1(t),'hairan',(1.55,-.35,.28),P-.35),s.A('grandpa',s.throwgp(t),'khush',(2.65,-.75),P+.3)]
  return s.go(t,T,W,H,'ghar',(0.75,-4.17,1.72),(0.95,-3.97,1.67),(1.95,-0.5,1.05),(1.95,-0.5,1.05),50,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((rx,-.85,rz),Rz(.4*S(t*5)),.8)],'ghar_din')
 def s011(s,t,T,W,H): # l006b rabbit lands left of pip, pip reaches
  u=out(min(1,t/(T*.7)),3);rx=1.35+(1.02-1.35)*u;rz=.75+(.30-.75)*u+.18*S(u*P)
  A=[s.A('pip1',s.sit1(t),'hairan',(1.55,-.35,.28),P-.35),s.A('grandpa',s.throwgp(t+1),'khush',(2.65,-.75),P+.3)]
  return s.go(t,T,W,H,'ghar',(1.0,-4.37,1.52),(1.15,-4.17,1.47),(1.8,-0.5,1.08),(1.78,-0.5,1.06),46,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((rx,-.88,rz),Rz(.3*S(t*4)),.8)],'ghar_din',focus=2.5)
 def s012(s,t,T,W,H): # l007a one rabbit beside, soft reach close
  A=[s.A('pip1',s.sit1(t),'pyaar',(1.55,-.35,.28),P-.4)]
  return s.go(t,T,W,H,'ghar',(.85,-2.75,1.15),(.98,-2.55,1.1),(1.5,-.45,.72),(1.48,-.45,.70),44,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.02,-.88,.30),k=.85)],'ghar_din',main='pip1',focus=2.1)
 def s013(s,t,T,W,H): # l007b grandpa reaction, second rabbit in his hand
  A=[s.A('grandpa',s.throwgp(t),'khush',(2.65,-.75),P+.28),s.A('pip1',s.sit1(t),'khush',(1.55,-.35,.28),P-.35)]
  return s.go(t,T,W,H,'ghar',(2.2,-2.95,1.55),(2.08,-2.72,1.52),(2.45,-.65,1.15),(2.43,-.65,1.16),44,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.02,-.88,.30),k=.85),s.rabbit.at((2.42,-1.18,1.32+.1*S(t*3.4)),k=.75)],'ghar_din',main='grandpa',focus=2.2)
 def s014(s,t,T,W,H): # l008a second rabbit arcs to blanket edge right
  u=E3(min(1,t/T));rx=2.42+(2.08-2.42)*u;rz=1.32+(.30-1.32)*u+.35*S(u*P)
  A=[s.A('pip1',s.sit1(t),'hairan',(1.55,-.35,.28),P-.3),s.A('grandpa',s.throwgp(t),'khush',(2.65,-.75),P+.3)]
  return s.go(t,T,W,H,'ghar',(1.35,-4.02,1.57),(1.5,-3.82,1.52),(2.0,-0.55,1.0),(1.98,-0.55,0.98),48,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.02,-.88,.30),k=.85),s.rabbit.at((rx,-.92,rz),Rz(-.4*S(t*5)),.8)],'ghar_din')
 def s015(s,t,T,W,H): # l008b two rabbits landed, pip between them
  A=[s.A('pip1',s.sit1(t),'khush',(1.55,-.35,.28),P-.35),s.A('grandpa',{**taali(t),'lean':.15},'khush',(2.65,-.75),P+.3)]
  return s.go(t,T,W,H,'ghar',(0.95,-4.47,1.57),(1.1,-4.25,1.52),(1.85,-0.5,1.11),(1.83,-0.5,1.09),48,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.02,-.88,.30),k=.85),s.rabbit.at((2.08,-.92,.30),k=.85)],'ghar_din')
 def s016(s,t,T,W,H): # l009 third rabbit drops by feet, low camera
  u=out(min(1,t/(T*.75)),3);rz=1.15+(.24-1.15)*u
  A=[s.A('pip1',s.sit1(t),'hairan',(1.55,-.35,.28),P-.35),s.A('grandpa',s.throwgp(t+2),'khush',(2.65,-.75),P+.3)]
  return s.go(t,T,W,H,'ghar',(.8,-3.15,.72),(.95,-2.95,.68),(1.75,-.55,.55),(1.73,-.55,.52),48,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.02,-.88,.30),k=.85),s.rabbit.at((2.08,-.92,.30),k=.85),
    s.rabbit.at((1.55,-1.02,rz),Rz(.35*S(t*6)),.8)],'ghar_din')
 def s017(s,t,T,W,H): # l010 third rests near feet, feet insert
  A=[s.A('pip1',s.sit1(t),'shant',(1.55,-.35,.28),P-.35)]
  return s.go(t,T,W,H,'ghar',(.95,-2.6,.78),(1.08,-2.42,.74),(1.55,-.65,.42),(1.55,-.65,.40),44,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.02,-.88,.30),k=.85),s.rabbit.at((2.08,-.92,.30),k=.85),
    s.rabbit.at((1.55,-1.02,.24),k=.85)],'ghar_din',focus=1.9)
 def s018(s,t,T,W,H): # l011a grandpa claps twice beside blanket
  A=[s.A('grandpa',{**taali(t*1.6),'lean':.25,'head':(.12,-.25,0)},'khush',(2.6,-.78),P+.3),s.A('pip1',s.sit1(t),'hairan',(1.55,-.35,.28),P-.35)]
  return s.go(t,T,W,H,'ghar',(1.6,-4.07,1.62),(1.75,-3.87,1.58),(2.05,-0.55,1.1),(2.03,-0.55,1.1),48,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.02,-.88,.30),k=.85),s.rabbit.at((2.08,-.92,.30),k=.85),s.rabbit.at((1.55,-1.02,.24),k=.85)],'ghar_din')
 def s019(s,t,T,W,H): # l011b tap tap hands insert
  A=[s.A('grandpa',{**taali(t*1.6+.4),'lean':.3},'khush',(2.6,-.78),P+.28)]
  im=s.go(t,T,W,H,'ghar',(2.25,-2.6,1.42),(2.15,-2.4,1.4),(2.52,-.85,1.18),(2.51,-.85,1.19),42,A,[],'ghar_din',main='grandpa',focus=1.8)
  return FX.pop(im,*s.px((2.45,-1.15,1.25)),t-.3,260)
 def s020(s,t,T,W,H): # l012a remember taps: pip face, rabbits around
  A=[s.A('pip1',{**s.sit1(t),'head':(.35,-.05,.08)},'soch',(1.55,-.35,.28),P-.3),s.A('grandpa',{**khada(t),'lean':.2},'shant',(2.65,-.75),P+.3)]
  return s.go(t,T,W,H,'ghar',(.9,-2.85,1.22),(1.02,-2.66,1.18),(1.62,-.45,.8),(1.6,-.45,.79),44,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.02,-.88,.30),k=.85),s.rabbit.at((2.08,-.92,.30),k=.85),s.rabbit.at((1.55,-1.02,.24),k=.85)],'ghar_din',main='pip1',focus=2.2)
 def s021(s,t,T,W,H): # l012b grandpa knowing nod close
  A=[s.A('grandpa',{**khada(t),'lean':.28,'head':(.28,-.3+.1*S(t*3),0)},'shant',(2.62,-.78),P+.3)]
  return s.go(t,T,W,H,'ghar',(2.18,-2.55,1.58),(2.06,-2.34,1.55),(2.6,-.75,1.42),(2.6,-.75,1.43),42,A,[],'ghar_din',main='grandpa',focus=1.85)
 def s022(s,t,T,W,H): # l013a age one: two rabbits together in air
  u=E3(min(1,t/T));rz=.95+.4*S(u*P)
  A=[s.A('pip1',s.sit1(t),'hairan',(1.55,-.35,.28),P-.35),s.A('grandpa',s.throwgp(t),'khush',(2.65,-.75),P+.3)]
  return s.go(t,T,W,H,'ghar',(0.7,-4.17,1.77),(0.9,-3.97,1.72),(1.95,-0.5,1.08),(1.95,-0.5,1.06),50,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((2.3-.95*u,-.88,rz),Rz(.3*S(t*5)),.8),s.rabbit.at((2.45-.65*u,-1.0,rz-.12),Rz(-.3*S(t*5)),.8)],'ghar_din')
 def s023(s,t,T,W,H): # l013b both land, pip hands up soft
  u=out(min(1,t/(T*.7)),3);rz=.8+(.30-.8)*u
  A=[s.A('pip1',s.sit1(t),'khush',(1.55,-.35,.28),P-.35),s.A('grandpa',{**taali(t),'lean':.15},'khush',(2.65,-.75),P+.3)]
  return s.go(t,T,W,H,'ghar',(0.0,-4.42,1.99),(0.14,-4.22,1.95),(1.85,-0.5,1.1),(1.83,-0.5,1.08),48,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.08,-.88,rz),k=.85),s.rabbit.at((2.02,-.95,rz),k=.85)],'ghar_din')
 def s024(s,t,T,W,H): # l014 fast left rabbit, whip feel roll
  u=E3(min(1,t/(T*.8)));rx=2.4+(1.0-2.4)*u;rz=1.0+(.30-1.0)*u+.3*S(u*P)
  A=[s.A('pip1',s.sit1(t),'hairan',(1.55,-.35,.28),P-.45),s.A('grandpa',s.throwgp(t+1),'khush',(2.65,-.75),P+.3)]
  return s.go(t,T,W,H,'ghar',(1.8,-4.2,1.7),(2.0,-4.02,1.66),(1.8,-0.52,0.9),(1.78,-0.52,0.88),48,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((rx,-.9,rz),Rz(.5*S(t*7)),.8),s.rabbit.at((2.02,-.95,.30),k=.85)],'ghar_din',roll=.04)
 def s025(s,t,T,W,H): # l015 low right rabbit, low camera other side
  u=E3(min(1,t/(T*.85)));rx=2.45+(2.1-2.45)*u;rz=.75+(.28-.75)*u+.15*S(u*P)
  A=[s.A('pip1',s.sit1(t),'hairan',(1.55,-.35,.28),P-.25),s.A('grandpa',s.throwgp(t+2),'khush',(2.65,-.75),P+.3)]
  return s.go(t,T,W,H,'ghar',(2.9,-3.25,.8),(2.72,-3.05,.76),(2.0,-.55,.58),(1.98,-.55,.56),48,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.0,-.9,.30),k=.85),s.rabbit.at((rx,-.98,rz),Rz(-.4*S(t*6)),.8)],'ghar_din')
 def s026(s,t,T,W,H): # l016 both close, no looking away: pip eyes locked
  A=[s.A('pip1',{**s.sit1(t),'head':(0,-.18,0)},'soch',(1.55,-.35,.28),P-.35,look=(0,.45))]
  return s.go(t,T,W,H,'ghar',(.92,-2.7,1.18),(1.04,-2.52,1.14),(1.55,-.48,.74),(1.54,-.48,.72),44,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.rabbit.at((1.0,-.9,.30),k=.85),s.rabbit.at((2.1,-.98,.28),k=.85)],'ghar_din',main='pip1',focus=2.1)
 def s027(s,t,T,W,H): # l017a tiny hands soft insert
  q=s.sit1(t);q.update(hL=dict(p=(-.24,.40,.62),hand='open',dir=(-.3,.4,.5),z='top'),hR=dict(p=(.24,.40,.62),hand='open',dir=(.3,.4,.5),z='top'),head=(0,-.35,0))
  A=[s.A('pip1',q,'shant',(1.55,-.35,.28),P-.3,look=(0,.65))]
  return s.go(t,T,W,H,'ghar',(1.15,-3.17,1.24),(1.26,-3.0,1.21),(1.55,-0.55,0.92),(1.55,-0.55,0.91),42,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.egg.at((1.22,-.95,.55),k=1.0),s.egg.at((1.88,-.95,.55),k=1.0)],'ghar_din',focus=1.9)
 def s028(s,t,T,W,H): # l017b eggs rest in soft hands, grandpa watches
  A=[s.A('pip1',s.sit1(t),'shant',(1.55,-.35,.28),P-.35),s.A('grandpa',{**khada(t),'lean':.3,'head':(.2,-.35,0)},'pyaar',(2.62,-.78),P+.32)]
  return s.go(t,T,W,H,'ghar',(1.15,-3.92,1.47),(1.28,-3.72,1.43),(1.95,-0.52,1.0),(1.93,-0.52,0.99),48,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.egg.at((1.22,-.95,.55),k=1.0),s.egg.at((1.88,-.95,.55),k=1.0)],'ghar_din')
 def s029(s,t,T,W,H): # l018a grandpa whispers egg hands, OTS pip
  gp=bol(t);gp.update(lean=.45,head=(.3,-.3,0))
  A=[s.A('pip1',s.sit1(t),'hairan',(1.55,-.35,.28),P-.3),s.A('grandpa',gp,'pyaar',(2.55,-.85),P+.45)]
  return s.go(t,T,W,H,'ghar',(1.35,-3.77,1.47),(1.48,-3.6,1.44),(2.05,-0.6,1.15),(2.03,-0.6,1.16),46,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.egg.at((1.22,-.95,.55),k=1.0),s.egg.at((1.88,-.95,.55),k=1.0)],'ghar_din',focus=2.5)
 def s030(s,t,T,W,H): # l018b grandpa face whisper close
  gp=bol(t+1);gp.update(lean=.4,head=(.32,-.28,.05))
  A=[s.A('grandpa',gp,'pyaar',(2.55,-.85),P+.4)]
  return s.go(t,T,W,H,'ghar',(2.05,-2.5,1.52),(1.95,-2.32,1.5),(2.52,-.8,1.36),(2.52,-.8,1.37),42,A,[],'ghar_din',main='grandpa',focus=1.75)
 def s031(s,t,T,W,H): # l019a can soft hands be strong: pip hands + eggs
  q=s.sit1(t);q.update(head=(0,-.3,0))
  A=[s.A('pip1',q,'soch',(1.55,-.35,.28),P-.35,look=(0,.6))]
  return s.go(t,T,W,H,'ghar',(.98,-2.65,1.15),(1.1,-2.48,1.12),(1.55,-.5,.72),(1.55,-.5,.71),44,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.egg.at((1.22,-.95,.55),k=1.05),s.egg.at((1.88,-.95,.55),k=1.05)],'ghar_din',main='pip1',focus=2.0)
 def s032(s,t,T,W,H): # l019b grandpa knows, smile
  A=[s.A('grandpa',{**haath_baandh(t),'lean':.18,'head':(.25,-.25,.05)},'ghamand',(2.6,-.8),P+.3),s.A('pip1',s.sit1(t),'soch',(1.55,-.35,.28),P-.35)]
  return s.go(t,T,W,H,'ghar',(1.7,-3.97,1.62),(1.85,-3.78,1.58),(2.1,-0.58,1.15),(2.08,-0.58,1.15),48,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4)],'ghar_din')
 def s033(s,t,T,W,H): # l020 secret kept: notebook behind back, mom passes
  A=[s.A('grandpa',{**khada(t),'lean':.15,'head':(.3,-.2,0)},'shant',(2.62,-.8),P+.35),
     s.A('mom',chal(t*.85),'normal',(-.6+1.1*t,.55),P/2+P-.15),s.A('pip1',s.sit1(t),'khush',(1.55,-.35,.28),P-.35)]
  return s.go(t,T,W,H,'ghar',(.35,-3.55,1.75),(.55,-3.38,1.7),(1.35,-.25,.9),(1.4,-.25,.9),54,A,
   [s.blanket.at((1.55,-.42,.02),k=1.4),s.notebook.at((2.95,-.55,.85),Rz(.3),1.25)],'ghar_din')
 # ===== WELL padosi: well (.6,.9), pip (-1.15,-.75), grandpa (2.2,-.3), bucket (.6,.05,bz)
 def pull(s,t):
  p=S(t*2.6);return dict(hip=(.02*S(t*2.6),-.08-.07*p,-.15-.04*abs(p)),lean=-.34-.16*p,head=(.05*S(t*2.6),-.08,.04*S(t*1.9)),
   hL=dict(p=(-.05,.50+.13*p,.92+.07*p),hand='fist',dir=(0,1,.2),z='top'),
   hR=dict(p=(.08,.38+.13*S(t*2.6+P),.90+.07*S(t*2.6+P)),hand='fist',dir=(0,1,.2),z='top'),
   fL=dict(p=(-.15,.38,0),pitch=-.4),fR=dict(p=(.15,-.12,0),pitch=.25),squash=1+.02*p)
 def wellprops(s,bz,t,carp=False,kg=0):
  pr=[s.well.at((.6,.9,0),k=1.05),s.bucket.at((.6+.03*S(t*3.2),.05,bz),Rz(.05*S(t*3.2)),1.1),
      rope_between((.6,.05,bz+.92),(-.88,-1.08,.88),s.ropeu),rope_between((.6,.05,bz+.92),(.6,.9,2.12),s.ropeu)]
  if carp:
   cu=min(1,t/1.4);pr.append(s.carp.at((.6-.25*cu,-.12,bz+.62+.55*S(cu*P)),Rz(.5+1.5*cu),.8))
   pr.append(s.splash.at((.6,.05,bz+.55),k=.8+.7*S(cu*P)))
  if kg:pr.append(kgmeter(kg).at((1.35,-.55,.05),k=1.15))
  return pr
 def s034(s,t,T,W,H): # l021a age five wide garden establish
  A=[s.A('pip5',chal(t*1.1),'khush',(-2.6+1.2*t,-.85),P/2+P-.25),s.A('grandpa',{**khada(t),'lean':.15},'khush',(2.2,-.3),P+.3)]
  return s.go(t,T,W,H,'padosi',(-3.6,-6.2,2.4),(-2.9,-5.8,2.25),(-.2,.3,1.0),(0,.3,1.02),56,A,s.wellprops(-.15,t),'din')
 def s035(s,t,T,W,H): # l021b chores hide training: pip takes rope
  A=[s.A('pip5',s.pull(t),'soch',(-1.15,-.75),P-.55),s.A('grandpa',{**ishara((-.4,.3,.5),'L',t),'lean':.2},'khush',(2.2,-.3),P+.3)]
  return s.go(t,T,W,H,'padosi',(-2.5,-4.6,1.6),(-2.25,-4.35,1.55),(-.25,-.2,.95),(-.2,-.2,.96),50,A,s.wellprops(-.15,t),'din')
 def s036(s,t,T,W,H): # l022a grandpa lowers empty bucket
  bz=.75-.85*E3(min(1,t/T))
  gp=pakad((.1,.48,1.05),t);gp.update(lean=.3,head=(.15,-.3,0))
  A=[s.A('grandpa',gp,'soch',(2.2,-.3),P+.35),s.A('pip5',{**khada(t),'head':(.35,-.15,0)},'hairan',(-1.15,-.75),P-.5)]
  return s.go(t,T,W,H,'padosi',(.2,-5.2,1.9),(.45,-4.9,1.85),(.55,.25,1.05),(.55,.25,1.0),52,A,s.wellprops(bz,t),'din')
 def s037(s,t,T,W,H): # l022b bucket sinks into well top view
  bz=-.1-.25*E3(min(1,t/T))
  A=[s.A('pip5',{**khada(t),'head':(.3,-.35,0)},'hairan',(-1.15,-.75),P-.5)]
  return s.go(t,T,W,H,'padosi',(-.5,-3.6,3.1),(-.3,-3.4,3.0),(.5,.45,.75),(.52,.45,.72),50,A,s.wellprops(bz,t),'din')
 def s038(s,t,T,W,H): # l023 you pull rope, body lean med
  bz=-.3+.45*E3(min(1,t/T))
  A=[s.A('pip5',s.pull(t),'thaka',(-1.15,-.75),P-.55),s.A('grandpa',{**taali(t),'lean':.18},'khush',(2.2,-.3),P+.3)]
  return s.go(t,T,W,H,'padosi',(-2.9,-4.4,1.45),(-2.65,-4.18,1.42),(-.35,-.25,.9),(-.3,-.25,.92),50,A,s.wellprops(bz,t),'din',roll=.03)
 def s039(s,t,T,W,H): # l024a bucket climbs, rope hands insert
  bz=.15+.35*E3(min(1,t/T))
  A=[s.A('pip5',s.pull(t+1),'thaka',(-1.15,-.75),P-.55)]
  return s.go(t,T,W,H,'padosi',(-2.15,-3.1,1.25),(-1.98,-2.92,1.22),(-.75,-.8,.88),(-.72,-.8,.9),44,A,s.wellprops(bz,t),'din',focus=1.9)
 def s040(s,t,T,W,H): # l024b heavy cold water sloshing bucket close
  bz=.5+.3*E3(min(1,t/T))
  A=[s.A('pip5',s.pull(t),'hairan',(-1.15,-.75),P-.55),s.A('grandpa',{**khada(t),'lean':.25},'khush',(2.2,-.3),P+.3)]
  return s.go(t,T,W,H,'padosi',(-.6,-3.5,1.55),(-.4,-3.3,1.52),(.35,.05,1.05),(.38,.05,1.08),46,A,s.wellprops(bz,t),'din',focus=3.2)
 def s041(s,t,T,W,H): # l025 strawberries on water insert
  A=[s.A('grandpa',{**ishara((-.4,.3,.4),'L',t),'lean':.3,'head':(.2,-.3,0)},'hairan',(2.2,-.3),P+.35)]
  im=s.go(t,T,W,H,'padosi',(-.25,-2.9,1.75),(-.08,-2.72,1.72),(.55,.02,1.28),(.56,.02,1.3),42,A,s.wellprops(.8,t),'din',focus=2.9)
  return FX.sparkle(im,*s.px((.6,-.15,1.42)),100,.6)
 def s042(s,t,T,W,H): # l026 carp splashes up
  A=[s.A('pip5',chaunk(t),'hairan',(-1.15,-.75),P-.5),s.A('grandpa',chaunk(t+1),'hairan',(2.2,-.3),P+.3)]
  im=s.go(t,T,W,H,'padosi',(-1.4,-4.5,1.6),(-1.18,-4.28,1.56),(.25,0,1.1),(.28,0,1.14),50,A,s.wellprops(.85,t,carp=True),'din')
  return FX.pop(im,*s.px((.5,-.25,1.75)),t-.35,340)
 def s043(s,t,T,W,H): # l027 five kilos still smiling, kg meter in picture
  A=[s.A('pip5',{**s.pull(t),'head':(.15,.05,0)},'khush',(-1.15,-.75),P-.5),s.A('grandpa',{**taali(t),'lean':.2},'khush',(2.2,-.3),P+.3)]
  return s.go(t,T,W,H,'padosi',(-2.7,-4.7,1.55),(-2.45,-4.48,1.52),(-.15,-.2,.95),(-.1,-.2,.97),50,A,s.wellprops(.85,t,kg=5),'din')
 def s044(s,t,T,W,H): # l028a grandpa taps well stones twice
  tap=max(0,S(t*5))**3;gp=khada(t);gp.update(lean=.3+.1*tap,head=(.15,-.35,0),
   hR=dict(p=(.32,.52,.66+.34*tap),hand='point',dir=(-.4,.4,-1),z='top'),hL=dict(p=(-.28,.26,.85),hand='open',dir=(-.4,.3,.8),z='top'))
  A=[s.A('grandpa',gp,'khush',(1.85,-.55),P+.4),s.A('pip5',s.pull(t),'hairan',(-1.15,-.75),P-.55)]
  return s.go(t,T,W,H,'padosi',(.6,-4.8,1.6),(.82,-4.58,1.56),(.7,-.1,.95),(.72,-.1,.96),50,A,s.wellprops(.85,t,kg=5),'din')
 def s045(s,t,T,W,H): # l028b tap tap hand on stone insert
  tap=max(0,S(t*5+.6))**3;gp=khada(t);gp.update(lean=.38,head=(.15,-.4,0),
   hR=dict(p=(.32,.52,.64+.36*tap),hand='point',dir=(-.4,.4,-1),z='top'))
  A=[s.A('grandpa',gp,'khush',(1.85,-.55),P+.4)]
  im=s.go(t,T,W,H,'padosi',(1.15,-3.82,1.42),(1.3,-3.64,1.39),(1.55,-0.35,1.05),(1.56,-0.35,1.06),44,A,s.wellprops(.85,t,kg=5),'din',focus=2.7)
  return FX.pop(im,*s.px((1.5,-.7,.95)),t-.3,240)
 def s046(s,t,T,W,H): # l029a subscriber adds kilo: grandpa to camera
  gp=bol(t);gp.update(lean=.25,head=(.05,-.1,0),hR=dict(p=(.34,.42,1.25),hand='point',dir=(.3,.5,.6),z='top'))
  A=[s.A('grandpa',gp,'khush',(2.2,-.3),P+.15),s.A('pip5',s.pull(t),'hairan',(-1.15,-.75),P-.55)]
  return s.go(t,T,W,H,'padosi',(.9,-4.9,1.65),(1.12,-4.68,1.62),(.75,-.15,1.05),(.78,-.15,1.07),50,A,s.wellprops(.85,t,kg=5),'din')
 def s047(s,t,T,W,H): # l029b kg meter grows 5 to 6 in picture
  A=[s.A('pip5',s.pull(t+1),'hairan',(-1.15,-.75),P-.55)]
  im=s.go(t,T,W,H,'padosi',(-.2,-3.6,1.35),(0,-3.42,1.32),(.75,-.35,.8),(.77,-.35,.82),46,A,s.wellprops(.85,t,kg=6),'din',focus=3.1)
  return FX.pop(im,*s.px((1.35,-.75,.75)),t-.25,300)
 def s048(s,t,T,W,H): # l030a subscribers heavier? pip face
  A=[s.A('pip5',{**s.pull(t),'head':(.3,.08,.06)},'hairan',(-1.15,-.75),P-.45)]
  return s.go(t,T,W,H,'padosi',(-2.2,-3.15,1.42),(-2.05,-2.98,1.4),(-1.12,-.72,1.22),(-1.12,-.72,1.23),44,A,s.wellprops(.85,t,kg=6),'din',main='pip5',focus=2.0)
 def s049(s,t,T,W,H): # l030b grandpa wink nod
  A=[s.A('grandpa',{**khada(t),'lean':.28,'head':(.3,-.25+.09*S(t*3.2),.05)},'ghamand',(2.2,-.3),P+.28)]
  return s.go(t,T,W,H,'padosi',(1.65,-3.05,1.62),(1.8,-2.88,1.6),(2.18,-.28,1.45),(2.18,-.28,1.46),44,A,s.wellprops(.85,t,kg=6),'din',main='grandpa',focus=2.6)
 def s050(s,t,T,W,H): # l031a tap subscribe: grandpa points, bucket dips heavier
  bz=.85-.18*E3(min(1,t/T))
  gp=ishara((.2,.4,.7),'R',t);gp.update(lean=.25)
  A=[s.A('grandpa',gp,'khush',(2.2,-.3),P+.1),s.A('pip5',s.pull(t),'thaka',(-1.15,-.75),P-.55)]
  return s.go(t,T,W,H,'padosi',(-.9,-5.4,1.8),(-.65,-5.18,1.76),(.4,-.1,1.02),(.43,-.1,1.03),52,A,s.wellprops(bz,t,kg=7),'din')
 def s051(s,t,T,W,H): # l031b pip lifts even more, low hero
  bz=.67+.25*E3(min(1,t/T))
  A=[s.A('pip5',s.pull(t),'thaka',(-1.15,-.75),P-.55),s.A('grandpa',{**taali(t),'lean':.2},'khush',(2.2,-.3),P+.3)]
  return s.go(t,T,W,H,'padosi',(-2.6,-4.2,.55),(-2.38,-4.0,.62),(-.3,-.2,1.05),(-.26,-.2,1.1),50,A,s.wellprops(bz,t,kg=7),'din',roll=-.04)
 def s052(s,t,T,W,H): # l032a each kilo harder: rope strain insert
  A=[s.A('pip5',s.pull(t+2),'dard',(-1.15,-.75),P-.55)]
  return s.go(t,T,W,H,'padosi',(-2.05,-3.0,1.2),(-1.9,-2.84,1.18),(-.82,-.85,.9),(-.8,-.85,.92),44,A,s.wellprops(.92,t,kg=7),'din',focus=1.8,roll=.03*S(t*7))
 def s053(s,t,T,W,H): # l032b bucket full height, both proud wide
  A=[s.A('pip5',{**s.pull(t),'head':(.15,.06,0)},'khush',(-1.15,-.75),P-.5),s.A('grandpa',{**kamar(t),'lean':.12},'ghamand',(2.2,-.3),P+.28)]
  return s.go(t,T,W,H,'padosi',(-1.8,-6.0,2.2),(-1.5,-5.7,2.1),(.35,0,1.05),(.38,0,1.07),54,A,s.wellprops(.95,t,kg=7),'din')
 # ===== BREAKFAST ghar table (-1.4,.1) top .62: pip (-2.55,-.2) right-facing, grandpa (-.25,-.2) left-facing
 def catch6(s,t):
  q=pakad((.28,.42,.88),t);q.update(lean=.24+.05*S(t*2.6),head=(.25,-.15,.04*S(t*1.7)));return q
 def s054(s,t,T,W,H): # l033a breakfast training ground wide
  A=[s.A('pip6',chal(t*1.05),'khush',(-3.3+.8*t,-.55),P/2+P-.25),s.A('grandpa',{**khada(t),'lean':.15},'khush',(-.25,-.2),P/2+.35),
     s.A('mom',chal(t*.8),'normal',(1.9-.5*t,1.15),P/2-.2)]
  return s.go(t,T,W,H,'ghar',(-1.5,-3.55,1.95),(-1.35,-3.4,1.88),(-1.25,.15,.95),(-1.22,.15,.95),54,A,
   [s.plate.at((-.62,-.15,.68),k=.85),s.milk.at((-1.15,-.28,.62),k=.8)],'ghar_din')
 def s055(s,t,T,W,H): # l033b grandpa secret smile over table
  A=[s.A('grandpa',{**bol(t),'lean':.3,'head':(-.3,-.25,0)},'ghamand',(-.25,-.2),P/2+.3),s.A('pip6',{**khada(t),'head':(-.35,-.1,0)},'soch',(-2.55,-.2),P/2+P-.3)]
  return s.go(t,T,W,H,'ghar',(-1.15,-3.3,1.5),(-1.02,-3.12,1.47),(-1.35,-.05,1.0),(-1.33,-.05,1.01),48,A,
   [s.plate.at((-.62,-.15,.68),k=.85)],'ghar_din')
 def s056(s,t,T,W,H): # l034 plate sends across table
  u=E3(min(1,t/T));px=-.62-1.45*u;pz=.68+.16*S(u*P)
  gp=pakad((.3,.44,.88),t);gp.update(lean=.35,head=(-.35,-.2,0))
  A=[s.A('grandpa',gp,'khush',(-.25,-.2),P/2+.3),s.A('pip6',s.catch6(t),'hairan',(-2.55,-.2),P/2+P-.3)]
  return s.go(t,T,W,H,'ghar',(-0.5,-3.8,1.72),(-0.37,-3.63,1.7),(-1.4,-.1,.92),(-1.42,-.1,.93),50,A,
   [s.plate.at((px,-.18,pz),Rx(.12*S(t*5)),.85),s.milk.at((-1.15,-.32,.62),k=.8)],'ghar_din')
 def s057(s,t,T,W,H): # l035 plate lands in hands close
  u=out(min(1,t/(T*.65)),3);px=-2.07-.18*u;pz=.84-.06*u
  A=[s.A('pip6',s.catch6(t),'hairan',(-2.55,-.2),P/2+P-.3)]
  im=s.go(t,T,W,H,'ghar',(-2.15,-2.55,1.28),(-2.28,-2.4,1.25),(-2.42,-.18,.95),(-2.44,-.18,.95),44,A,
   [s.plate.at((px,-.2,pz),k=.9)],'ghar_din',main='pip6',focus=2.2)
  return FX.pop(im,*s.px((-2.25,-.4,.92)),t-.45,260)
 def s058(s,t,T,W,H): # l036 spoon lands beside plate
  u=out(min(1,t/(T*.7)),3);sx=-1.5-.62*u;sz=.95-.27*u+.25*S(u*P)
  A=[s.A('pip6',s.catch6(t),'hairan',(-2.55,-.2),P/2+P-.3),s.A('grandpa',{**taali(t),'lean':.25},'khush',(-.25,-.2),P/2+.3)]
  return s.go(t,T,W,H,'ghar',(-1.7,-3.92,1.5),(-1.85,-3.76,1.47),(-1.95,-0.15,1.08),(-1.97,-0.15,1.08),48,A,
   [s.plate.at((-2.25,-.2,.78),k=.9),s.spoon.at((sx,-.42,sz),Rx(.9*S(t*4)),.75)],'ghar_din')
 def s059(s,t,T,W,H): # l037 milk glass tips toward pip
  u=E3(min(1,t/T));mx=-1.15-.85*u
  A=[s.A('pip6',{**s.catch6(t),'head':(.3,-.2,0)},'dara',(-2.55,-.2),P/2+P-.3),s.A('grandpa',{**khada(t),'lean':.3,'head':(-.35,-.25,0)},'soch',(-.25,-.2),P/2+.3)]
  return s.go(t,T,W,H,'ghar',(-1.55,-3.97,1.52),(-1.68,-3.8,1.49),(-1.85,-0.15,1.1),(-1.87,-0.15,1.11),48,A,
   [s.plate.at((-2.25,-.2,.78),k=.9),s.milk.at((mx,-.3,.62),Rz(.16*S(u*P)),.85)],'ghar_din',roll=.03)
 def s060(s,t,T,W,H): # l038 steady glass no drop, hands insert
  q=pakad((.3,.44,.86),t);q.update(lean=.3,head=(.3,-.3,0))
  A=[s.A('pip6',q,'soch',(-2.55,-.2),P/2+P-.3,look=(.5,.55))]
  im=s.go(t,T,W,H,'ghar',(-2.05,-2.5,1.22),(-2.18,-2.36,1.2),(-2.38,-.2,.9),(-2.4,-.2,.9),44,A,
   [s.milk.at((-2.02,-.3,.62),k=.9),s.plate.at((-2.25,-.05,.78),k=.85)],'ghar_din',main='pip6',focus=2.1)
  return FX.sparkle(im,*s.px((-2.02,-.5,1.12)),80,.55)
 def s061(s,t,T,W,H): # l039 three eggs roll across
  A=[s.A('grandpa',{**pakad((.3,.44,.88),t),'lean':.35,'head':(-.35,-.25,0)},'khush',(-.25,-.2),P/2+.3),
     s.A('pip6',s.catch6(t),'hairan',(-2.55,-.2),P/2+P-.3)]
  pr=[s.plate.at((-2.25,-.05,.78),k=.85),s.milk.at((-2.02,-.38,.62),k=.85)]
  for i in range(3):
   u=E3(min(1,max(0,t/T-i*.14)));pr.append(s.egg.at((-.6-1.55*u,-.02-i*.14,.70),Rx(t*5+i),1.0))
  return s.go(t,T,W,H,'ghar',(-1.4,-3.5,1.45),(-1.52,-3.32,1.42),(-1.42,-.12,.9),(-1.44,-.12,.91),50,A,pr,'ghar_din')
 def s062(s,t,T,W,H): # l040a stop every egg soft fingers
  A=[s.A('pip6',s.catch6(t),'soch',(-2.55,-.2),P/2+P-.3,look=(.45,.5))]
  return s.go(t,T,W,H,'ghar',(-2.0,-2.65,1.25),(-2.14,-2.5,1.22),(-2.4,-.18,.9),(-2.42,-.18,.9),44,A,
   [s.egg.at((-2.18,-.02,.70),k=1.05),s.egg.at((-2.3,-.18,.70),k=1.05),s.egg.at((-2.14,-.34,.70),k=1.05),
    s.plate.at((-2.3,.08,.78),k=.8)],'ghar_din',main='pip6',focus=2.2)
 def s063(s,t,T,W,H): # l040b grandpa proud reaction
  A=[s.A('grandpa',{**taali(t*1.3),'lean':.28,'head':(-.35,-.2,0)},'khush',(-.25,-.2),P/2+.3),s.A('pip6',s.catch6(t),'khush',(-2.55,-.2),P/2+P-.3)]
  return s.go(t,T,W,H,'ghar',(-0.75,-3.67,1.62),(-0.88,-3.52,1.59),(-1.15,-0.1,1.22),(-1.17,-0.1,1.23),46,A,
   [s.egg.at((-2.18,-.02,.70),k=1.0),s.egg.at((-2.3,-.18,.70),k=1.0),s.egg.at((-2.14,-.34,.70),k=1.0)],'ghar_din')
 def s064(s,t,T,W,H): # l041 not one shell cracks, eggs insert
  A=[s.A('pip6',{**s.catch6(t),'head':(.3,-.32,0)},'shant',(-2.55,-.2),P/2+P-.3,look=(.5,.65))]
  im=s.go(t,T,W,H,'ghar',(-1.95,-2.97,1.24),(-2.08,-2.84,1.22),(-2.28,-0.18,0.98),(-2.3,-0.18,0.98),42,A,
   [s.egg.at((-2.18,-.02,.70),k=1.15),s.egg.at((-2.32,-.18,.70),k=1.15),s.egg.at((-2.14,-.34,.70),k=1.15)],'ghar_din',focus=2.0)
  return FX.sparkle(im,*s.px((-2.25,-.45,.85)),90,.6)
 def s065(s,t,T,W,H): # l042a egg hands grandpa says nodding
  gp=bol(t);gp.update(lean=.32,head=(-.35,-.2+.09*S(t*3.4),0))
  A=[s.A('grandpa',gp,'pyaar',(-.25,-.2),P/2+.3),s.A('pip6',s.catch6(t),'khush',(-2.55,-.2),P/2+P-.3)]
  return s.go(t,T,W,H,'ghar',(-0.8,-3.72,1.64),(-0.93,-3.57,1.61),(-1.18,-0.1,1.23),(-1.2,-0.1,1.24),46,A,
   [s.plate.at((-2.25,-.05,.78),k=.85)],'ghar_din')
 def s066(s,t,T,W,H): # l042b pip soft hands smile close
  A=[s.A('pip6',{**s.catch6(t),'head':(-.15,-.12,.05)},'khush',(-2.55,-.2),P/2+P-.35)]
  return s.go(t,T,W,H,'ghar',(-2.9,-2.35,1.32),(-3.0,-2.2,1.3),(-2.52,-.18,1.12),(-2.52,-.18,1.13),42,A,
   [s.egg.at((-2.2,-.3,.72),k=1.0)],'ghar_din',main='pip6',focus=2.0)
 def s067(s,t,T,W,H): # l043 jam lands on grandpa nose
  u=out(min(1,t/(T*.6)),3);jx=-1.6+.95*u;jz=1.25+.22*S(u*P)
  A=[s.A('grandpa',chaunk(t),'hairan',(-.25,-.2),P/2+.3),s.A('pip6',chaunk(t+1),'hairan',(-2.55,-.2),P/2+P-.3)]
  im=s.go(t,T,W,H,'ghar',(-1.35,-3.4,1.48),(-1.48,-3.24,1.45),(-1.35,-.12,1.05),(-1.37,-.12,1.06),48,A,
   [s.jam.at((jx,-.52,jz),k=1.25),s.plate.at((-2.25,-.05,.78),k=.85)],'ghar_din')
  return FX.pop(im,*s.px((-.62,-.7,1.45)),t-.55,280)
 def s068(s,t,T,W,H): # l044a tastes jam serious face close
  gp=khada(t);gp.update(lean=.25,head=(-.3,-.15,0),hR=dict(p=(.26,.34,1.28),hand='point',dir=(.2,.3,.5),z='top'))
  A=[s.A('grandpa',gp,'bore',(-.25,-.2),P/2+.3)]
  return s.go(t,T,W,H,'ghar',(-.72,-2.45,1.5),(-.84,-2.32,1.48),(-.32,-.2,1.32),(-.33,-.2,1.33),42,A,
   [s.jam.at((-.62,-.52,1.47),k=1.3)],'ghar_din',main='grandpa',focus=2.1)
 def s069(s,t,T,W,H): # l044b pip holds laugh
  A=[s.A('pip6',{**khada(t),'lean':.2,'head':(.3,-.1,.08)},'sharm',(-2.55,-.2),P/2+P-.3),s.A('grandpa',khada(t),'bore',(-.25,-.2),P/2+.3)]
  return s.go(t,T,W,H,'ghar',(-2.35,-3.0,1.38),(-2.48,-2.86,1.35),(-2.15,-.15,1.02),(-2.17,-.15,1.03),46,A,
   [s.jam.at((-.62,-.52,1.47),k=1.25)],'ghar_din')
 def s070(s,t,T,W,H): # l045 laugh pancakes shaking
  A=[s.A('pip6',{**khushi(t*1.4),'lean':.25},'hasna',(-2.55,-.2),P/2+P-.3),s.A('grandpa',{**khada(t),'lean':.22,'head':(-.3,-.12,0)},'hasna',(-.25,-.2),P/2+.3)]
  return s.go(t,T,W,H,'ghar',(-1.45,-3.5,1.5),(-1.58,-3.34,1.47),(-1.4,-.12,1.0),(-1.42,-.12,1.02),50,A,
   [s.plate.at((-2.25,-.05,.78+.03*abs(S(t*9))),Rx(.06*S(t*9)),.9),s.jam.at((-.62,-.52,1.47),k=1.25)],'ghar_din',roll=.035*S(t*6))
 def s071(s,t,T,W,H): # l046 strong gentle same hands, both smile med
  A=[s.A('pip6',s.catch6(t),'khush',(-2.55,-.2),P/2+P-.3),s.A('grandpa',{**bol(t),'lean':.28,'head':(-.35,-.18,0)},'pyaar',(-.25,-.2),P/2+.3)]
  return s.go(t,T,W,H,'ghar',(-0.45,-3.9,1.85),(-0.57,-3.75,1.82),(-1.4,-.12,1.02),(-1.42,-.12,1.03),50,A,
   [s.egg.at((-2.2,-.3,.72),k=1.0),s.plate.at((-2.25,-.02,.78),k=.85)],'ghar_din')
 # ===== LEAVES+GAS padosi left garden, grandpa chess chair (1.12,.6)
 def sweep(s,t):
  p=S(t*2.9);q=chal(t*1.05,.75);q.update(lean=.36+.08*p,head=(.05*S(t*2),-.28,.07*p),
   hL=dict(p=(-.22,.44,.80+.1*p),hand='fist',dir=(.3,.4,-.6),z='top'),
   hR=dict(p=(.24,.32,.62-.1*p),hand='fist',dir=(-.3,.4,-.6),z='top'));return q
 def s072(s,t,T,W,H): # l047a leaves cover yard wide
  A=[s.A('pip7',chal(t*1.05),'normal',(-4.4+1.0*t,-1.1),P/2+P-.25),s.A('grandpa',baitha(t,.62),'shant',(1.12,.6),P/2)]
  return s.go(t,T,W,H,'padosi',(-3.4,-6.4,2.5),(-2.8,-6.0,2.35),(-1.4,-.3,.85),(-1.2,-.3,.87),56,A,
   [s.leaves.at((-2.2,-1.15,0),k=1.5),s.broom.at((-3.55,-1.55,.02),Rz(.25),1.15)],'din')
 def s073(s,t,T,W,H): # l047b pip picks broom
  q=uthao(.35,t);q.update(lean=.4,head=(.1,-.35,0))
  A=[s.A('pip7',q,'soch',(-3.35,-1.05),P-.4),s.A('grandpa',baitha(t,.62),'shant',(1.12,.6),P/2)]
  return s.go(t,T,W,H,'padosi',(-4.3,-4.3,1.45),(-4.05,-4.08,1.42),(-3.2,-.95,.85),(-3.18,-.95,.87),48,A,
   [s.leaves.at((-2.2,-1.15,0),k=1.5),s.broom.at((-3.0,-1.5,.05+.25*E3(min(1,t/T))),Rz(.3-.15*t/T),1.15)],'din')
 def s074(s,t,T,W,H): # l048a broom feels heavier, strain face
  A=[s.A('pip7',{**s.sweep(t),'head':(.15,-.3,.06)},'thaka',(-3.1,-1.0),P-.45)]
  return s.go(t,T,W,H,'padosi',(-4.0,-3.6,1.4),(-3.8,-3.42,1.37),(-3.05,-.95,1.05),(-3.03,-.95,1.06),46,A,
   [s.leaves.at((-2.2,-1.15,0),k=1.5),s.broom.at((-2.72,-1.48,.02),Rz(.45*S(t*2.9)),1.18)],'din',main='pip7',focus=2.5,roll=.03)
 def s075(s,t,T,W,H): # l048b grandpa watches from chess table
  A=[s.A('grandpa',{**baitha(t,.62),'lean':.22,'head':(-.45,-.15,0)},'ghamand',(1.12,.6),P/2+.15),s.A('pip7',s.sweep(t),'thaka',(-2.9,-1.0),P-.45)]
  return s.go(t,T,W,H,'padosi',(-.6,-4.9,1.7),(-.35,-4.68,1.65),(-.9,-.3,.9),(-.85,-.3,.92),52,A,
   [s.leaves.at((-2.2,-1.15,0),k=1.5),s.broom.at((-2.52,-1.48,.02),Rz(.45*S(t*2.9)),1.18)],'din')
 def s076(s,t,T,W,H): # l049a hidden stones in handle insert
  A=[s.A('pip7',{**s.sweep(t),'head':(.2,-.4,0)},'hairan',(-2.85,-1.0),P-.45,look=(.3,.7))]
  im=s.go(t,T,W,H,'padosi',(-3.55,-3.77,1.3),(-3.4,-3.62,1.27),(-2.62,-1.25,0.92),(-2.6,-1.25,0.93),44,A,
   [s.broom.at((-2.48,-1.48,.02),Rz(.35),1.3),s.marble.at((-2.62,-1.62,.42),k=1.4)],'din',focus=2.1)
  return FX.sparkle(im,*s.px((-2.62,-1.75,.5)),80,.55)
 def s077(s,t,T,W,H): # l049b grandpa secret grin
  A=[s.A('grandpa',{**baitha(t,.62),'lean':.25,'head':(-.5,-.18,.06)},'shaitan',(1.12,.6),P/2+.2)]
  return s.go(t,T,W,H,'padosi',(.35,-2.9,1.45),(.5,-2.74,1.42),(1.08,.5,1.18),(1.08,.5,1.19),44,A,[],'din',main='grandpa',focus=3.3)
 def s078(s,t,T,W,H): # l050a added two kilos winter: notebook flash
  A=[s.A('grandpa',{**baitha(t,.62),'lean':.3,'head':(-.45,-.3,0)},'soch',(1.12,.6),P/2+.2),s.A('pip7',s.sweep(t),'thaka',(-2.7,-1.0),P-.45)]
  return s.go(t,T,W,H,'padosi',(-.4,-4.8,1.65),(-.16,-4.6,1.6),(-.75,-.3,.9),(-.7,-.3,.92),52,A,
   [s.leaves.at((-2.0,-1.15,0),k=1.5),s.broom.at((-2.32,-1.48,.02),Rz(.45*S(t*2.9)),1.18),
    s.notebook.at((.78,.18,.78),Rz(-.2)@Rx(-.3),1.3)],'din')
 def s079(s,t,T,W,H): # l050b pip sweeps stronger
  A=[s.A('pip7',s.sweep(t+1),'gussa',(-2.55+.5*t,-1.0),P/2+P-.4)]
  return s.go(t,T,W,H,'padosi',(-3.7,-4.1,1.35),(-3.35,-3.92,1.32),(-2.45,-.95,.9),(-2.3,-.95,.92),48,A,
   [s.leaves.at((-1.9,-1.15,0),k=1.5),s.broom.at((-2.05+.5*t,-1.48,.02),Rz(.5*S(t*2.9)),1.18)],'din',roll=.03)
 def s080(s,t,T,W,H): # l051 sweep faster than yesterday tracking
  A=[s.A('pip7',s.sweep(t),'khush',(-2.2+1.15*t,-1.0),P/2+P-.4),s.A('grandpa',{**baitha(t,.62),'lean':.2,'head':(-.5,-.12,0)},'hairan',(1.12,.6),P/2+.2)]
  return s.go(t,T,W,H,'padosi',(-3.5,-4.6,1.5),(-2.2,-4.45,1.46),(-1.9,-.85,.9),(-1.15,-.85,.92),50,A,
   [s.leaves.at((-1.55,-1.15,0),k=1.45),s.broom.at((-1.8+1.15*t,-1.48,.02),Rz(.55*S(t*3.4)),1.18)],'din')
 def s081(s,t,T,W,H): # l052a leaf pile mountain grows
  A=[s.A('pip7',s.sweep(t),'hairan',(-1.15,-1.0),P-.5),s.A('grandpa',{**taali(t),'lean':.15},'khush',(1.12,.6),P/2+.2)]
  return s.go(t,T,W,H,'padosi',(-2.5,-4.7,1.6),(-2.28,-4.5,1.56),(-.85,-.8,.85),(-.82,-.8,.88),50,A,
   [s.leaves.at((-.55,-1.25,0),k=1.65),s.broom.at((-.78,-1.5,.02),Rz(.45*S(t*2.9)),1.18)],'din')
 def s082(s,t,T,W,H): # l052b pile close rustling, pip proud
  A=[s.A('pip7',{**kamar(t),'lean':.15,'head':(.2,-.25,0)},'ghamand',(-1.3,-.95),P-.45)]
  return s.go(t,T,W,H,'padosi',(-1.95,-4.12,1.07),(-1.8,-3.94,1.04),(-0.95,-0.95,0.82),(-0.93,-0.95,0.84),46,A,
   [s.leaves.at((-.45,-1.3,0),k=1.8),s.broom.at((-1.05,-1.55,.02),Rz(.3),1.15)],'din',focus=2.5)
 def carry(s,t):
  q=chal(t*1.7);q.update(hip=(0,-.04,-.30),lean=.4,head=(.06*S(t*2),-.18,0),
   hL=dict(p=(-.26,.46,.58),hand='hold',dir=(.5,.3,.4),z='top'),hR=dict(p=(.26,.46,.58),hand='hold',dir=(-.5,.3,.4),z='top'));return q
 def s083(s,t,T,W,H): # l053a gas bottle needs moving
  A=[s.A('pip7',{**khada(t),'lean':.3,'head':(.25,-.4,0)},'soch',(-2.2,-1.05),P-.5),s.A('grandpa',baitha(t,.62),'shant',(1.12,.6),P/2)]
  return s.go(t,T,W,H,'padosi',(-3.3,-4.5,1.5),(-3.08,-4.3,1.46),(-1.85,-.85,.85),(-1.82,-.85,.86),50,A,
   [s.gas.at((-1.78,-1.42,.02),k=.78)],'din')
 def s084(s,t,T,W,H): # l053b pip grips bottle valve close
  q=s.carry(t);A=[s.A('pip7',q,'thaka',(-2.05,-1.05),P-.5)]
  return s.go(t,T,W,H,'padosi',(-2.95,-3.35,1.18),(-2.8,-3.18,1.15),(-1.95,-1.05,.78),(-1.93,-1.05,.79),46,A,
   [s.gas.at((-1.78,-1.42,.08),k=.82)],'din',main='pip7',focus=2.2)
 def s085(s,t,T,W,H): # l054a twelve kilos even empty
  A=[s.A('pip7',s.carry(t),'thaka',(-1.85+.55*t,-1.05),P/2+P-.35),s.A('grandpa',{**baitha(t,.62),'lean':.2,'head':(-.5,-.15,0)},'khush',(1.12,.6),P/2+.2)]
  return s.go(t,T,W,H,'padosi',(-3.2,-4.7,1.5),(-2.75,-4.55,1.46),(-1.55,-.85,.9),(-1.25,-.85,.92),50,A,
   [s.gas.at((-1.58+.55*t,-1.45,.06+.03*abs(S(t*3.6))),Rz(.04*S(t*3.6)),.8),kgmeter(8).at((-.55,-1.7,.02),k=1.1)],'din')
 def s086(s,t,T,W,H): # l054b knees bent bottle front insert
  A=[s.A('pip7',s.carry(t+1),'dard',(-1.25,-1.05),P-.5)]
  return s.go(t,T,W,H,'padosi',(-2.05,-3.87,0.97),(-1.92,-3.72,0.94),(-1.18,-1.1,0.82),(-1.16,-1.1,0.83),46,A,
   [s.gas.at((-1.02,-1.48,.06),k=.85)],'din',focus=2.1,roll=.03)
 def s087(s,t,T,W,H): # l055 bottle front knees careful med
  A=[s.A('pip7',s.carry(t),'thaka',(-1.05+.5*t,-1.05),P/2+P-.35)]
  return s.go(t,T,W,H,'padosi',(-2.5,-4.4,1.35),(-2.15,-4.28,1.32),(-.85,-.9,.88),(-.6,-.9,.9),48,A,
   [s.gas.at((-.78+.5*t,-1.45,.06+.03*abs(S(t*3.6))),k=.8)],'din')
 def s088(s,t,T,W,H): # l056a step by step across garden
  A=[s.A('pip7',s.carry(t),'thaka',(-.45+.75*t,-1.05),P/2+P-.3),s.A('grandpa',baitha(t,.62),'shant',(1.12,.6),P/2)]
  return s.go(t,T,W,H,'padosi',(-2.1,-5.0,1.65),(-1.55,-4.85,1.6),(-.35,-.7,.92),(.05,-.7,.94),52,A,
   [s.gas.at((-.18+.75*t,-1.45,.06+.03*abs(S(t*3.6))),k=.8)],'din')
 def s089(s,t,T,W,H): # l056b feet careful steps low
  A=[s.A('pip7',s.carry(t+2),'thaka',(.25+.55*t,-1.05),P/2+P-.3)]
  return s.go(t,T,W,H,'padosi',(-.75,-3.7,.62),(-.42,-3.58,.6),(.35,-1.0,.5),(.62,-1.0,.52),48,A,
   [s.gas.at((.52+.55*t,-1.45,.06+.03*abs(S(t*3.6))),k=.82)],'din')
 def s090(s,t,T,W,H): # l057 grandpa pretends nap
  nap=so(t);nap.update(head=(.45,-.5,.35),lean=.32)
  A=[s.A('grandpa',nap,'neend',(1.12,.6),P/2+.15),s.A('pip7',s.carry(t),'thaka',(.85,-1.05),P-.45)]
  return s.go(t,T,W,H,'padosi',(-.15,-4.2,1.5),(.08,-4.02,1.46),(.75,-.25,.95),(.78,-.25,.96),50,A,
   [s.gas.at((1.08,-1.45,.05),k=.8)],'din')
 def s091(s,t,T,W,H): # l058 notebook peeks pocket insert
  nap=so(t);nap.update(head=(.45,-.5,.35),lean=.32)
  A=[s.A('grandpa',nap,'neend',(1.12,.6),P/2+.15),s.A('pip7',{**khada(t),'lean':.3,'head':(.4,-.2,0)},'hairan',(.85,-1.05),P-.35)]
  im=s.go(t,T,W,H,'padosi',(.15,-3.1,1.3),(.32,-2.95,1.27),(.95,.05,.92),(.97,.05,.93),46,A,
   [s.notebook.at((.82,.22,.72),Rz(-.25)@Rx(-.2),1.35),s.gas.at((1.08,-1.45,.05),k=.8)],'din',focus=3.0)
  return FX.sparkle(im,*s.px((.82,-.05,.85)),85,.55)
 def s092(s,t,T,W,H): # l059 what is inside: pip face question
  A=[s.A('pip7',{**khada(t),'lean':.28,'head':(.42,-.12,.06)},'hairan',(.85,-1.05),P-.3)]
  return s.go(t,T,W,H,'padosi',(.05,-3.05,1.45),(.2,-2.9,1.42),(.88,-1.0,1.28),(.88,-1.0,1.29),44,A,
   [s.gas.at((1.08,-1.45,.05),k=.8)],'din',main='pip7',focus=2.0)
 # ===== BAKERY bazaar: pip runs y=-.7, scooter y=.15, stalls y=2.9
 def s093(s,t,T,W,H): # l060a bakery run begins, grandpa stopwatch start
  gp=pakad((-.08,.46,1.15),t,two=False);gp.update(lean=.25,head=(.3,-.25,0))
  A=[s.A('grandpa',gp,'khush',(-6.2,.7),P+.35),s.A('pip8',{**bhaag(t*2.4),'lean':.3},'khush',(-5.2+1.6*t,-.7),P/2+P-.2)]
  return s.go(t,T,W,H,'bazaar',(-7.6,-5.6,2.1),(-6.7,-5.3,2.0),(-5.2,.2,1.05),(-4.7,.2,1.07),54,A,
   [s.watch.at((-6.45,.28,1.3),Rx(-.18),1.6)],'din')
 def s094(s,t,T,W,H): # l060b pip sprint start close tracking
  A=[s.A('pip8',bhaag(t*2.6),'khush',(-3.6+2.2*t,-.7),P/2+P-.2)]
  return s.go(t,T,W,H,'bazaar',(-5.3,-4.1,1.35),(-3.9,-4.0,1.32),(-3.5,-.6,1.05),(-2.2,-.6,1.07),48,A,[],'din',roll=.03)
 def s095(s,t,T,W,H): # l061a three kilometres road wide
  A=[s.A('pip8',bhaag(t*2.4),'khush',(-2.2+2.0*t,-.7),P/2+P-.2),s.A('kid1',haath_hilao(t),'khush',(-4.6,-1.3),P+.3),
     s.A('kid2',taali(t),'khush',(3.9,-1.25),P-.3)]
  return s.go(t,T,W,H,'bazaar',(-1.2,-7.8,3.0),(-.4,-7.4,2.85),(-.6,.6,1.0),(-.3,.6,1.02),58,A,[],'din')
 def s096(s,t,T,W,H): # l061b houses pass, pip determined face tracking
  A=[s.A('pip8',{**bhaag(t*2.5),'head':(.1,-.08,0)},'gussa',(-.2+2.1*t,-.7),P/2+P-.25)]
  return s.go(t,T,W,H,'bazaar',(-1.9,-3.9,1.42),(-.65,-3.82,1.4),(-.1,-.6,1.18),(1.15,-.6,1.2),46,A,[],'din',main='pip8',focus=3.1)
 def s097(s,t,T,W,H): # l062a grandpa clicks stopwatch ready
  gp=pakad((-.08,.46,1.18),t,two=False);gp.update(lean=.3,head=(.35,-.3,0),hL=dict(p=(-.3,.34,.95),hand='point',dir=(-.4,.3,.5),z='top'))
  A=[s.A('grandpa',gp,'khush',(-6.2,.7),P+.35)]
  im=s.go(t,T,W,H,'bazaar',(-7.0,-2.6,1.6),(-6.85,-2.42,1.57),(-6.18,.55,1.35),(-6.18,.55,1.36),44,A,
   [s.watch.at((-6.45,.28,1.32),Rx(-.18),1.9)],'din',main='grandpa',focus=3.2)
  return FX.pop(im,*s.px((-6.45,.05,1.4)),t-.25,280)
 def s098(s,t,T,W,H): # l062b ready pip nod at start line
  A=[s.A('pip8',{**khada(t),'lean':.35,'head':(.2,-.15+.1*S(t*4),0)},'khush',(-5.4,-.7),P/2+P-.3),s.A('grandpa',{**taali(t),'lean':.2},'khush',(-6.2,.7),P+.35)]
  return s.go(t,T,W,H,'bazaar',(-6.9,-4.3,1.45),(-6.65,-4.12,1.42),(-5.7,-.2,1.02),(-5.66,-.2,1.04),48,A,[],'din')
 def s099(s,t,T,W,H): # l063a sprint past houses
  A=[s.A('pip8',bhaag(t*2.7),'khush',(1.2+2.3*t,-.7),P/2+P-.2),s.A('kid1',chaunk(t),'hairan',(.2,-1.35),P+.35),
     s.A('kid2',haath_hilao(t),'khush',(4.6,-1.3),P-.35)]
  return s.go(t,T,W,H,'bazaar',(-.4,-5.6,1.9),(.9,-5.45,1.84),(1.6,.1,1.05),(2.8,.1,1.07),52,A,[],'din',roll=.035)
 def s100(s,t,T,W,H): # l063b dogs bark: kid covers ears, pip flies past
  A=[s.A('kid1',{**dar(t),'hL':dict(p=(-.3,.12,1.42),hand='flat',dir=(-.6,.2,.4),z='top'),'hR':dict(p=(.3,.12,1.42),hand='flat',dir=(.6,.2,.4),z='top')},'dara',(2.6,-1.35),P+.25),
     s.A('pip8',bhaag(t*2.7),'hairan',(2.2+2.4*t,-.65),P/2+P-.2)]
  return s.go(t,T,W,H,'bazaar',(1.1,-4.7,1.5),(2.1,-4.58,1.46),(2.7,-.7,1.02),(3.6,-.7,1.04),50,A,[],'din')
 def scooterprops(s,sx,t):
  return [s.scooter.at((sx,.08,.05+.03*abs(S(t*9))),Rz(-.03*S(t*9)),1.05),
          s.wheel.at((sx-.52,-.14,.23),Ry(-sx/.23)),s.wheel.at((sx+.58,-.14,.23),Ry(-sx/.23))]
 def s101(s,t,T,W,H): # l064 postman waves from scooter
  sx=-.8+1.7*t
  A=[s.A('postman',{**pakad((0,.4,.95),t),'hR':dict(p=(.4,.25,1.48+.1*S(t*7)),hand='open',dir=(.5,.3,.8),z='top'),'head':(-.35,-.08,0)},'khush',(sx,.15),P/2+P-.25),
     s.A('pip8',bhaag(t*2.6),'khush',(-2.6+2.3*t,-.7),P/2+P-.2)]
  return s.go(t,T,W,H,'bazaar',(-2.6,-5.2,1.8),(-1.5,-5.05,1.74),(-1.2,-.1,1.05),(-.3,-.1,1.07),52,A,s.scooterprops(sx,t),'din')
 def s102(s,t,T,W,H): # l065a parcel slides sideways
  sx=.9+1.5*t;u=E3(min(1,t/T))
  A=[s.A('postman',{**pakad((0,.4,.95),t),'head':(.35,-.25,0)},'hairan',(sx,.15),P/2+P-.25),
     s.A('pip8',bhaag(t*2.6),'hairan',(-.4+2.2*t,-.7),P/2+P-.2)]
  return s.go(t,T,W,H,'bazaar',(-1.3,-5.0,1.65),(-.35,-4.88,1.6),(.6,-.05,1.02),(1.4,-.05,1.04),50,A,
   s.scooterprops(sx,t)+[s.parcel.at((sx-.55-.35*u,-.35-.3*u,1.0-.35*u),Rz(.7*u),1.05)],'din',roll=.04)
 def s103(s,t,T,W,H): # l065b parcel falls toward road insert
  sx=2.1+1.3*t;u=E3(min(1,t/T))
  A=[s.A('postman',chaunk(t),'dara',(sx,.15),P/2+P-.3),s.A('pip8',bhaag(t*2.7),'hairan',(1.4+2.2*t,-.7),P/2+P-.2)]
  return s.go(t,T,W,H,'bazaar',(.6,-4.4,1.35),(1.55,-4.3,1.32),(1.9,-.35,.85),(2.7,-.35,.82),48,A,
   s.scooterprops(sx,t)+[s.parcel.at((sx-1.05,-.72,.62-.4*u),Rz(.7+.8*u),1.1)],'din')
 def s104(s,t,T,W,H): # l066 overtake scooter catch parcel
  sx=3.1+1.1*t;px=2.5+2.5*t;u=out(min(1,t/(T*.75)),3)
  q=bhaag(t*2.6);q.update(hL=dict(p=(-.3,.46,1.05),hand='open',dir=(-.3,.5,.5),z='top'),hR=dict(p=(.3,.46,1.05),hand='open',dir=(.3,.5,.5),z='top'),lean=.35)
  A=[s.A('pip8',q,'hairan',(px,-.7),P/2+P-.25),s.A('postman',chaunk(t),'hairan',(sx,.15),P/2+P-.3)]
  im=s.go(t,T,W,H,'bazaar',(1.2,-5.1,1.7),(2.35,-4.98,1.65),(3.0,-.2,1.05),(4.0,-.2,1.07),50,A,
   s.scooterprops(sx,t)+[s.parcel.at((sx-1.35+(px-sx+1.35)*u,-.72+.1*u,.35+.72*u),Rz(1.5-.9*u),1.1)],'din')
  return FX.pop(im,*s.px((px+.3,-1.0,1.2)),t-.8,300)
 def s105(s,t,T,W,H): # l067 how did you do that postman shout
  sx=4.3+.9*t
  A=[s.A('postman',{**bol(t),'lean':.3,'head':(-.45,-.05,0)},'hairan',(sx,.15),P/2+P-.45),
     s.A('pip8',bhaag(t*2.6),'khush',(4.6+2.0*t,-.7),P/2+P-.2)]
  return s.go(t,T,W,H,'bazaar',(2.9,-4.6,1.55),(3.85,-4.5,1.52),(4.55,-.15,1.12),(5.4,-.15,1.14),48,A,
   s.scooterprops(sx,t)+[s.parcel.at((4.95+2.0*t,-1.05,1.08),Rz(.25),1.05)],'din')
 def s106(s,t,T,W,H): # l068 hand back parcel keep running
  sx=5.4+.8*t;u=E3(min(1,t/T))
  A=[s.A('pip8',bhaag(t*2.6),'khush',(5.9+1.7*t,-.7),P/2+P-.2),s.A('postman',{**pakad((0,.4,.95),t),'head':(-.4,-.1,0)},'khush',(sx,.15),P/2+P-.35)]
  return s.go(t,T,W,H,'bazaar',(4.2,-5.0,1.65),(5.15,-4.9,1.6),(5.8,-.15,1.05),(6.6,-.15,1.07),50,A,
   s.scooterprops(sx,t)+[s.parcel.at((6.25+1.7*t-.75*u,-1.0+.55*u,1.08+.3*S(u*P)),Rz(.25+.4*u),1.05)],'din')
 def s107(s,t,T,W,H): # l069 bakery door bell, bread stall
  A=[s.A('pip8',bhaag(t*2.4),'khush',(6.9+1.1*t,-.55),P/2+P-.35),s.A('kid2',{**taali(t),'lean':.15},'khush',(8.6,1.6),P-.4)]
  im=s.go(t,T,W,H,'bazaar',(5.6,-5.2,1.9),(6.35,-5.02,1.84),(7.3,.7,1.15),(7.7,.7,1.18),52,A,
   [s.bread.at((7.35,1.85,.92),k=1.5),s.bread.at((7.85,1.95,.92),k=1.3)],'din')
  return FX.sparkle(im,*s.px((7.5,1.4,1.35)),110,.65)
 def s108(s,t,T,W,H): # l070a fourteen minutes record stopwatch
  gp=pakad((-.08,.46,1.18),t,two=False);gp.update(lean=.3,head=(.3,-.32,0))
  A=[s.A('grandpa',gp,'hairan',(-6.2,.7),P+.35),s.A('pip8',{**bhaag(t*2.2),'lean':.35},'thaka',(-4.9+1.3*t,-.7),P/2+P-.25)]
  return s.go(t,T,W,H,'bazaar',(-7.3,-4.6,1.8),(-6.7,-4.42,1.75),(-5.6,0,1.1),(-5.25,0,1.12),50,A,
   [s.watch.at((-6.45,.28,1.32),Rx(-.18),1.8),s.bread.at((-4.55+1.3*t,-1.08,1.05),k=1.25)],'din')
 def s109(s,t,T,W,H): # l070b grandpa proud, pip arrives bread
  A=[s.A('grandpa',{**taali(t*1.5),'lean':.2},'khush',(-6.2,.7),P+.35),s.A('pip8',{**chal(t*1.2),'lean':.3,'head':(.25,-.15,0)},'khush',(-3.7+.7*t,-.7),P/2+P-.3)]
  return s.go(t,T,W,H,'bazaar',(-6.6,-4.9,1.75),(-6.15,-4.72,1.7),(-5.2,0,1.05),(-4.95,0,1.07),52,A,
   [s.bread.at((-3.35+.7*t,-1.08,1.05),k=1.3)],'din')
 def s110(s,t,T,W,H): # l071a carry warm bread home
  A=[s.A('pip8',{**chal(t*1.15),'lean':.22,'head':(.15,-.18,0)},'khush',(-3.0-1.15*t,-.7),P/2-.25),
     s.A('grandpa',{**haath_hilao(t),'lean':.15},'khush',(-6.2,.7),P+.35)]
  return s.go(t,T,W,H,'bazaar',(-4.6,-5.3,1.85),(-5.25,-5.15,1.8),(-3.9,0,1.05),(-4.5,0,1.07),52,A,
   [s.bread.at((-2.68-1.15*t,-1.1,1.06+.03*S(t*5)),k=1.35)],'din')
 def s111(s,t,T,W,H): # l071b zero crumbs bread insert
  A=[s.A('pip8',{**chal(t*1.1),'lean':.25,'head':(.2,-.25,0)},'khush',(-4.3-.85*t,-.7),P/2-.3)]
  im=s.go(t,T,W,H,'bazaar',(-5.5,-3.9,1.35),(-6.05,-3.82,1.32),(-4.35,-.65,1.05),(-4.95,-.65,1.06),46,A,
   [s.bread.at((-4.0-.85*t,-1.12,1.07),k=1.55)],'din',focus=3.6)
  return FX.sparkle(im,*s.px((-4.15-.85*t,-1.35,1.2)),90,.6)
 # ===== CHART NIGHT ghar_raat: pip (1.15,-.65), chart (2.2,-.1,1.35), grandpa door (3.0,.9)
 def read8(s,t):
  q=pakad((.3,.4,.9),t);q.update(lean=.3+.05*S(t*2.2),side=.15,head=(.42,-.22,.05*S(t*1.6)));return q
 def s112(s,t,T,W,H): # l072a cannot sleep, pip awake rug
  A=[s.A('pip8',{**baitha(t,.3),'lean':.25,'head':(.2,-.3,0)},'thaka',(1.15,-.65,.28),P-.35)]
  return s.go(t,T,W,H,'ghar',(0.35,-3.92,1.47),(0.5,-3.74,1.44),(1.25,-0.5,1.05),(1.27,-0.5,1.06),48,A,
   [s.blanket.at((1.15,-.75,.02),k=1.45)],'ghar_raat')
 def s113(s,t,T,W,H): # l072b eyes wide ceiling thought
  A=[s.A('pip8',{**baitha(t,.3),'lean':.2,'head':(.1,.28,0)},'soch',(1.15,-.65,.28),P-.3,eyes='wide',look=(.3,-.6))]
  return s.go(t,T,W,H,'ghar',(.55,-2.75,1.28),(.68,-2.6,1.25),(1.18,-.6,1.02),(1.19,-.6,1.04),44,A,
   [s.blanket.at((1.15,-.75,.02),k=1.45)],'ghar_raat',main='pip8',focus=2.1)
 def s114(s,t,T,W,H): # l073 chart hangs wall reveal
  A=[s.A('pip8',{**khada(t),'lean':.25,'head':(.45,-.1,0)},'hairan',(1.15,-.65),P-.3)]
  im=s.go(t,T,W,H,'ghar',(.2,-3.5,1.6),(.42,-3.34,1.56),(1.65,-.35,1.15),(1.7,-.35,1.18),50,A,
   [s.pages[6].at((2.2,-.08,1.38),k=2.1)],'ghar_raat')
  return FX.sparkle(im,*s.px((2.2,-.35,1.55)),110,.6)
 def s115(s,t,T,W,H): # l074 lean close read every line
  A=[s.A('pip8',s.read8(t),'soch',(1.55,-.6),P-.25)]
  return s.go(t,T,W,H,'ghar',(.85,-3.05,1.45),(1.02,-2.9,1.42),(1.85,-.35,1.2),(1.87,-.35,1.21),46,A,
   [s.pages[6].at((2.2,-.08,1.38),k=2.15)],'ghar_raat',focus=2.8)
 def s116(s,t,T,W,H): # l075a first line newborn timing chart insert
  A=[s.A('pip8',s.read8(t),'hairan',(1.55,-.6),P-.25)]
  im=s.go(t,T,W,H,'ghar',(1.35,-2.7,1.62),(1.48,-2.56,1.6),(2.12,-.18,1.48),(2.13,-.18,1.49),42,A,
   [s.pages[1].at((2.2,-.08,1.38),k=2.5)],'ghar_raat',focus=2.6)
  return FX.sparkle(im,*s.px((2.05,-.32,1.72)),85,.6)
 def s117(s,t,T,W,H): # l075b pip remembers stopwatch face
  A=[s.A('pip8',{**s.read8(t),'head':(.3,-.05,.08)},'hairan',(1.55,-.6),P-.3,eyes='wide')]
  return s.go(t,T,W,H,'ghar',(.95,-2.8,1.42),(1.08,-2.66,1.4),(1.62,-.55,1.25),(1.63,-.55,1.26),44,A,
   [s.pages[1].at((2.2,-.08,1.38),k=2.1),s.watch.at((1.05,-1.15,1.15),Rx(-.18),1.35)],'ghar_raat',main='pip8',focus=2.2)
 def s118(s,t,T,W,H): # l076 rabbits line chart insert
  A=[s.A('pip8',s.read8(t),'khush',(1.55,-.6),P-.25)]
  im=s.go(t,T,W,H,'ghar',(1.3,-2.75,1.5),(1.43,-2.61,1.48),(2.1,-.18,1.36),(2.11,-.18,1.37),42,A,
   [s.pages[2].at((2.2,-.08,1.38),k=2.5),s.rabbit.at((1.15,-1.05,.55),k=.8)],'ghar_raat',focus=2.6)
  return FX.sparkle(im,*s.px((2.05,-.32,1.5)),85,.6)
 def s119(s,t,T,W,H): # l077a every chore secret level, chart full
  A=[s.A('pip8',s.read8(t),'hairan',(1.45,-.62),P-.28)]
  return s.go(t,T,W,H,'ghar',(.55,-3.45,1.62),(.75,-3.3,1.58),(1.7,-.35,1.2),(1.73,-.35,1.22),50,A,
   [s.pages[6].at((2.2,-.08,1.38),k=2.3)],'ghar_raat')
 def s120(s,t,T,W,H): # l077b pip finger traces rows
  q=s.read8(t);q.update(hR=dict(p=(.42,.44,1.12+.1*S(t*2.4)),hand='point',dir=(.5,.4,.2),z='top'))
  A=[s.A('pip8',q,'soch',(1.55,-.6),P-.25)]
  return s.go(t,T,W,H,'ghar',(1.05,-2.95,1.48),(1.18,-2.82,1.45),(1.92,-.3,1.28),(1.94,-.3,1.29),44,A,
   [s.pages[6].at((2.2,-.08,1.38),k=2.35)],'ghar_raat',focus=2.7)
 def s121(s,t,T,W,H): # l078a sweeping level four broom memory
  A=[s.A('pip8',s.read8(t),'hairan',(1.55,-.6),P-.25)]
  return s.go(t,T,W,H,'ghar',(.8,-3.15,1.45),(.95,-3.0,1.42),(1.8,-.35,1.18),(1.82,-.35,1.2),46,A,
   [s.pages[4].at((2.2,-.08,1.38),k=2.2),s.broom.at((1.0,-1.15,.02),Rz(.3),1.1),s.leaves.at((.55,-1.35,0),k=.9)],'ghar_raat')
 def s122(s,t,T,W,H): # l078b pip amazed face
  A=[s.A('pip8',{**chaunk(t),'lean':.2},'hairan',(1.5,-.62),P-.3,eyes='wide',mouth='o')]
  return s.go(t,T,W,H,'ghar',(.9,-2.75,1.45),(1.03,-2.62,1.42),(1.55,-.58,1.28),(1.56,-.58,1.29),44,A,
   [s.pages[4].at((2.2,-.08,1.38),k=2.05)],'ghar_raat',main='pip8',focus=2.15)
 def s123(s,t,T,W,H): # l079 well bucket level three
  A=[s.A('pip8',s.read8(t),'soch',(1.55,-.6),P-.25)]
  return s.go(t,T,W,H,'ghar',(.85,-3.1,1.42),(1.0,-2.96,1.4),(1.82,-.35,1.16),(1.84,-.35,1.18),46,A,
   [s.pages[3].at((2.2,-.08,1.38),k=2.2),s.bucket.at((1.0,-1.2,.35),k=.95)],'ghar_raat')
 def s124(s,t,T,W,H): # l080a breakfast level five eggs memory
  A=[s.A('pip8',s.read8(t),'khush',(1.55,-.6),P-.25)]
  return s.go(t,T,W,H,'ghar',(1.75,-3.47,1.75),(1.9,-3.33,1.72),(1.82,-.35,1.18),(1.84,-.35,1.2),46,A,
   [s.pages[5].at((2.2,-.08,1.38),k=2.2),s.egg.at((1.05,-1.15,.72),k=1.05),s.plate.at((1.35,-1.3,.62),k=.85)],'ghar_raat')
 def s125(s,t,T,W,H): # l080b soft hands look
  q=s.read8(t);q.update(head=(.15,-.35,0),hL=dict(p=(-.24,.4,.95),hand='open',dir=(-.3,.4,.5),z='top'),hR=dict(p=(.24,.4,.95),hand='open',dir=(.3,.4,.5),z='top'))
  A=[s.A('pip8',q,'shant',(1.5,-.62),P-.3,look=(0,.6))]
  return s.go(t,T,W,H,'ghar',(.92,-2.8,1.35),(1.05,-2.67,1.32),(1.55,-.55,1.12),(1.56,-.55,1.13),44,A,
   [s.pages[5].at((2.2,-.08,1.38),k=2.0)],'ghar_raat',main='pip8',focus=2.15)
 def s126(s,t,T,W,H): # l081 bakery level six bread memory
  A=[s.A('pip8',s.read8(t),'khush',(1.55,-.6),P-.25)]
  return s.go(t,T,W,H,'ghar',(.82,-3.14,1.46),(.97,-3.0,1.43),(1.83,-.35,1.19),(1.85,-.35,1.21),46,A,
   [s.pages[6].at((2.2,-.08,1.38),k=2.25),s.bread.at((1.02,-1.25,.78),k=.95)],'ghar_raat')
 def s127(s,t,T,W,H): # l082a planned every day? pip turns camera
  A=[s.A('pip8',{**chaunk(t),'lean':.22,'head':(-.2,.05,.08)},'hairan',(1.5,-.62),P-.15,eyes='wide',mouth='o')]
  return s.go(t,T,W,H,'ghar',(.85,-2.9,1.48),(.7,-2.72,1.46),(1.55,-.58,1.3),(1.55,-.58,1.31),44,A,
   [s.pages[6].at((2.2,-.08,1.38),k=2.1)],'ghar_raat',main='pip8',focus=2.2,roll=.03)
 def s128(s,t,T,W,H): # l082b chart rows glow wide
  A=[s.A('pip8',s.read8(t),'hairan',(1.42,-.64),P-.3)]
  im=s.go(t,T,W,H,'ghar',(.25,-3.55,1.75),(.45,-3.42,1.7),(1.68,-.3,1.22),(1.72,-.3,1.25),52,A,
   [s.pages[6].at((2.2,-.08,1.38),k=2.4)],'ghar_raat')
  return FX.sparkle(im,*s.px((2.2,-.35,1.5)),130,.65)
 def s129(s,t,T,W,H): # l083 blue marble rolls beside chart
  u=E3(min(1,t/T));mx=2.15-1.15*u
  A=[s.A('pip8',{**khada(t),'lean':.3,'head':(.2,-.45,0)},'hairan',(1.45,-.62),P-.35,look=(.3,.7))]
  return s.go(t,T,W,H,'ghar',(-0.5,-4.27,1.62),(-0.32,-4.12,1.57),(1.55,-0.55,1.16),(1.55,-0.55,1.14),48,A,
   [s.pages[6].at((2.2,-.08,1.38),k=2.05),s.marble.at((mx,-1.28,.05),Ry(-mx/.09),2.3)],'ghar_raat')
 def s130(s,t,T,W,H): # l084 marble stops near shoe insert
  u=out(min(1,t/(T*.8)),3);mx=1.0-.22*u
  A=[s.A('pip8',{**khada(t),'lean':.32,'head':(.1,-.5,0)},'soch',(1.45,-.62),P-.35,look=(0,.8))]
  return s.go(t,T,W,H,'ghar',(.55,-2.75,.72),(.68,-2.62,.69),(1.15,-.85,.38),(1.13,-.85,.37),44,A,
   [s.marble.at((mx,-1.28,.05),Ry(-mx/.09),2.6)],'ghar_raat',focus=2.0)
 def s131(s,t,T,W,H): # l085 grandpa doorway smiling
  A=[s.A('grandpa',{**khada(t),'lean':.18,'head':(-.35,-.18,.05)},'shant',(3.05,.85),P+.45),
     s.A('pip8',{**chaunk(t),'lean':.2,'head':(.5,-.05,0)},'hairan',(1.45,-.62),P-.2)]
  return s.go(t,T,W,H,'ghar',(.35,-3.55,1.7),(.55,-3.42,1.66),(1.95,-.1,1.18),(2.0,-.1,1.2),52,A,
   [s.pages[6].at((2.2,-.08,1.38),k=2.1),s.marble.at((.78,-1.28,.05),k=2.3)],'ghar_raat')
 def s132(s,t,T,W,H): # l086a tomorrow school level seven grandpa points chart
  gp=ishara((-.45,.3,.75),'L',t);gp.update(lean=.25,head=(-.4,-.15,0))
  A=[s.A('grandpa',gp,'khush',(3.0,.8),P+.45),s.A('pip8',{**khada(t),'lean':.22,'head':(.45,-.05,0)},'hairan',(1.45,-.62),P-.2)]
  return s.go(t,T,W,H,'ghar',(.5,-3.5,1.65),(.68,-3.37,1.62),(2.0,-.08,1.2),(2.04,-.08,1.22),50,A,
   [s.pages[7].at((2.2,-.08,1.38),k=2.25)],'ghar_raat')
 def s133(s,t,T,W,H): # l086b pip determined nod, level seven page
  A=[s.A('pip8',{**khada(t),'lean':.28,'head':(.25,-.12+.09*S(t*3.6),0)},'gussa',(1.5,-.62),P-.28)]
  return s.go(t,T,W,H,'ghar',(.9,-2.85,1.45),(1.03,-2.72,1.42),(1.6,-.55,1.26),(1.61,-.55,1.27),44,A,
   [s.pages[7].at((2.2,-.08,1.38),k=2.15)],'ghar_raat',main='pip8',focus=2.2)
 # ===== SCHOOL+CART schoolyard: pip (-1.6,-.9), rocco (1.6,-.4), zara (-.2,-1.5), cart y=-.95
 def crowd(s,t):
  return [s.A('kid1',taali(t*1.4),'khush',(-3.7,.9),P+.3),s.A('kid2',taali(t*1.4+1),'hasna',(3.9,1.0),P-.3),
          s.A('mom',haath_hilao(t),'khush',(-5.2,2.2),P+.35)]
 def s134(s,t,T,W,H): # l087a schoolyard buzzes wide establish
  A=[s.A('pip8',chal(t*1.1),'khush',(-3.4+1.2*t,-.9),P/2+P-.25),s.A('rocco',{**kamar(t),'lean':.12},'ghamand',(1.6,-.4),P+.25)]+s.crowd(t)
  return s.go(t,T,W,H,'schoolyard',(-2.2,-7.6,3.1),(-1.5,-7.2,2.95),(-.4,.6,1.1),(-.2,.6,1.12),58,A,[],'din')
 def s135(s,t,T,W,H): # l087b pip arrives, crowd noise
  A=[s.A('pip8',{**chal(t*1.05),'head':(.3,-.05,0)},'khush',(-2.1+.55*t,-.9),P/2+P-.3),s.A('kid1',khushi(t*1.3),'hasna',(-3.7,.9),P+.3),
     s.A('kid2',haath_hilao(t),'khush',(3.9,1.0),P-.3)]
  return s.go(t,T,W,H,'schoolyard',(-3.9,-5.2,1.9),(-3.45,-4.98,1.84),(-1.7,-.2,1.05),(-1.45,-.2,1.07),52,A,[],'din')
 def s136(s,t,T,W,H): # l088a rocco lifts bench
  u=out(min(1,t/(T*.8)),3);bz=.05+.85*u
  A=[s.A('rocco',uthao(.25+.65*u,t),'ghamand',(1.6,-.4),P+.22),s.A('pip8',{**khada(t),'head':(.4,-.08,0)},'hairan',(-1.6,-.9),P-.35)]+s.crowd(t)
  return s.go(t,T,W,H,'schoolyard',(-1.6,-6.2,2.1),(-1.15,-5.95,2.02),(.3,.1,1.15),(.35,.1,1.2),54,A,
   [s.bench.at((1.6,-.95,bz),Rz(.04*S(t*4)),1.05)],'din')
 def s137(s,t,T,W,H): # l088b bench overhead crowd gasps low
  A=[s.A('rocco',uthao(.92,t),'ghamand',(1.6,-.4),P+.2),s.A('kid1',chaunk(t),'hairan',(-3.7,.9),P+.3),s.A('kid2',chaunk(t+1),'hairan',(3.9,1.0),P-.3)]
  return s.go(t,T,W,H,'schoolyard',(.2,-5.4,.62),(.55,-5.18,.7),(1.25,.05,1.55),(1.3,.05,1.6),54,A,
   [s.bench.at((1.6,-.95,.92+.04*S(t*5)),Rz(.05*S(t*5)),1.08)],'din',roll=-.04)
 def s138(s,t,T,W,H): # l089a strongest kid rocco chest
  A=[s.A('rocco',{**kamar(t),'lean':.15,'head':(-.2,.08,0),'sir':1.08},'ghamand',(1.6,-.4),P+.2)]
  return s.go(t,T,W,H,'schoolyard',(.75,-3.6,1.5),(.92,-3.42,1.47),(1.58,-.38,1.3),(1.58,-.38,1.31),46,A,
   [s.bench.at((2.85,-.95,.05),k=1.0)],'din',main='rocco',focus=3.1)
 def s139(s,t,T,W,H): # l089b crowd chants, pip small left
  A=[s.A('pip8',{**khada(t),'lean':.15,'head':(.4,-.1,0)},'soch',(-1.6,-.9),P-.35),s.A('rocco',kamar(t),'ghamand',(1.6,-.4),P+.22)]+s.crowd(t)
  return s.go(t,T,W,H,'schoolyard',(-2.9,-6.0,2.2),(-2.5,-5.78,2.12),(-.1,.2,1.12),(-.05,.2,1.14),54,A,
   [s.bench.at((2.85,-.95,.05),k=1.0)],'din')
 def s140(s,t,T,W,H): # l090 rocco points thick finger at pip
  A=[s.A('rocco',{**ishara((-.55,.3,.85),'L',t),'lean':.3,'head':(-.45,-.08,0)},'gussa',(1.6,-.4),P+.35),
     s.A('pip8',{**khada(t),'lean':.12,'head':(.42,-.05,0)},'hairan',(-1.6,-.9),P-.35)]
  return s.go(t,T,W,H,'schoolyard',(-.9,-5.0,1.65),(-.62,-4.8,1.6),(0,-.45,1.12),(.03,-.45,1.14),50,A,
   [s.bench.at((2.85,-.95,.05),k=1.0)],'din',roll=.03)
 def s141(s,t,T,W,H): # l091a tiny pip cannot lift, rocco laughs
  A=[s.A('rocco',{**bol(t),'lean':.32,'head':(-.4,.12,.08)},'hasna',(1.6,-.4),P+.32),s.A('pip8',{**khada(t),'lean':.18,'head':(.35,-.25,0)},'dukhi',(-1.6,-.9),P-.35)]
  return s.go(t,T,W,H,'schoolyard',(.35,-4.6,1.55),(.58,-4.42,1.52),(.55,-.5,1.18),(.58,-.5,1.2),48,A,
   [s.bench.at((2.85,-.95,.05),k=1.0)],'din')
 def s142(s,t,T,W,H): # l091b pip hurt face close
  A=[s.A('pip8',{**khada(t),'lean':.22,'head':(.3,-.32,.06)},'dukhi',(-1.6,-.9),P-.35,look=(.55,.35))]
  return s.go(t,T,W,H,'schoolyard',(-2.45,-3.35,1.42),(-2.32,-3.2,1.4),(-1.58,-.88,1.26),(-1.58,-.88,1.27),44,A,[],'din',main='pip8',focus=2.4)
 def s143(s,t,T,W,H): # l092 fingers remember newborn timing, hand insert
  q=khada(t);q.update(lean=.25,head=(.15,-.4,0),hR=dict(p=(.3,.42,1.05),hand='open',dir=(.3,.4,.5),z='top'),
   hL=dict(p=(-.28,.38,.95),hand='open',dir=(-.3,.4,.5),z='top'))
  A=[s.A('pip8',q,'soch',(-1.6,-.9),P-.3,look=(.25,.65))]
  im=s.go(t,T,W,H,'schoolyard',(-2.3,-3.2,1.3),(-2.18,-3.06,1.27),(-1.55,-.9,1.08),(-1.54,-.9,1.09),44,A,
   [s.finger.at((-1.05,-1.45,.95),Rz(-.15),1.05),s.watch.at((-2.3,-1.55,1.18),Rx(-.18),.95)],'din',main='pip8',focus=2.3)
  return FX.sparkle(im,*s.px((-1.35,-1.65,1.05)),85,.55)
 def s144(s,t,T,W,H): # l093a squeeze blue marble pocket
  q=khada(t);q.update(lean=.28,head=(.1,-.42,0),hR=dict(p=(.3,.4,.82),hand='fist',dir=(.3,.4,.2),z='top'))
  A=[s.A('pip8',q,'soch',(-1.6,-.9),P-.3,look=(.2,.7))]
  return s.go(t,T,W,H,'schoolyard',(-1.4,-3.6,1.52),(-1.28,-3.46,1.5),(-1.52,-.9,1.0),(-1.51,-.9,1.01),44,A,
   [s.marble.at((-1.28,-1.42,.82),k=2.0)],'din',main='pip8',focus=2.3)
 def s145(s,t,T,W,H): # l093b marble close gentle squeeze
  A=[s.A('pip8',{**khada(t),'lean':.3,'head':(.1,-.45,0)},'shant',(-1.6,-.9),P-.3,look=(.15,.75))]
  im=s.go(t,T,W,H,'schoolyard',(-2.05,-4.02,1.3),(-1.95,-3.9,1.28),(-1.42,-1.05,1.21),(-1.41,-1.05,1.22),42,A,
   [s.marble.at((-1.28,-1.42,.82),k=1.7)],'din',focus=2.0)
  return FX.sparkle(im,*s.px((-1.28,-1.6,.92)),80,.55)
 def s146(s,t,T,W,H): # l094a egg hands never angry, pip calm
  q=khada(t);q.update(lean=.2,head=(.2,-.15,0),hL=dict(p=(-.28,.4,1.0),hand='open',dir=(-.3,.4,.5),z='top'),
   hR=dict(p=(.28,.4,1.0),hand='open',dir=(.3,.4,.5),z='top'))
  A=[s.A('pip8',q,'shant',(-1.6,-.9),P-.3),s.A('rocco',{**kamar(t),'lean':.15},'bore',(1.6,-.4),P+.25)]
  return s.go(t,T,W,H,'schoolyard',(-2.7,-4.5,1.55),(-2.48,-4.32,1.52),(-.75,-.55,1.12),(-.72,-.55,1.14),48,A,
   [s.egg.at((-1.95,-1.45,1.0),k=1.0),s.egg.at((-1.25,-1.45,1.0),k=1.0)],'din')
 def s147(s,t,T,W,H): # l094b grandpa fence proud watch
  A=[s.A('grandpa',{**haath_baandh(t),'lean':.18,'head':(.35,-.15,0)},'shant',(-3.55,-1.7),P+.35),
     s.A('pip8',{**khada(t),'lean':.2,'head':(-.3,-.1,0)},'shant',(-1.6,-.9),P-.55)]
  return s.go(t,T,W,H,'schoolyard',(-4.4,-4.9,1.7),(-4.15,-4.72,1.66),(-2.65,-1.0,1.1),(-2.6,-1.0,1.12),50,A,[],'din')
 def s148(s,t,T,W,H): # l095a rocco drops bench dust
  u=out(min(1,t/(T*.55)),3);bz=.92-.87*u
  A=[s.A('rocco',uthao(.92-.8*u,t),'ghamand',(1.6,-.4),P+.22),s.A('pip8',chaunk(t),'hairan',(-1.6,-.9),P-.35)]+s.crowd(t)
  return s.go(t,T,W,H,'schoolyard',(-1.3,-5.9,1.95),(-1.0,-5.7,1.88),(.35,0,1.1),(.4,0,1.12),52,A,
   [s.bench.at((1.6,-.95,bz),Rz(.06*S(t*6)),1.05),
    dhool([((1.0+.35*i,-1.45,.16+.12*abs(S(i+t*3))),.14+.08*i) for i in range(5)]) if t>T*.5 else s.bench.at((9,9,-2),k=.01)],'din',roll=.04)
 def s149(s,t,T,W,H): # l095b dust flies crowd coughs
  A=[s.A('kid1',dar(t),'dara',(-3.7,.9),P+.3),s.A('kid2',chaunk(t),'hairan',(3.9,1.0),P-.3),
     s.A('rocco',{**kamar(t),'lean':.15},'ghamand',(1.6,-.4),P+.22),s.A('pip8',{**khada(t),'lean':.2},'soch',(-1.6,-.9),P-.35)]
  return s.go(t,T,W,H,'schoolyard',(-2.2,-6.3,2.3),(-1.9,-6.05,2.2),(.1,.25,1.1),(.15,.25,1.12),54,A,
   [s.bench.at((1.6,-.95,.05),k=1.05),dhool([((.9+.4*i,-1.5,.2+.16*abs(S(i*1.7+t*2.5))),.18+.07*i) for i in range(6)])],'din')
 def s150(s,t,T,W,H): # l096a brakes screech, heads turn right
  A=[s.A('pip8',{**chaunk(t),'head':(.55,.05,0)},'hairan',(-1.6,-.9),P-.15),s.A('rocco',{**chaunk(t+1),'head':(.5,0,0)},'hairan',(1.6,-.4),P+.05),
     s.A('kid1',chaunk(t),'hairan',(-3.7,.9),P+.1),s.A('kid2',chaunk(t),'hairan',(3.9,1.0),P-.1)]
  im=s.go(t,T,W,H,'schoolyard',(-2.75,-6.85,2.9),(-2.4,-6.65,2.81),(-0.1,0.2,1.28),(0.05,0.2,1.3),54,A,
   [s.bench.at((1.6,-.95,.05),k=1.05)],'din',roll=.05)
  return FX.whip(im,max(0,(t-T+.25)/.25),.3) if t>T-.25 else im
 def s151(s,t,T,W,H): # l096b cart enters right edge fast
  cx=6.4-1.9*E3(min(1,t/T))
  A=[s.A('pip8',{**chaunk(t),'head':(.55,.05,0)},'dara',(-1.6,-.9),P-.15),s.A('rocco',chaunk(t),'hairan',(1.6,-.4),P+.1)]
  im=s.go(t,T,W,H,'schoolyard',(.6,-6.4,2.2),(.95,-6.2,2.12),(2.2,-.2,1.05),(2.5,-.2,1.07),54,A,
   [s.cart.at((cx,-.95,.07*abs(S(t*9))),Rz(-.05*S(t*9)),1.08)],'din',roll=.045)
  return FX.whip(im,max(0,1-t/.25),-.3) if t<.25 else im
 def s152(s,t,T,W,H): # l097 runaway cart toward gate
  cx=4.5-1.5*E3(min(1,t/T))
  A=[s.A('rocco',dar(t),'dara',(1.6,-.4),P+.15),s.A('kid2',dar(t+1),'dara',(3.9,1.0),P-.2)]
  return s.go(t,T,W,H,'schoolyard',(1.2,-6.0,1.9),(1.55,-5.82,1.84),(2.9,-.45,.95),(3.05,-.45,.97),52,A,
   [s.cart.at((cx,-.95,.07*abs(S(t*9.5))),Rz(-.05*S(t*9.5)),1.1),
    dhool([((cx+1.0+.3*i,-1.5,.16+.1*abs(S(i+t*3))),.13+.05*i) for i in range(4)])],'din',roll=.04)
 def zarafrozen(s,t):
  q=dar(t);q.update(hL=dict(p=(-.36,.18,1.46+.07*S(t*11)),hand='open',dir=(-.5,.3,1),z='top'),
   hR=dict(p=(.36,.18,1.46+.07*S(t*11+P)),hand='open',dir=(.5,.3,1),z='top'),hip=(.014*S(t*23),-.05,-.05));return q
 def s153(s,t,T,W,H): # l098 zara frozen beside gate
  cx=3.0-1.0*E3(min(1,t/T))
  A=[s.A('zara',s.zarafrozen(t),'dara',(-.2,-1.5),P+.3),s.A('pip8',{**chaunk(t),'head':(.45,0,0)},'dara',(-1.6,-.9),P-.2)]
  return s.go(t,T,W,H,'schoolyard',(-1.9,-5.6,1.75),(-1.6,-5.42,1.7),(.35,-.75,1.02),(.45,-.75,1.04),52,A,
   [s.cart.at((cx,-.95,.07*abs(S(t*9.5))),Rz(-.05*S(t*9.5)),1.1)],'din')
 def s154(s,t,T,W,H): # l099a crates bounce wheels spin
  cx=2.0-.75*E3(min(1,t/T))
  A=[s.A('zara',s.zarafrozen(t),'dara',(-.2,-1.5),P+.3)]
  return s.go(t,T,W,H,'schoolyard',(.1,-5.0,.95),(.38,-4.85,.92),(1.15,-.95,.72),(1.22,-.95,.74),50,A,
   [s.cart.at((cx,-.95,.09*abs(S(t*10))),Rz(-.06*S(t*10)),1.15)],'din',roll=.05)
 def s155(s,t,T,W,H): # l099b cart closer zara small left
  cx=1.25-.55*E3(min(1,t/T))
  A=[s.A('zara',s.zarafrozen(t),'dara',(-.2,-1.5),P+.3),s.A('pip8',{**chaunk(t),'head':(.5,0,0)},'dara',(-1.6,-.9),P-.15)]
  return s.go(t,T,W,H,'schoolyard',(-2.3,-5.8,1.95),(-2.0,-5.62,1.88),(-.15,-.8,1.02),(0,-.8,1.04),52,A,
   [s.cart.at((cx,-.95,.08*abs(S(t*10))),Rz(-.05*S(t*10)),1.12)],'din')
 def s156(s,t,T,W,H): # l100a everyone screams nobody moves
  A=[s.A('kid1',dar(t),'dara',(-3.7,.9),P+.3),s.A('kid2',dar(t+1),'dara',(3.9,1.0),P-.3),
     s.A('rocco',dar(t+2),'dara',(1.6,-.4),P+.2),s.A('zara',s.zarafrozen(t),'dara',(-.2,-1.5),P+.3),
     s.A('pip8',{**chaunk(t),'head':(.45,0,0)},'dara',(-1.6,-.9),P-.2)]
  return s.go(t,T,W,H,'schoolyard',(-2.4,-7.4,2.9),(-2.05,-7.1,2.78),(-.1,.25,1.12),(0,.25,1.14),56,A,
   [s.cart.at((.7,-.95,.06*abs(S(t*10))),k=1.1)],'din',roll=.04)
 def s157(s,t,T,W,H): # l100b pip alone steps forward
  A=[s.A('pip8',{**chal(t*1.2),'lean':.32,'head':(.4,-.05,0)},'dara',(-1.6+.55*t,-.9),P/2+P-.35),
     s.A('zara',s.zarafrozen(t),'dara',(-.2,-1.5),P+.3),s.A('rocco',dar(t),'dara',(1.6,-.4),P+.2)]
  return s.go(t,T,W,H,'schoolyard',(-3.1,-5.4,1.8),(-2.8,-5.22,1.74),(-.75,-.75,1.05),(-.6,-.75,1.07),52,A,
   [s.cart.at((.55,-.95,.06*abs(S(t*10))),k=1.1)],'din')
 def s158(s,t,T,W,H): # l101 grandpa taps fence twice
  tap=max(0,S(t*5))**3;gp=khada(t);gp.update(lean=.3+.08*tap,head=(.4,-.25,0),
   hR=dict(p=(.34,.5,.72+.36*tap),hand='point',dir=(.3,.4,-1),z='top'),hL=dict(p=(-.28,.3,.9),hand='open',dir=(-.4,.3,.7),z='top'))
  A=[s.A('grandpa',gp,'gussa',(-3.55,-1.7),P+.4),s.A('pip8',{**chaunk(t),'head':(-.5,0,0)},'hairan',(-1.05,-.9),P-.65)]
  im=s.go(t,T,W,H,'schoolyard',(-4.5,-4.8,1.65),(-4.25,-4.62,1.6),(-2.75,-1.05,1.08),(-2.7,-1.05,1.1),50,A,[],'din')
  return FX.pop(im,*s.px((-3.15,-2.1,1.0)),t-.35,260)
 def s159(s,t,T,W,H): # l102 pip hears taps across yard
  A=[s.A('pip8',{**chaunk(t),'head':(-.55,.08,.06)},'hairan',(-1.05,-.9),P-.6,look=(-.8,-.1)),
     s.A('zara',s.zarafrozen(t),'dara',(-.2,-1.5),P+.3)]
  return s.go(t,T,W,H,'schoolyard',(-2.15,-3.9,1.5),(-2.02,-3.76,1.47),(-1.02,-.92,1.3),(-1.01,-.92,1.31),46,A,
   [s.cart.at((.45,-.95,.05*abs(S(t*10))),k=1.1)],'din',main='pip8',focus=2.9)
 def s160(s,t,T,W,H): # l103 two taps trust training, pip calm resolve
  q=khada(t);q.update(lean=.3,head=(.35,-.12,0),hL=dict(p=(-.28,.4,.98),hand='open',dir=(-.3,.4,.5),z='top'),
   hR=dict(p=(.28,.4,.98),hand='open',dir=(.3,.4,.5),z='top'))
  A=[s.A('pip8',q,'gussa',(-1.05,-.9),P-.3),s.A('grandpa',{**khada(t),'lean':.22,'head':(.4,-.18,0)},'shant',(-3.55,-1.7),P+.4)]
  return s.go(t,T,W,H,'schoolyard',(-2.5,-4.6,1.6),(-2.28,-4.44,1.56),(-1.55,-.95,1.12),(-1.5,-.95,1.14),50,A,
   [s.cart.at((.4,-.95,.05*abs(S(t*10))),k=1.1),s.egg.at((-1.38,-1.45,1.0),k=.95),s.egg.at((-0.72,-1.45,1.0),k=.95)],'din')
 def s161(s,t,T,W,H): # l104 pip runs straight toward cart
  A=[s.A('pip8',bhaag(t*2.7),'gussa',(-1.05+1.35*t,-.95),P/2+P-.25),s.A('zara',s.zarafrozen(t),'dara',(-.2,-1.5),P+.3),
     s.A('rocco',chaunk(t),'hairan',(1.6,-.4),P+.15)]
  return s.go(t,T,W,H,'schoolyard',(-2.9,-5.6,1.85),(-2.25,-5.45,1.8),(-.65,-.85,1.05),(-.25,-.85,1.07),52,A,
   [s.cart.at((.35,-.95,.05*abs(S(t*10))),k=1.12)],'din',roll=.04)
 def s162(s,t,T,W,H): # l105a rocco steps backward mouth open
  A=[s.A('rocco',{**dar(t),'lean':-.18,'head':(-.35,.08,0)},'hairan',(1.6+.35*t,-.35),P+.3,mouth='o'),
     s.A('pip8',bhaag(t*2.7),'gussa',(.25+.75*t,-.95),P/2+P-.25)]
  return s.go(t,T,W,H,'schoolyard',(-.7,-5.2,1.75),(-.35,-5.05,1.7),(.85,-.6,1.1),(1.05,-.6,1.12),52,A,
   [s.cart.at((.3,-.95,.04*abs(S(t*10))),k=1.12)],'din')
 def s163(s,t,T,W,H): # l105b rocco face shock close
  A=[s.A('rocco',{**dar(t+1),'lean':-.15,'head':(-.3,.1,.06)},'hairan',(1.95,-.35),P+.3,mouth='o',eyes='wide')]
  return s.go(t,T,W,H,'schoolyard',(.95,-3.55,1.52),(1.1,-3.4,1.5),(1.92,-.33,1.34),(1.92,-.33,1.35),46,A,
   [s.cart.at((.3,-.95,.04),k=1.1)],'din',main='rocco',focus=3.1)
 def s164(s,t,T,W,H): # l106 zara shaking hand toward pip
  q=s.zarafrozen(t);q.update(hR=dict(p=(.42,.42,1.25+.06*S(t*13)),hand='open',dir=(.6,.5,.4),z='top'),head=(-.45,0,.06))
  A=[s.A('zara',q,'dara',(-.2,-1.5),P+.05),s.A('pip8',bhaag(t*2.7),'gussa',(.95+.45*t,-.95),P/2+P-.3)]
  return s.go(t,T,W,H,'schoolyard',(-1.7,-5.0,1.65),(-1.42,-4.85,1.6),(.15,-.95,1.08),(.3,-.95,1.1),50,A,
   [s.cart.at((.28,-.95,.04*abs(S(t*10))),k=1.12)],'din')
 def s165(s,t,T,W,H): # l107a cart heavier than gas bottle: pip reaches cart
  q=blend(bhaag(t*2.6),dhakka(t),E3(min(1,t/T)));q['string']=.6*S(t*9)
  A=[s.A('pip8',q,'thaka',(1.35-.55*E3(min(1,t/T)),-.98),P/2+P-.15),s.A('zara',s.zarafrozen(t),'dara',(-.2,-1.5),P+.3)]
  return s.go(t,T,W,H,'schoolyard',(-0.55,-5.85,2.1),(-0.27,-5.69,2.05),(.35,-.9,1.05),(.42,-.9,1.07),52,A,
   [s.cart.at((.25,-.95,.04*abs(S(t*10))*(1-t/T)),k=1.15),s.gas.at((-2.6,-1.9,.02),k=.75)],'din',roll=.035)
 def s166(s,t,T,W,H): # l107b hands touch cart, dust, shake
  q=dhakka(t);q['string']=.5*S(t*9)
  A=[s.A('pip8',q,'thaka',(.72,-.98),P/2+P-.12),s.A('zara',s.zarafrozen(t),'dara',(-.2,-1.5),P+.3)]
  im=s.go(t,T,W,H,'schoolyard',(-1.15,-4.9,1.55),(-.92,-4.76,1.51),(.45,-.92,1.0),(.5,-.92,1.02),50,A,
   [s.cart.at((.22,-.95,.02),k=1.15),dhool([((-.35+.3*i,-1.55,.14+.1*abs(S(i+t*3))),.15+.05*i) for i in range(5)])],'din')
  return FX.zoomblur(im,W*.55,H*.5,.05*out(t/.35,4)*(1-t/T))
 def s167(s,t,T,W,H): # l108a melons twenty kilos rolling weight
  q=dhakka(t);q['string']=.45*S(t*8)
  A=[s.A('pip8',q,'thaka',(.68,-.98),P/2+P-.12),s.A('rocco',chaunk(t),'hairan',(2.1,-.35),P+.25)]
  return s.go(t,T,W,H,'schoolyard',(-.85,-4.7,.95),(-.62,-4.56,.98),(.55,-.92,.82),(.6,-.92,.85),50,A,
   [s.cart.at((.18,-.95,.015),k=1.18)],'din')
 def s168(s,t,T,W,H): # l108b cart slows, zara safe behind pip
  q=dhakka(t);q['string']=.35*S(t*7)
  A=[s.A('pip8',q,'thaka',(.64,-.98),P/2+P-.12),s.A('zara',{**dar(t),'lean':.15},'hairan',(-.2,-1.5),P+.25),
     s.A('kid1',taali(t),'khush',(-3.7,.9),P+.3),s.A('kid2',taali(t+1),'khush',(3.9,1.0),P-.3)]
  return s.go(t,T,W,H,'schoolyard',(-2.3,-6.2,2.25),(-2.0,-6.0,2.16),(.05,-.7,1.08),(.12,-.7,1.1),54,A,
   [s.cart.at((.15,-.95,.01),k=1.15)],'din')
 def s169(s,t,T,W,H): # l109 soft egg hands stop it safely close
  q=dhakka(t);q.update(head=(.25,-.18,0),hL=dict(p=(-.3,.5,1.02),hand='flat',dir=(-.2,.6,.2),z='top'),
   hR=dict(p=(.3,.5,1.02),hand='flat',dir=(.2,.6,.2),z='top'))
  A=[s.A('pip8',q,'shant',(.62,-.98),P/2+P-.2),s.A('zara',{**khada(t),'lean':.18,'head':(-.3,-.1,0)},'pyaar',(-.2,-1.5),P+.2)]
  im=s.go(t,T,W,H,'schoolyard',(-.95,-4.15,1.35),(-.75,-4.02,1.32),(.35,-.95,1.02),(.4,-.95,1.04),48,A,
   [s.cart.at((.12,-.95,.008),k=1.16)],'din',focus=3.4)
  return FX.sparkle(im,*s.px((.55,-1.55,1.1)),90,.55)
 def s170(s,t,T,W,H): # l110 grandpa points chart level ten
  gp=ishara((.45,.3,.8),'R',t);gp.update(lean=.28,head=(.4,-.12,0))
  q=dhakka(t);q.update(head=(-.45,-.05,0))
  A=[s.A('grandpa',gp,'khush',(-3.55,-1.7),P+.35),s.A('pip8',q,'hairan',(.62,-.98),P/2+P-.45),
     s.A('zara',{**khada(t),'lean':.15},'khush',(-.2,-1.5),P+.25),s.A('rocco',{**kamar(t),'lean':.12},'hairan',(2.1,-.35),P+.25)]
  im=s.go(t,T,W,H,'schoolyard',(-2.7,-6.6,2.45),(-2.35,-6.35,2.34),(-.55,-.75,1.12),(-.42,-.75,1.15),54,A,
   [s.cart.at((.12,-.95,.008),k=1.15),s.pages[10].at((-2.75,-2.25,1.25),Rz(-.04),2.0)],'din')
  return FX.pop(im,*s.px((-2.75,-2.6,1.45)),t-.3,340)
 def s171(s,t,T,W,H): # tail: crowd cheers, pip egg hands on stopped cart
  q=dhakka(t);q.update(head=(-.2,.08,.05))
  A=[s.A('pip8',q,'khush',(.62,-.98),P/2+P-.35),s.A('zara',khushi(t*1.3),'hasna',(-.2,-1.5),P+.25),
     s.A('grandpa',{**taali(t*1.5),'lean':.18},'khush',(-3.55,-1.7),P+.35),s.A('rocco',{**taali(t),'lean':.12},'hairan',(2.1,-.35),P+.25)]+s.crowd(t)
  return s.go(t,T,W,H,'schoolyard',(-2.5,-7.0,2.7),(-2.15,-6.75,2.6),(-.35,-.6,1.12),(-.22,-.6,1.15),56,A,
   [s.cart.at((.12,-.95,.008),k=1.15),s.pages[10].at((-2.75,-2.25,1.25),Rz(-.04),1.9)],'din')
MUSIC=dict(raag='khamaj',sa=50,tempo=122,seed=NAAM,motif=[(0,.5),(2,.5),(4,1),(7,.5),(5,.5),(4,1),(2,1)])
MIX=dict(sangeet=-15,asar=-16,fade_in=2.5,fade_out=3)
def music(M):
 M.bed('rahasya',0,25,.45,.65);M.bed('masti',25,75,.5,.7);M.bed('samjhao',75,125,.5,.65);M.bed('masti',125,175,.55,.75);M.bed('pyaar',175,210,238.55,.6);M.bed('tanav',210,238.55,.55,.85)
 for t in(8,32,68,105,145,190,225):M.hit(t,.45)
def sound(A):
 A.amb('crowd-1',0,55,.035,0,200,2400);A.amb('bird-1',55,150,238.55,.3);A.amb('wind-1',150,238.55,.04,0,80,900)
 for t in(8,32,68,105,145,190,225):A('pop-1',t,.45,0,.55)
 A.whoosh(160,.7,300,1700,.7,.28);A.whoosh(228,1.2,250,1600,.75,.3);A('gasp-1',232,.25,-.3);A('ding-1',70,.15);A('ding-1',190,.15)
 for t in(2.6,5,12,15,18,21,25,25.4,29,34,41,49,52,55,58,62,62.4,66,70,76,80,82,84,87,90,95,104,112,118,122,128,134,140,144,148,152,160,166,172,178,183,187,194,198,202,208,212,215,218,221,224,224.4,228,231,236):
  A('pop-1',t,.32,0,.5)
 for t in(25,62,101,224):
  A('ding-1',t,.12);A('ding-1',t+.4,.12)
