"""Generate proposal wireframes only. No production files are read or changed."""
from pathlib import Path
from html import escape
import textwrap
OUT=Path(__file__).parent/'previews';OUT.mkdir(exist_ok=True)
P=[('SEAMLiS','Visibility-aware multi-robot exploration','Crazyflie hardware + simulation','Existing comparison figure'),('3DGS Visual Autonomy','Learning aerial control from reconstructed scenes','90/100 validation flights · simulation','Existing scene / validation figure'),('Cooperative Aerial Transport','Four UAVs, one cable-suspended payload','≈4.6 m/s · simulation scenario','Existing transport video poster'),('Uncertainty-Aware DINO-WM','Risk-aware planning in visual world models','Wall benchmark · report-linked results','Existing evaluated pipeline'),('GNN-Based r-Robustness','Communication-aware multi-robot coordination','Ongoing research · concept illustration','Existing network concept figure'),('ORBITS 001','Urban airspace intelligence simulator','Independent project · in development','Planned architecture · no demo supplied')]
class SVG:
 def __init__(self,w,h,bg='#ffffff'):
  self.w=w;self.h=h;self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" xml:space="preserve" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>Portfolio 2.0 layout proposal — not a production page</title><rect width="{w}" height="{h}" fill="{bg}"/>']
 def rect(self,x,y,w,h,fill='#edf1f4',stroke=None,r=0):self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"'+(f' stroke="{stroke}"' if stroke else '')+'/>')
 def text(self,x,y,s,size=16,color='#27384c',weight=400):self.parts.append(f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')
 def lines(self,x,y,s,width=50,size=17,color='#526176',line=None,weight=400):
  for i,t in enumerate(textwrap.wrap(s,width=width)):self.text(x,y+i*(line or size*1.45),t,size,color,weight)
 def line(self,x,y,w,color='#d8e0e7'):self.parts.append(f'<path d="M{x} {y}h{w}" stroke="{color}"/>')
 def media(self,x,y,w,h,label,dark=False):
  fill='#203347' if dark else '#edf1f4';ink='#b7c7d8' if dark else '#65768a';border='#3d5267' if dark else '#d5dee6'
  self.rect(x,y,w,h,fill,border)
  self.parts.append(f'<path d="M{x+18} {y+18}L{x+w-18} {y+h-18}M{x+w-18} {y+18}L{x+18} {y+h-18}" stroke="{border}" stroke-width="1"/>')
  lh=38 if w>400 else 50;self.rect(x+12,y+h/2-lh/2,w-24,lh,fill)
  self.lines(x+25,y+h/2+5,label,width=max(15,int((w-50)/8)),size=14,color=ink,line=20)
 def badge(self,x,y,text,dark=False):
  self.text(x,y,text,13,'#c3d4e5' if dark else '#526176',600)
 def save(self,name):
  self.parts.append('</svg>');(OUT/name).write_text('\n'.join(self.parts)+'\n')
def nav(s,dark=False,rail=False):
 ink='#fff' if dark else '#14263d';muted='#c3d4e5' if dark else '#526176'
 s.text(55,44,'SEAN LIN',18,ink,700)
 s.text(475,44,'Work    Research    Experience    ORBITS    About Me    CV',15,muted)
 s.line(55,69,1010,'#33485c' if dark else '#d8e0e7')
def compact_sections(s,x,y,w):
 s.line(x,y,w);s.text(x,y+40,'Research & Publications',26,weight=700)
 s.text(x,y+77,'PREPRINTS',12,weight=700)
 s.lines(x,y+106,'SEAMLiS: Visibility-Aware Safety for Perception-Limited Multi-Robot Exploration',width=int(w/10),size=18,color='#14263d',weight=600)
 s.text(x,y+157,'Authors · arXiv preprint · 2026       Paper / Project',14)
 s.text(x,y+191,'Also: Manuscripts in preparation / Ongoing research',14,color='#526176')
 s.line(x,y+217,w);s.text(x,y+256,'Experience',26,weight=700)
 s.text(x,y+295,'Apple  ·  Product Design Engineering Intern',18,weight=600)
 s.text(x,y+324,'Bellwether Industries   /   DASC   /   Zoetic   /   SAM   /   Nottingham',15)
 s.line(x,y+348,w);s.text(x,y+385,'Education',24,weight=700)
 s.text(x,y+419,'University of Michigan  ·  M.S. Mechanical Engineering / Robotics',17)
 s.text(x,y+447,'University of Nottingham  ·  B.Eng. / Honours & Scholarships',17)
 s.line(x,y+474,w);s.text(x,y+512,'Selected news & contact',24,weight=700)
 s.text(x,y+545,'Recent milestones    ·    szlin@umich.edu    ·    GitHub    ·    LinkedIn',15)
 s.text(x,y+579,'CV: PhD / Robotics / Mechanical Engineering     ·     All Projects',15,weight=600)
# A — portrait + two-column editorial grid.
s=SVG(1120,2230);nav(s)
s.badge(55,117,'ROBOTICS & AUTONOMOUS SYSTEMS')
s.text(55,193,'Sean Lin',72,'#14263d',700)
s.text(55,245,'Autonomy, from theory to flight.',31,'#14263d',600)
s.lines(55,290,'Graduate student at the University of Michigan. Previously Product Design Engineering at Apple.',width=61,size=19)
s.text(55,365,'CV     GitHub     LinkedIn     Contact',17,weight=600)
s.rect(849,111,190,220,'#f1f4f7','#d5dee6');s.parts.append('<circle cx="944" cy="191" r="40" fill="#d8e0e7"/><path d="M880 296q0-70 64-70t64 70" fill="#d8e0e7"/>');s.text(873,322,'Existing portrait',16)
s.line(55,409,1010);s.text(55,455,'Selected work',30,'#14263d',700);s.text(847,453,'All projects',16,weight=600)
for i,(title,sub,status,media) in enumerate(P):
 x=55+(i%2)*520;y=486+(i//2)*353
 s.media(x,y,490,195,media)
 s.text(x,y+230,title,23,'#14263d',700)
 s.lines(x,y+259,sub,width=48,size=17)
 s.badge(x,y+309,status)
compact_sections(s,55,1572,1010);s.text(55,2204,'A  /  Research Editorial  ·  Layout proposal',13,color='#526176');s.save('a-desktop.svg')
# B — dark media hero + full-width project stories.
s=SVG(1120,2530);s.rect(0,0,1120,456,'#101d2c');nav(s,True)
s.badge(55,120,'ROBOTICS / AUTONOMOUS SYSTEMS',True)
s.text(55,187,'Safe autonomy.',49,'#fff',700);s.text(55,246,'Built through engineering.',39,'#fff',700)
s.lines(55,293,'Sean Lin · University of Michigan. Previously Product Design Engineering at Apple.',width=43,size=18,color='#c3d4e5')
s.text(55,393,'CV     GitHub     LinkedIn     Contact',17,'#fff',600)
s.media(650,111,415,291,'Existing flight-lab photograph',True)
s.text(55,517,'Selected systems',30,'#14263d',700);s.text(918,515,'All projects',16)
for i,(title,sub,status,media) in enumerate(P):
 y=550+i*218
 s.media(55,y,438,177,media)
 s.text(532,y+29,title,24,'#14263d',700)
 s.lines(532,y+63,sub,width=48,size=18)
 s.badge(532,y+125,status)
 s.text(532,y+161,'Case study  ·  Role / architecture / evaluation',14)
 s.line(55,y+198,1010)
compact_sections(s,55,1904,1010);s.text(55,2506,'B  /  Flight Systems  ·  Layout proposal',13,color='#526176');s.save('b-desktop.svg')
# C — slim section index + aligned technical register.
s=SVG(1120,1940);s.rect(0,0,204,1940,'#f4f6f8');s.text(30,51,'SEAN LIN',22,'#14263d',700)
for i,t in enumerate(['Work','Research','Experience','Education','ORBITS','About Me','CV']):s.text(30,124+i*43,t,16,'#334155',600 if i==0 else 400)
s.text(30,590,'GitHub',14);s.text(30,621,'LinkedIn',14);s.text(30,652,'Contact',14)
s.text(246,53,'ROBOTICS & AUTONOMOUS SYSTEMS',13,weight=600)
s.text(246,121,'Research. Control. Systems.',44,'#14263d',700)
s.lines(246,164,'Graduate student at the University of Michigan. Previously Product Design Engineering at Apple.',width=74,size=18)
s.text(246,233,'CV     GitHub     LinkedIn     Contact',16,weight=600)
s.line(246,268,826);s.text(246,309,'Selected project register',28,'#14263d',700)
s.text(246,343,'PROJECT / EVIDENCE',12,weight=600);s.text(591,343,'PROBLEM / ROLE / STATUS',12,weight=600)
for i,(title,sub,status,media) in enumerate(P):
 y=367+i*150
 s.media(246,y,309,116,media)
 s.text(591,y+26,title,21,'#14263d',700)
 s.lines(591,y+55,sub,width=43,size=16)
 s.lines(591,y+100,status,width=46,size=13,color='#526176',line=19,weight=600)
 s.line(246,y+134,826)
compact_sections(s,246,1280,826);s.text(246,1912,'C  /  Systems Index  ·  Layout proposal',13,color='#526176');s.save('c-desktop.svg')
# Mobile: same project order, genuine stacked reading patterns.
for variant,name in [('a','Research Editorial'),('b','Flight Systems'),('c','Systems Index')]:
 dark=variant=='b';h=2800;s=SVG(390,h)
 if dark:s.rect(0,0,390,592,'#101d2c')
 ink='#fff' if dark else '#14263d';muted='#c3d4e5' if dark else '#526176'
 s.text(22,38,'SEAN LIN',18,ink,700);s.text(298,38,'Menu',16,ink)
 s.line(22,61,346,'#33485c' if dark else '#d8e0e7')
 s.text(22,101,'ROBOTICS & AUTONOMOUS SYSTEMS',12,muted,600)
 if variant=='a':
  s.text(22,160,'Sean Lin',49,ink,700);s.text(22,204,'Autonomy, from',28,ink,600);s.text(22,242,'theory to flight.',28,ink,600)
  s.lines(22,288,'University of Michigan. Previously Product Design Engineering at Apple.',width=35,size=17)
  s.text(22,372,'CV   GitHub   LinkedIn   Contact',15,weight=600)
  s.media(22,402,346,152,'Existing portrait / intro visual')
 elif variant=='b':
  s.text(22,158,'Safe autonomy.',40,ink,700);s.text(22,207,'Built through',35,ink,600);s.text(22,250,'engineering.',35,ink,600)
  s.lines(22,293,'University of Michigan. Previously Product Design Engineering at Apple.',width=35,size=17,color=muted)
  s.text(22,375,'CV   GitHub   LinkedIn   Contact',15,ink,600);s.media(22,404,346,160,'Existing flight-lab photograph',True)
 else:
  s.text(22,156,'Research. Control.',34,ink,700);s.text(22,203,'Systems.',40,ink,700)
  s.lines(22,250,'University of Michigan. Previously Product Design Engineering at Apple.',width=35,size=17)
  s.text(22,335,'CV   GitHub   LinkedIn   Contact',15,weight=600)
  s.rect(22,364,346,61,'#f4f6f8');s.text(37,402,'Work   Research   Experience',15)
 s.text(22,635,'Selected work' if variant!='c' else 'Selected project register',25,'#14263d',700)
 for i,(title,sub,status,media) in enumerate(P):
  y=665+i*265
  s.media(22,y,346,130,media)
  ts=20 if len(title)<29 else 18;s.text(22,y+163,title,ts,'#14263d',700)
  s.lines(22,y+191,sub,width=40,size=15,line=21)
  s.lines(22,y+237,status,width=44,size=12,color='#526176',line=17,weight=600)
 y=2270;s.line(22,y,346)
 for t,sub in [('Research & Publications','Preprints / In preparation / Research'),('Experience','Industry / Research appointments'),('Education','Michigan / Nottingham / Scholarships'),('News & contact','Recent milestones / Email / Three CVs')]:
  s.text(22,y+39,t,23,'#14263d',700);s.text(22,y+70,sub,14);s.line(22,y+93,346);y+=108
 s.text(22,2777,name+' · mobile proposal',12);s.save(variant+'-mobile.svg')
for variant in 'abc':
 source=(OUT/f'{variant}-mobile.svg').read_text()
 excerpt=source.replace('height="2800" viewBox="0 0 390 2800"','height="900" viewBox="0 0 390 900"',1)
 (OUT/f'{variant}-mobile-first-screen.svg').write_text(excerpt)
print('Created three desktop, three mobile, and three opening-screen SVG wireframes.')
