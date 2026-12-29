E_='en-us'
N=dict(voice=16,speed=1.14,lang=E_)
MOM=dict(voice=2,speed=1.0,lang=E_);DAD=dict(voice=17,speed=.96,lang=E_);KID=dict(voice=18,pitch=1.24,speed=1.05,lang=E_);BUL=dict(voice=11,pitch=.92,speed=1.05,lang=E_);TEA=dict(voice=27,speed=1.0,lang=E_);SEL=dict(voice=12,pitch=.95,speed=1.12,lang=E_);DADI=dict(voice=21,pitch=.94,speed=1.02,lang=E_);ZAR=dict(voice=4,pitch=1.10,speed=1.05,lang=E_)
LINES=[('m1',"I'm not angry.",{**MOM,'gap':.25}),
 ('n1',"What if your hair showed everyone how you really feel?",{**N,'gap':.45}),
 ('n1b',"Angry people would be volcanoes. Sleepy people, the night sky.",{**N,'gap':.25}),
 ('b1',"I'm not scared of anything!",{**BUL,'gap':.35}),
 ('t1',"I hate noise.",{**TEA,'gap':2.15}),
 ('s1',"Fresh fish! Caught this morning!",{**SEL,'gap':.75}),
 ('g1',"This morning?",{**DADI,'gap':.35}),('s2',"Last Tuesday.",{**SEL,'speed':.98,'gap':.55}),
 ('z1',"Oh. I didn't even notice you.",{**ZAR,'gap':.75}),
 ('n2',"Nobody could hide a thing.",{**N,'gap':.75}),('n3',"So the mall started selling hats.",{**N,'gap':.35}),
 ('f1',"I'm fine.",{**ZAR,'gap':.30}),('f2',"I'm fine.",{**BUL,'gap':.12}),('f3',"I'm fine.",{**TEA,'gap':.12}),
 ('n3b',"Everyone looked happy. So nobody asked.",{**N,'gap':.45}),
 ('n4',"But your dad? He's always worn one.",{**N,'gap':.60}),
 ('d1',"Everything's fine, buddy.",{**DAD,'gap':.35}),
 ('n5',"Then why is it raining?",{**N,'speed':1.0,'gap':.75}),
 ('k2',"How long, Dad?",{**KID,'gap':1.45}),('d2',"A while.",{**DAD,'speed':.86,'gap':.55}),
 ('n6',"You don't say anything. You just stay.",{**N,'speed':1.02,'gap':.75}),
 ('n7',"The next morning, he left the hat at home.",{**N,'gap':1.55}),
 ('n8',"And one by one, so did everybody else.",{**N,'gap':.45}),
 ('m2',"I'm still not angry!",{**MOM,'speed':1.02,'gap':.85}),('k3',"Here, Mom. Try a hat.",{**KID,'gap':.40}),('m3',"See? Much better.",{**MOM,'gap':.60})]
