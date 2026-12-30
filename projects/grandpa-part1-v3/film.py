"""Grandpa Part1 v3 fix round: rabbits low, props hand-size, chart pictures, cart wheels, framing, leaves, bench, Pip faces."""
from engine.studio import *
NAAM='grandpa-part1-v3'
LINES=[['l001', 'You are newborn Pip, lying on your blue blanket.'], ['l002', 'Grandpa holds his stopwatch. Three point five seconds.'], ['l003', 'Nobody else in the room notices his quiet smile.'], ['l004', 'Why would a newborn need timing, Pip?'], ['l005', 'Grandpa writes the number inside a small red notebook.'], ['l006', 'At six months old, plush rabbits land around you.'], ['l007', 'One rabbit lands beside you. You reach softly.'], ['l008', 'The second rabbit lands near the blanket edge.'], ['l009', 'Then a third rabbit drops by your feet.'], ['l010', 'The third rabbit rests near your feet.'], ['l011', 'Grandpa claps twice beside your blanket: tap, tap.'], ['l012', 'Remember those two taps, because they will matter later.'], ['l013', 'At age one, two plush rabbits land together.'], ['l014', 'One lands fast on your left side.'], ['l015', 'The other lands low on your right side.'], ['l016', 'Both rabbits stay close. No looking away.'], ['l017', 'Your tiny hands stay soft, loose, and relaxed.'], ['l018', 'Grandpa whispers, "Egg hands, Pip, soft hands always."'], ['l019', 'Can hands that soft ever become truly strong?'], ['l020', 'Grandpa already knows, but he keeps his secret.'], ['l021', 'At age five, your secret training hides inside chores.'], ['l022', 'Grandpa lowers an empty bucket deep into the well.'], ['l023', 'You pull the rope. The bucket climbs slowly.'], ['l024', 'The bucket rises. Heavy. Cold water sloshing.'], ['l025', 'Red strawberries float on the cold water.'], ['l026', 'A carp splashes up inside the bucket.'], ['l027', 'You lift five kilograms and still keep smiling.'], ['l028', 'Grandpa taps the well stones twice: tap, tap.'], ['l029', '"Every new subscriber adds one kilogram, Pip," he says.'], ['l030', 'Wait, subscribers can make your bucket heavier somehow?'], ['l031', 'Tap subscribe now, and Pip lifts even more.'], ['l032', 'Each kilogram makes the next pull a little harder.'], ['l033', 'At age six, breakfast quietly becomes your training ground.'], ['l034', 'Grandpa sends your pancake plate across the table.'], ['l035', 'The plate lands safely in your hands.'], ['l036', 'Your spoon lands beside the plate.'], ['l037', 'A full glass of milk tips toward you.'], ['l038', 'You steady the glass without spilling one drop.'], ['l039', 'Then three eggs roll quickly across the table.'], ['l040', 'You stop every egg. Soft fingers. Careful.'], ['l041', 'Not one thin shell cracks during breakfast today.'], ['l042', '"Egg hands," Grandpa says, nodding with quiet pride.'], ['l043', 'A blob of jam lands on his nose.'], ['l044', 'He tastes it slowly, pretending to look serious.'], ['l045', 'You laugh so hard the pancakes start shaking.'], ['l046', 'Strong and gentle can live in same hands.'], ['l047', 'At age seven, fallen leaves cover the whole yard.'], ['l048', 'Your broom feels heavier. Strangely heavier.'], ['l049', 'Hidden stones are packed inside the hollow broom handle.'], ['l050', 'Grandpa secretly added two kilograms during the winter.'], ['l051', 'You sweep the leaves faster than you did yesterday.'], ['l052', 'The leaf pile grows into a rustling mountain.'], ['l053', 'Then the empty gas bottle needs moving outside.'], ['l054', 'It weighs twelve kilograms, even without any gas.'], ['l055', 'The bottle stays in front, knees bent carefully.'], ['l056', 'Step by step. Careful steps. Across.'], ['l057', 'Grandpa pretends to nap, eyes closed tight.'], ['l058', 'His red notebook peeks out from his pocket.'], ['l059', 'That notebook again, Pip, what is inside it?'], ['l060', 'At age eight, the bakery run finally begins.'], ['l061', 'Three kilometres stand between you and warm bread.'], ['l062', 'Grandpa clicks his stopwatch and asks, "Ready, Pip?"'], ['l063', 'You sprint past houses. Dogs bark loudly.'], ['l064', 'The postman waves at you from his scooter.'], ['l065', 'His parcel slides sideways toward the busy road.'], ['l066', 'You overtake the scooter. Catch the parcel.'], ['l067', '"How did you do that?" the postman shouts.'], ['l068', 'You hand back the parcel and keep running.'], ['l069', 'The bakery door opens and its bell rings.'], ['l070', 'Fourteen minutes exactly, a brand new personal record.'], ['l071', 'You carry warm bread home, dropping zero crumbs.'], ['l072', 'That night, you lie awake and cannot sleep.'], ['l073', 'His red training chart hangs on the wall.'], ['l074', 'You lean close and read every line.'], ['l075', 'The first line says newborn timing, three point five.'], ['l076', 'The next line says rabbits at six months.'], ['l077', 'Every ordinary chore has a secret level number.'], ['l078', 'Sweeping leaves was already Level Four training, Pip.'], ['l079', 'The well bucket was only Level Three.'], ['l080', 'Breakfast catching reached Level Five without you knowing.'], ['l081', 'The bakery run pushed you to Level Six.'], ['l082', 'Wait, Grandpa planned every single day for years?'], ['l083', 'A blue marble rolls beside the wall chart.'], ['l084', 'It stops near your shoe, perfectly still.'], ['l085', 'Grandpa stands in the doorway, smiling at you.'], ['l086', '"Tomorrow, your school will see Level Seven," he says.'], ['l087', 'Next morning, the schoolyard buzzes with excited voices.'], ['l088', 'Rocco lifts a bench. Heavy bench. Crowd gasps.'], ['l089', 'Everyone at school calls him the Strongest Kid.'], ['l090', 'He points one thick finger straight at you.'], ['l091', '"Tiny Pip cannot lift anything heavy," Rocco laughs.'], ['l092', 'Your fingers remember that first newborn timing.'], ['l093', 'You squeeze the blue marble gently in your pocket.'], ['l094', 'Egg hands, Pip, never angry hands, remember that.'], ['l095', 'Rocco drops the bench and dust flies everywhere.'], ['l096', 'Before you can answer, loud brakes screech nearby.'], ['l097', 'A runaway cart rolls toward the school gate.'], ['l098', 'Zara stands frozen beside the school gate.'], ['l099', 'Wooden crates bounce while the wheels spin wildly.'], ['l100', 'Everyone screams, but nobody else moves forward.'], ['l101', 'Grandpa taps the fence twice: tap, tap.'], ['l102', 'You hear those two taps across the yard.'], ['l103', 'Two taps means trust your training, Pip.'], ['l104', 'You run straight toward the rolling cart.'], ['l105', 'Rocco steps backward with his mouth wide open.'], ['l106', 'Zara reaches one shaking hand toward you.'], ['l107', 'The cart weighs far more than twelve kilograms.'], ['l108', 'Melons inside add twenty kilograms of rolling weight.'], ['l109', 'Can your soft egg hands stop it safely?'], ['l110', 'Grandpa points to the chart. Level Ten.']]
PLANTS={'two taps':('l011','l101'),'egg hands':('l018','l109'),'newborn timing':('l001','l092'),'blue marble':('l083','l093'),'red':('l005','l110')}
NIYAM=dict(shot=(1.,2.6),jumla=9,raftar=(200,235),sfx_min=40,sfx_shuru=4)
SHOTS=[('l001', 1.167), ('l001', 2.184), ('l002', 3.4635), ('l002', 4.813), ('l003', 5.9375), ('l003', 7.132), ('l004', 9.073), ('l005', 10.3995), ('l005', 11.676), ('l006', 12.9295), ('l006', 14.133), ('l007', 15.403), ('l007', 16.623), ('l008', 17.8245), ('l008', 18.976), ('l009', 20.787), ('l010', 22.641), ('l011', 23.8065), ('l011', 24.922), ('l012', 26.175), ('l012', 27.378), ('l013', 28.634), ('l013', 29.84), ('l014', 31.688), ('l015', 33.496), ('l016', 35.426), ('l017', 36.795500000000004), ('l017', 38.115), ('l018', 39.5355), ('l018', 40.906), ('l019', 42.1215), ('l019', 43.287), ('l020', 45.235), ('l021', 46.5385), ('l021', 47.792), ('l022', 48.9735), ('l022', 50.105), ('l023', 52.101), ('l024', 53.348), ('l024', 54.545), ('l025', 56.348), ('l026', 58.155), ('l027', 60.188), ('l028', 61.3945), ('l028', 62.551), ('l029', 63.8285), ('l029', 65.056), ('l030', 66.247), ('l030', 67.268), ('l031', 68.54599999999999), ('l031', 69.654), ('l032', 70.87049999999999), ('l032', 72.037), ('l033', 73.4825), ('l033', 74.878), ('l034', 76.773), ('l035', 78.478), ('l036', 80.207), ('l037', 81.796), ('l038', 83.712), ('l039', 85.674), ('l040', 86.888), ('l040', 88.052), ('l041', 90.063), ('l042', 91.2635), ('l042', 92.414), ('l043', 94.201), ('l044', 95.2715), ('l044', 96.292), ('l045', 98.282), ('l046', 100.253), ('l047', 101.4205), ('l047', 102.538), ('l048', 103.793), ('l048', 104.998), ('l049', 106.319), ('l049', 107.59), ('l050', 108.7825), ('l050', 109.925), ('l051', 111.865), ('l052', 113.09100000000001), ('l052', 114.267), ('l053', 115.335), ('l053', 116.353), ('l054', 117.6015), ('l054', 118.8), ('l055', 120.747), ('l056', 121.99549999999999), ('l056', 123.194), ('l057', 125.196), ('l058', 126.968), ('l059', 128.98), ('l060', 130.12099999999998), ('l060', 131.212), ('l061', 132.4), ('l061', 133.418), ('l062', 134.6855), ('l062', 135.783), ('l063', 136.872), ('l063', 137.911), ('l064', 139.725), ('l065', 140.898), ('l065', 142.021), ('l066', 143.863), ('l067', 145.663), ('l068', 147.53), ('l069', 149.459), ('l070', 150.6455), ('l070', 151.782), ('l071', 153.1035), ('l071', 154.175), ('l072', 155.41899999999998), ('l072', 156.613), ('l073', 158.329), ('l074', 160.157), ('l075', 161.35), ('l075', 162.493), ('l076', 164.515), ('l077', 165.6925), ('l077', 166.82), ('l078', 168.0385), ('l078', 169.207), ('l079', 171.11), ('l080', 172.35750000000002), ('l080', 173.555), ('l081', 175.536), ('l082', 176.8545), ('l082', 178.123), ('l083', 180.149), ('l084', 182.012), ('l085', 183.928), ('l086', 185.1775), ('l086', 186.377), ('l087', 187.663), ('l087', 188.899), ('l088', 190.2015), ('l088', 191.454), ('l089', 192.60899999999998), ('l089', 193.714), ('l090', 195.66), ('l091', 196.8875), ('l091', 198.065), ('l092', 200.076), ('l093', 202.133), ('l094', 203.4295), ('l094', 204.676), ('l095', 205.739), ('l095', 206.752), ('l096', 208.0045), ('l096', 209.207), ('l097', 211.107), ('l098', 212.951), ('l099', 214.0815), ('l099', 215.162), ('l100', 216.35), ('l100', 217.488), ('l101', 219.462), ('l102', 221.166), ('l103', 223.044), ('l104', 224.788), ('l105', 225.99450000000002), ('l105', 227.151), ('l106', 229.111), ('l107', 230.175), ('l107', 231.189), ('l108', 232.44549999999998), ('l108', 233.652), ('l109', 235.585), ('l110', 237.554), ('l110', 239.65)]
TYPES=['wide', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'wide', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'wide', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'wide', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'wide', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'wide', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'wide', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'wide', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'insert', 'face', 'med', 'face', 'insert', 'face', 'med', 'med', 'face']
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
  x=-1.7+(i%11)*.34+.07*math.sin(i*2.7); y=-1.0+(i//11)*.42+.06*math.cos(i*1.9)
  pile=max(0.,1-abs(x-.75)/.85)*max(0.,1-abs(y+.55)/.6)
  z=.035+.30*pile*pile+.012*(i%3)
  c=('#e8a94e','#d96c2c','#c94f2c','#e8c85a')[i%4]
  T.ball(x,y,z,.078,c,sub=2,sq=(1.45,.62,.42))
  T.ball(x+.03,y+.01,z+.022,.052,c,sub=2,sq=(1.3,.6,.45))
  T.tube([(x-.10,y,z+.014),(x+.11,y+.015*math.sin(i),z+.014)],.006,'#8a4a1c',5)
 return T
def scooter():
 T=Thing();T.box(0,0,.42,1.15,.34,.30,'#38a8ff',bevel=.06);T.box(-.25,0,.68,.55,.30,.12,'#33405e',bevel=.03)
 T.tube([(.55,0,.45),(.72,0,.95)],.035,'#33405e',8);T.tube([(.72,-.28,.98),(.72,.28,.98)],.03,'#33405e',8)
 T.ball(.62,-.30,.98,.07,'#ffd23a',sub=2);return T
def wheel():
 return pahiya(.23,.07)

class Kahani(Film):
 cuts=[(f's{i+1:03d}',x[1]) for i,x in enumerate(SHOTS)];END=239.65
 def people(s):
  s.rabbit,s.notebook,s.watch,s.bucket,s.carp,s.egg,s.broom,s.gas,s.parcel,s.bread,s.marble,s.cart,s.bench=rabbit(),notebook(),stopwatch(),bucket(),carp(),egg(),broom(),gas(),parcel(),bread(),marble(),cart(),bench()
  s.blanket,s.finger,s.well,s.plate,s.spoon,s.milk,s.jam,s.ropeu,s.splash,s.table,s.leaves,s.scooter,s.wheel=blanket(),finger(),well(),plate(),spoon(),milk(),jam(),rope_unit(),splash(),table(),leaves(),scooter(),wheel()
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

 def stage_at(s,n,t):
  """returns place,light,actors,props,pip_head,gp_head,prop_focus"""
  def A(name,pose,mood,pos,ang=P-.25):
   # continuous life: bob + head sway, no static pose
   if isinstance(pose,dict):
    pose=dict(pose); hip=list(pose.get('hip',(0,0,0))); hip[2]+= .018*abs(S(t*3.1)); hip[0]+=.012*S(t*2.3); pose['hip']=tuple(hip)
    hd=list(pose.get('head',(0,0,0))); hd[0]+=.07*S(t*1.9); hd[2]+=.05*S(t*1.4); pose['head']=tuple(hd)
   return (name,pose,face(mood,blink=blink(t)),pos,ang)
  # 1 HOOK
  if n<=5:
   u=clamp01(t/11.7); gx=1.7-1.05*E3(clamp01(t/3)); lean=E3(clamp01((t-2.5)/1.5))
   gp=chal(t*1.2,.9) if t<3 else pakad((-.05,.52,1.02),t,two=False)
   if t>=3: gp.update(lean=.5*lean,head=(.1*S(t*1.7),-.36*lean,.06*S(t*1.3)),hL=dict(p=(-.3,.36,.8+.09*S(t*2.6)),hand='open',dir=(-.4,.4,.7),z='top'))
   baby=leta(t); baby.update(hL=dict(p=(-.27,.12,.74+.17*S(t*5.4)),hand='open'),hR=dict(p=(.27,.12,.74+.17*S(t*5.4+P)),hand='open'),
     fL=dict(p=(-.14,.32,.32+.22*max(0,S(t*5.4+1))),pitch=-.6),fR=dict(p=(.14,.32,.32+.22*max(0,S(t*5.4+1+P))),pitch=-.6))
   actors=[A('pip0',baby,'khush',(-.75,-1.55,.36),P-.55),A('grandpa',gp,'khush',(gx,-.85),P+.15),
           A('mom',chal(t,.7) if t<8 else taali(t),'pyaar',(-2.2+.5*E3(clamp01(t/8)),-.1),P-.35)]
   wx,wy,wz=gx-.42,-1.38,.98+.2*lean+.03*S(t*6)
   props=[s.blanket.at((-.75,-1.62,.10+.012*S(t*5.4)),k=1.25),s.watch.at((wx,wy,wz),Rx(-.15+.1*S(t*3)),1.5),
          s.finger.at((-.28,-1.72,.62+.05*S(t*2.2)),Rz(-.2),1.15)]
   if t>8.8: props.append(s.notebook.at((gx-.55,-1.45,.8+.04*S(t*3)),Rz(-.15*S(t*2))@Rx(-.3),1.35))
   return 'ghar','ghar_din',actors,props,(-.75,-1.55,.95),(gx,-.85,1.62),(wx,wy,wz)
  # 2 RABBITS
  if n<=20:
   u=clamp01((t-11.7)/33.5)
   q=baitha(t,.30); q.update(lean=.24+.1*S(t*2.2),hR=dict(p=(.32,.44,.55+.14*S(t*3.4)),hand='open',dir=(.4,.5,.6),z='top'),
                             hL=dict(p=(-.30,.32,.48+.14*S(t*3.4+P)),hand='open',dir=(-.4,.4,.6),z='top'))
   clap=max(0,S(t*5.2))**2
   gp=khada(t); gp.update(lean=.18,head=(.06*S(t*1.6),-.14,0),
     hL=dict(p=(-.14-.20*clap,.48,1.12),hand='flat',dir=(.4,.3,.8),z='top'),
     hR=dict(p=(.14+.20*clap,.48,1.12),hand='flat',dir=(-.4,.3,.8),z='top'))
   actors=[A('pip1',q,'hairan' if n<17 else 'khush',(-.65,-.85,.30)),A('grandpa',gp,'khush',(.95,-.55),P+.12)]
   # rabbits travel arcs repeating every ~2.3s, land hands/feet
   props=[s.blanket.at((-.65,-.95,.05),k=1.3)]
   for i,(tx,ty,tz) in enumerate([(-1.12,-1.30,.30),(-.18,-1.30,.30),(-.65,-1.52,.20)]):
    ph=((t-11.7)/2.3+i*.33)%1; e=E3(min(1,ph*1.15)); arc=S(min(1,ph*1.15)*P)
    x=.62+(tx-.62)*e; y=-1.02+(ty+1.02)*e; z=.72+(tz-.72)*e+.20*arc
    props.append(s.rabbit.at((x,y,z),Rz(.35*S(t*4+i)),.68))
   if n>=17:
    props=[s.blanket.at((-.65,-.95,.05),k=1.3),s.egg.at((-1.00,-1.28,.58+.04*S(t*3)),k=1.15),s.egg.at((-.30,-1.28,.58+.04*S(t*3+P)),k=1.15),props[3]]
   return 'ghar','ghar_din',actors,props,(-.65,-.85,1.05),(.95,-.55,1.62),(-.65,-1.4,.45)
  # 3 WELL
  if n<=32:
   u=clamp01((t-45.2)/27); bz=-.25+1.45*E3(u)+.05*S(t*3.4); pull=S(t*2.5)
   pip=dict(hip=(.02*S(t*2.5),-.10-.08*pull,-.16-.04*abs(pull)),lean=-.36-.17*pull,head=(.06*S(t*2.5),-.1,.05*S(t*1.8)),
     hL=dict(p=(-.06,.48+.14*pull,.90+.08*pull),hand='fist',dir=(0,1,.2),z='top'),
     hR=dict(p=(.07,.36+.14*S(t*2.5+P),.88+.08*S(t*2.5+P)),hand='fist',dir=(0,1,.2),z='top'),
     fL=dict(p=(-.15,.38,0),pitch=-.4),fR=dict(p=(.15,-.12,0),pitch=.25),squash=1+.02*pull)
   tap=max(0,S(t*5))**3
   gp=khada(t); gp.update(lean=.18+.12*tap,head=(.08*S(t*1.6),-.12,0),
     hR=dict(p=(.30,.50,.68+.32*tap),hand='point',dir=(-.4,.4,-1),z='top'),
     hL=dict(p=(-.28,.24,.82+.06*S(t*2.2)),hand='open',dir=(-.4,.3,.8),z='top'))
   actors=[A('pip5',pip,'hairan' if 26<=n<=30 else 'khush',(-1.35,-1.05),P-.55),A('grandpa',gp,'khush',(1.5,-.55),P+.25)]
   bx,by=.30,-.72
   props=[s.well.at((.30,.55,0),k=1.05),s.bucket.at((bx+.03*S(t*3.4),by,bz),Rz(.05*S(t*3.4)),1.1),
          rope_between((bx,by,bz+.92),(-1.02,-1.34,.88+.05*pull),s.ropeu),
          rope_between((bx,by,bz+.92),(.30,-.02,2.12),s.ropeu)]
   if n>=25:
    cu=((t-54)/3.2)%1; arc=S(cu*P)
    props.append(s.carp.at((bx-.3*cu,by-.2,bz+.60+.8*arc),Rz(.5+1.7*cu),.75))
    props.append(s.splash.at((bx,by,bz+.52),k=.85+.95*arc))
   return 'padosi','din',actors,props,(-1.35,-1.05,1.28),(1.5,-.55,1.66),(bx,by,bz+.45)
  # 4 BREAKFAST
  if n<=46:
   u=clamp01((t-72.1)/28.2)
   pip=pakad((.25,.38,.92),t); pip.update(lean=.22+.08*S(t*2.6),head=(.08*S(t*2),-.08,.05*S(t*1.5)))
   gp=bol(t); gp.update(lean=.20,head=(.08*S(t*1.8),-.1,.06*S(t*1.3)))
   actors=[A('pip6',pip,'hairan' if n<43 else 'hasna',(-1.05,-1.15)),A('grandpa',gp,'hasna' if n>=43 else 'khush',(.95,-.15),P+.18)]
   props=[s.table.at((0,-.45,0),k=1.0)]
   # plate slides back/forth across table continuously, spoon flips, eggs roll
   ph=((t-72.1)/2.6)%1; px=.75-1.75*E3(ph); pz=.86+.22*S(ph*P)
   props.append(s.plate.at((px,-1.05,pz),Rx(.15*S(t*4)),.78))
   props.append(s.spoon.at((px-.38,-1.14,.88+.16*abs(S(t*3.2))),Rx(.9*S(t*3.2)),.82))
   props.append(s.milk.at((-.38+.08*S(t*2.4),-1.06,.80),Rz(.10*S(t*2.4)),.78))
   for i in range(3):
    ex=.65-1.55*(((t-72.1)/2.2+i*.18)%1)
    props.append(s.egg.at((ex,-.80,.86),Rx(t*4+i),1.05))
   if n>=43: props.append(s.jam.at((.91,-.62,1.42+.03*S(t*5)),k=1.15))
   return 'ghar','ghar_din',actors,props,(-1.05,-1.15,1.38),(.95,-.15,1.66),(px,-1.05,pz)
  # 5 LEAVES + GAS
  if n<=59:
   u=clamp01((t-100.3)/28.7)
   if n<=52:
    sweep=S(t*2.8)
    pip=chal(t*1.1,.8); pip.update(lean=.34+.1*sweep,head=(.06*S(t*2),-.22,.08*sweep),
      hL=dict(p=(-.22,.42,.78+.1*sweep),hand='fist',dir=(.3,.4,-.6),z='top'),
      hR=dict(p=(.24,.30,.62-.1*sweep),hand='fist',dir=(-.3,.4,-.6),z='top'))
    px=-1.2+1.9*u
    actors=[A('pip7',pip,'thaka',(px,-.85)),A('grandpa',khada(t),'khush',(1.75,-.2),P+.15)]
    props=[s.leaves.at((.15*S(t*2.8),-.75,0),k=1.25),
           s.broom.at((px+.35*S(t*2.8),-1.25,.02),Rz(.5*S(t*2.8)),1.15)]
    return 'padosi','din',actors,props,(px,-.85,1.48),(1.75,-.2,1.66),(px,-1.25,.4)
   prog=clamp01((t-114.3)/14.7); px=-1.45+2.3*prog
   q=chal(t*1.8); q.update(hip=(0,-.05,-.34),lean=.42,hL=dict(p=(-.25,.46,.60),hand='hold',dir=(.5,.3,.4),z='top'),
                           hR=dict(p=(.25,.46,.60),hand='hold',dir=(-.5,.3,.4),z='top'))
   nap=so(t); nap.update(head=(.45,-.5,.35),lean=.32)
   actors=[A('pip7',q,'thaka',(px,-.85)),A('grandpa',nap if n>=57 else khada(t),'neend' if n>=57 else 'khush',(1.85,-.1),P+.15)]
   props=[s.gas.at((px,-1.30,.06+.03*abs(S(t*3.6))),Rz(.04*S(t*3.6)),.72)]
   if n>=58: props.append(s.notebook.at((1.62,-.52,.78+.03*S(t*3)),Rz(-.2),1.2))
   return 'padosi','din',actors,props,(px,-.85,1.42),(1.85,-.1,1.62),(px,-1.30,.5)
  # 6 BAKERY RUN
  if n<=71:
   u=clamp01((t-129)/25.2); px=-2.6+4.6*u; sx=-.6+3.4*u
   actors=[A('pip8',bhaag(t*2.4),'khush',(px,-1.05),P/2+.25),
           A('postman',pakad((0,.4,.95),t),'hairan' if n>=65 else 'khush',(sx,-.35),P/2+.2),
           A('grandpa',taali(t*1.3),'khush',(-3.3,.5),P+.2)]
   props=[s.scooter.at((sx,-.42,.06+.03*abs(S(t*9))),Rz(-.03*S(t*9)),1.05),
          s.wheel.at((sx-.52,-.62,.23),Ry(-sx/.23)),s.wheel.at((sx+.58,-.62,.23),Ry(-sx/.23))]
   # parcel slides off, arcs to Pip hands, back
   ph=clamp01((t-139.8)/7.5); arc=S(ph*P)
   props.append(s.parcel.at((sx-.4+(px-sx+.4)*E3(ph),-.85,1.05+.55*arc),Rz(.8*ph),1.05))
   if n>=69: props.append(s.bread.at((px+.35,-1.35,1.05+.04*S(t*6)),k=1.15))
   if n==62: props.append(s.watch.at((-3.0,-.05,1.35+.03*S(t*6)),Rx(-.15),1.5))
   return 'bazaar','din',actors,props,(px,-1.05,1.62),(sx,-.35,1.66),(px,-1.1,1.0)
  # 7 CHART NIGHT
  if n<=86:
   lvl={72:1,73:1,74:1,75:1,76:2,77:3,78:4,79:3,80:5,81:6,82:6,83:6,84:6,85:7,86:7}.get(n,6)
   q=pakad((.32,.40,.90),t); q.update(lean=.26+.07*S(t*2.2),side=.18,head=(.3,-.18,.06*S(t*1.6)))
   px=-1.15+.55*clamp01((t-154.2)/18)
   actors=[A('pip8',q,'soch' if n<85 else 'hairan',(px,-.75))]
   props=[s.pages[lvl].at((.38,-.42,1.22+.03*S(t*2.4)),Rz(-.04*S(t*1.8)),1.75)]
   if n>=83:
    mx=.55-1.25*clamp01((t-178.2)/4.5)
    props.append(s.marble.at((mx,-1.42,.03),Ry(-mx/.09),2.2))
   if n>=85:
    actors.append(A('grandpa',ishara((-.4,.35,.9),'R',t),'khush',(1.75,-.3),P+.12))
   return 'ghar','ghar_raat',actors,props,(px,-.75,1.62),(px,-.75,1.62),(.45,-.35,1.18)
  # 8 SCHOOL + CART
  u=clamp01((t-186.4)/52.1)
  cartx=4.2-3.1*clamp01((t-208)/24)**1.25
  if t>232: cartx=1.1-.35*E3(clamp01((t-232)/6.5))
  bounce=.07*abs(S(t*9.5))*(1-clamp01((t-232)/5))
  pu=clamp01((t-222.5)/10.5); pipx=-2.5+2.35*E3(pu)
  if t<222.5: pip=chaunk(t) if n>=96 else pakad((.3,.38,.9),t); heading=P-.3; pipx=-1.55+.4*S(t*.7)
  elif t<232: pip=bhaag(t*2.4); heading=P/2+.5
  else:
   pip=blend(bhaag(t*2.4),dhakka(t),E3(clamp01((t-232)/.8))); pip['string']=.6*S(t*9)
   pipx=cartx-1.25; heading=P/2
  zara=dar(t); zara.update(hL=dict(p=(-.36,.18,1.46+.08*S(t*11)),hand='open',dir=(-.5,.3,1),z='top'),
                           hR=dict(p=(.36,.18,1.46+.08*S(t*11+P)),hand='open',dir=(.5,.3,1),z='top'),
                           hip=(.014*S(t*23),-.05,-.05))
  rocco=uthao(.8,t) if n in(88,89) else (ishara((-.5,.3,.8),'R',t) if n in(90,91) else chaunk(t))
  actors=[A('pip8',pip,'dara' if 96<=n<110 else 'hairan',(pipx,-1.25),heading),
          A('zara',zara,'dara',(-.35,-1.55),P+.3) if n>=96 else A('kid2',taali(t*1.5),'khush',(-.35,-1.55),P+.3),
          A('rocco',rocco,'ghamand' if n<95 else 'hairan',(1.9,-.55),P+.2),
          A('kid1',taali(t*1.4),'khush',(-3.4,.6),P+.25),
          A('kid2',taali(t*1.4+1),'hasna',(3.6,.7),P-.25)]
  if n>=101: actors.append(A('grandpa',taali(t*1.6),'khush',(-3.2,-.4),P+.2))
  props=[]
  if n<96:
   props=[s.bench.at((1.9,-1.12,.78+.28*abs(S(t*2.2))) if n in(88,89) else (3.05,-.95,.02),Rz(.05*S(t*3)),1.0),
          s.marble.at((pipx+.3,-1.62,.75+.05*S(t*4)),k=1.8)]
  else:
   props=[s.cart.at((cartx,-.95,bounce),Rz(-.04*S(t*9.5)),1.05)]
   if t>228:
    du=clamp01((t-228)/10)
    props.append(dhool([((cartx-.9-.6*du+.3*S(i*2.4+t*3),-1.3+.18*i,.14+.32*du*abs(S(i+t*2))),.08+.12*du) for i in range(5)]))
  if n==110:
   props.append(s.pages[10].at((-2.85,-.95,1.10+.03*S(t*3)),Rz(-.04),1.6))
  return 'schoolyard','din',actors,props,(pipx,-1.25,1.62),(-.35,-1.55,1.5),(cartx,-.95,.85)

 def shot(s,idx,t,T,W,H):
  lid,end=SHOTS[idx]; n=int(lid[1:]); typ=TYPES[idx]
  start=SHOTS[idx-1][1] if idx else 0.; gt=start+t
  place,light,actors,props,phead,ghead,pfocus=s.stage_at(n,gt)
  # camera grammar: cause med / insert prop / face reaction / wide establish
  if typ=='face': target=phead if idx%3 else ghead; target=(target[0],target[1],target[2]-.28); dist=3.95; fov=42
  elif typ=='insert': target=(pfocus[0],pfocus[1],pfocus[2]+.12); dist=3.75; fov=46
  elif typ=='wide': target=((phead[0]+ghead[0])/2,-.8,1.0); dist=7.2; fov=56
  else: target=((phead[0]+pfocus[0])/2,-.9,1.05); dist=5.05; fov=50
  if place=='ghar': dist=min(dist,4.55)
  ang=-.42+.38*S(idx*1.73)  # neighbour angle change
  if idx+1 in (42,74,78,82,158,162,166):  # outdoor head-crop inserts: pull back, tilt up
   dist*=1.55; target=(target[0],target[1],target[2]+.32)
  if idx+1 in (14,18,22,26,30,70):  # indoor close-ups: pull back, whole head in frame
   dist*=1.18; target=(target[0],target[1],target[2]+.10)
  if idx+1 in (3,5,21,23,27,38):  # gate: second head clipped at top, pull back + tilt up
   dist*=1.38; target=(target[0],target[1],target[2]+.20)
  if idx+1 in (17,65,74,81,89,95,96,99,100,102,105,107,111,121,129,137,138,156):  # neighbour-similar: wider + other side
   dist*=1.42; ang+=.45
  if idx+1 in (24,82,97):  # neighbour-similar: closer + other side
   dist*=.76; ang-=.52; target=(target[0],target[1],target[2]+.06)
  k=E3(clamp01(t/T))
  # push-in + pan during every shot, continuous
  d0=dist*1.18; d1=dist*.88
  a0=ang-.12; a1=ang+.12
  eye0=(target[0]+d0*S(a0),target[1]-d0*C(a0),target[2]+.22)
  eye1=(target[0]+d1*S(a1),target[1]-d1*C(a1),target[2]+.14)
  look0=(target[0]-.12,target[1],target[2]); look1=(target[0]+.12,target[1],target[2]+.04)
  roll=.02*S(gt*2.1)
  im=s.scene(place,(lerp(eye0,eye1,k),lerp(look0,look1,k),fov,roll),light,actors,props=props,W=W,H=H)
  if idx%19==0: im=FX.zoomblur(im,W*.5,H*.45,.07*(1-k))
  return im
for _i in range(len(SHOTS)):
 setattr(Kahani,f's{_i+1:03d}',(lambda idx:lambda s,t,T,W,H:s.shot(idx,t,T,W,H))(_i))
MUSIC=dict(raag='khamaj',sa=50,tempo=122,seed=NAAM,motif=[(0,.5),(2,.5),(4,1),(7,.5),(5,.5),(4,1),(2,1)])
MIX=dict(sangeet=-15,asar=-16,fade_in=2.5,fade_out=3)
def music(M):
 M.bed('rahasya',0,25,.45,.65);M.bed('masti',25,75,.5,.7);M.bed('samjhao',75,125,.5,.65);M.bed('masti',125,175,.55,.75);M.bed('pyaar',175,210,238.55,.6);M.bed('tanav',210,238.55,.55,.85)
 for t in(8,32,68,105,145,190,225):M.hit(t,.45)
def sound(A):
 A.amb('crowd-1',0,55,.035,0,200,2400);A.amb('bird-1',55,150,238.55,.3);A.amb('wind-1',150,238.55,.04,0,80,900)
 for t in(8,32,68,105,145,190,225):A('pop-1',t,.45,0,.55)
 A.whoosh(160,.7,300,1700,.7,.28);A.whoosh(228,1.2,250,1600,.75,.3);A('gasp-1',232,.25,-.3);A('ding-1',70,.15);A('ding-1',190,.15)
 for t in(2.6,5,12,15,18,21,25,25.4,29,34,41,49,52,55,58,62,62.4,66,70,76,80,82,84,87,90,95,104,112,118,122,128,134,140,144,148,152,160,166,172,178,183,187,194,198,202,208,212,215,218,221,224,224.4,228,231,236,240,242):
  A('pop-1',t,.32,0,.5)
 for t in(25,62,101,224):
  A('ding-1',t,.12);A('ding-1',t+.4,.12)
