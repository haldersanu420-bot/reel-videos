import json, math
W="/home/claude/work-n3/"
def words(lst): return [{"text":t,"start":s,"end":e} for t,s,e in lst]
def prints(x0,y0,x1,y1,n=9,s=1.0):
    g=[]
    for i in range(n):
        k=i/(n-1); x=x0+(x1-x0)*k; y=y0+(y1-y0)*k; sc=s*(0.55+0.45*(1-k)); off=(18 if i%2 else -18)*sc
        a=math.degrees(math.atan2(y1-y0,x1-x0))+90
        g.append(f'<g transform="translate({x+off:.0f},{y:.0f}) rotate({a:.0f}) scale({sc:.2f})"><ellipse cx="0" cy="0" rx="17" ry="30" fill="#DCE6FF" opacity="0.95"/>'
                 + "".join(f'<circle cx="{dx}" cy="-40" r="6" fill="#DCE6FF" opacity="0.95"/>' for dx in (-12,-4,4,12)) + '</g>')
    return "<g>"+"".join(g)+"</g>"
fog='<g opacity="0.35">'+"".join(f'<ellipse cx="{x}" cy="{y}" rx="420" ry="70" fill="#DDE6FF"/>' for x,y in ((200,930),(800,1000),(500,1120),(950,1230)))+'</g>'
sun='<circle cx="880" cy="560" r="66" fill="#D6E0FF" opacity="0.85"/>'
chain='<g><path d="M290,1110 q20,30 0,60 q-20,30 0,60" fill="none" stroke="#999" stroke-width="9"/><circle cx="290" cy="1230" r="10" fill="#888"/></g>'
P1=prints(1000,1900,260,1330,9,1.6)
CLOSE=prints(700,1900,260,1400,6,2.2)
grade={"dark":0.5,"glow":[560,1380],"glow_color":"#C9D6FF"}
spec={"tags":False,"music":"music/mystery__lost-frontier.mp3","music_volume":0.08,"ambience":"amb_night","ambience_volume":0.12,
 "premade_speed":1.0,"pause_scale":0.6,
 "cast":{"tumpa":{"type":"daughter","label":"টুম্পা"},"mom":{"type":"mom","label":"মা"},"son":{"type":"son","label":"বাবলু"}},
 "grade":grade,
 "scenes":[
  {"bg":"village","dim":0.35,"zoom":[1.0,1.08],"sfx":[{"type":"door_open","at":0}],
   "chars":[{"id":"tumpa","x":800,"pose":"stand","mood":"shock","look":"left","arm":"point"}],
   "props":[{"type":"svg","cx":0,"cy":0,"svg":P1,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":chain,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":fog,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":sun,"at":-1}],
   "lines":[{"who":"tumpa","text":"মা! উঠোনে খালি পায়ের ছাপ!","pace":"normal","pause_after":0.15,
     "audio":{"url":"file://"+W+"l1.mp3","words":words([("মা!",0.16,0.72),("উঠোনে",0.96,1.44),("খালি",1.52,1.84),("পায়ের",1.867,2.16),("ছাপ!",2.24,2.88)])}}]},
  {"bg":"village","dim":0.35,"zoom":[1.1,1.2],"focus_y":1350,
   "chars":[{"id":"mom","x":640,"pose":"stand","mood":"worry","look":"down"},{"id":"tumpa","x":900,"pose":"stand","mood":"shock","look":"left"}],
   "props":[{"type":"svg","cx":0,"cy":0,"svg":P1,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":chain,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":fog,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":sun,"at":-1}],
   "lines":[{"who":"mom","text":"গেট থেকে… দরজা অবধি।","pace":"normal","pause_after":0.15,"set":{"mom":{"mood":"shock","look":"left"}},
     "audio":{"url":"file://"+W+"l2.mp3","words":words([("গেট",0.24,0.48),("থেকে…",0.52,1.44),("দরজা",1.52,1.92),("অবধি।",1.96,2.72)])}}]},
  {"bg":"village","dim":0.4,"zoom":[1.3,1.45],"focus_y":1450,
   "chars":[{"id":"son","x":760,"pose":"stand","mood":"shock","look":"down"}],
   "props":[{"type":"svg","cx":0,"cy":0,"svg":CLOSE,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":chain,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":fog,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":sun,"at":-1}],
   "lines":[{"who":"son","text":"ফেরার ছাপ… একটাও নেই।","pace":"normal","pause_after":0.1,
     "audio":{"url":"file://"+W+"l3.mp3","words":words([("ফেরার",0.32,0.72),("ছাপ…",0.8,1.52),("একটাও",1.92,2.44),("নেই।",2.48,3.04)])}}]},
  {"bg":"village","dim":0.35,"zoom":[1.12,1.0],"sfx":[{"type":"door_open","at":0}],
   "chars":[{"id":"mom","x":560,"pose":"stand","mood":"shock","look":"up"},{"id":"tumpa","x":800,"pose":"stand","mood":"shock","look":"up"}],
   "props":[{"type":"svg","cx":0,"cy":0,"svg":P1,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":chain,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":fog,"at":-1},{"type":"svg","cx":0,"cy":0,"svg":sun,"at":-1}],
   "lines":[{"who":"mom","text":"এসেছে… কিন্তু ফেরেনি।","pace":"normal","pause_before":0.6,"pause_after":0.1,
     "audio":{"url":"file://"+W+"l4.mp3","words":words([("এসেছে…",0.16,1.12),("কিন্তু",1.44,1.76),("ফেরেনি।",1.84,2.8)])}}]}
 ]}
json.dump(spec,open(W+"cartoon.json","w"),ensure_ascii=False,indent=1)
