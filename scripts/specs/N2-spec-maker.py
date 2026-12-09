import json
W="/home/claude/work-n2/"
def words(lst): return [{"text":t,"start":s,"end":e} for t,s,e in lst]
door='<g transform="translate(540,950)"><rect x="-230" y="-420" width="460" height="840" rx="8" fill="#8a5a30" stroke="#1a0f08" stroke-width="22"/><rect x="-200" y="-390" width="190" height="370" fill="#6e4422" stroke="#1a0f08" stroke-width="8"/><rect x="10" y="-390" width="190" height="370" fill="#6e4422" stroke="#1a0f08" stroke-width="8"/><rect x="-200" y="20" width="190" height="370" fill="#6e4422" stroke="#1a0f08" stroke-width="8"/><rect x="10" y="20" width="190" height="370" fill="#6e4422" stroke="#1a0f08" stroke-width="8"/><path d="M150,-60 q-40,40 -10,80 q30,40 -10,80" fill="none" stroke="#9a9a9a" stroke-width="10"/><circle cx="150" cy="-60" r="14" fill="#777"/><rect x="-230" y="415" width="460" height="10" fill="#9DB4FF" opacity="0.7"/></g>'
lamp='<g transform="translate(960,1180)"><rect x="-30" y="40" width="60" height="18" fill="#444"/><ellipse cx="0" cy="0" rx="34" ry="46" fill="#FFB347" opacity="0.85" stroke="#333" stroke-width="6"/><path d="M-30,-40 Q0,-90 30,-40" fill="none" stroke="#333" stroke-width="6"/></g>'
spec={"tags":False,"music":"music/suspense__echoes-of-time.mp3","music_volume":0.09,"ambience":"amb_night","ambience_volume":0.12,
 "premade_speed":1.0,"pause_scale":0.6,
 "cast":{"dadu":{"type":"grandpa","label":"দাদু"},"son":{"type":"son","label":"বাবলু"},"tumpa":{"type":"daughter","label":"টুম্পা"},"nishi":{"type":"grandpa","label":"নিশি"}},
 "grade":{"dark":0.5,"glow":[895,600],"glow_color":"#9DB4FF"},
 "scenes":[
  {"bg":"night","dim":0.35,"zoom":[1.0,1.08],"sfx":[{"type":"clock_creepy","at":0}],
   "chars":[{"id":"dadu","x":680,"pose":"sit","mood":"worry","look":"left"},{"id":"son","x":330,"pose":"sit","mood":"worry","look":"right"},{"id":"tumpa","x":150,"pose":"sit","mood":"worry","look":"right"}],
   "props":[{"type":"svg","cx":960,"cy":1180,"svg":lamp,"at":0}],
   "lines":[{"who":"dadu","text":"নিশি দু'বারের বেশি ডাকে না।","pace":"normal","pause_after":0.2,
     "audio":{"url":"file://"+W+"l1.mp3","words":words([("নিশি",0.16,0.56),("দু'বারের",0.88,1.36),("বেশি",1.4,1.6),("ডাকে",1.68,1.92),("না।",2.0,2.48)])}}]},
  {"bg":"night","dim":0.4,"zoom":[1.0,1.12],"focus_y":950,"grade":{"dark":0.5,"glow":[540,900],"glow_color":"#9DB4FF"},
   "sfx":[{"type":"knock_wood","at":0.0}],
   "props":[{"type":"svg","cx":540,"cy":950,"svg":door,"at":0}],
   "lines":[{"who":"nishi","text":"বাবলু… তিনবার হলো। দরজা খোল।","pace":"normal","pause_before":0.75,"pause_after":0.2,
     "audio":{"url":"file://"+W+"l2.mp3","words":words([("বাবলু…",0.16,1.12),("তিনবার",1.44,1.92),("হলো।",2.0,2.6),("দরজা",2.88,3.2),("খোল।",3.28,3.84)])}}]},
  {"bg":"night","dim":0.35,"zoom":[1.02,1.1],
   "chars":[{"id":"dadu","x":680,"pose":"sit","mood":"neutral","look":"left"},{"id":"son","x":360,"pose":"stand","mood":"smile","look":"right"},{"id":"tumpa","x":150,"pose":"sit","mood":"shock","look":"right"}],
   "props":[{"type":"svg","cx":960,"cy":1180,"svg":lamp,"at":0}],
   "lines":[{"who":"tumpa","text":"দাদু তো… পাশেই বসে!","pace":"normal","pause_after":0.2,
     "audio":{"url":"file://"+W+"l3.mp3","words":words([("দাদু",0.16,0.48),("তো…",0.56,1.0),("পাশেই",1.28,1.76),("বসে!",1.84,2.56)])}}]},
  {"bg":"night","dim":0.35,"zoom":[1.15,1.45],"focus_y":900,"grade":{"dark":0.55,"glow":[895,600],"glow_color":"#9DB4FF"},
   "sfx":[{"type":"door_knob","at":"line:0"}],
   "chars":[{"id":"dadu","x":680,"pose":"sit","mood":"shock","look":"right"},{"id":"son","x":330,"pose":"sit","mood":"shock","look":"right"},{"id":"tumpa","x":150,"pose":"sit","mood":"shock","look":"right"}],
   "props":[{"type":"svg","cx":960,"cy":1180,"svg":lamp,"at":0}],
   "lines":[{"who":"dadu","text":"আমি তো… কিছু বলিনি।","pace":"normal","pause_after":0.1,
     "audio":{"url":"file://"+W+"l4.mp3","words":words([("আমি",0.16,0.4),("তো…",0.48,0.96),("কিছু",1.28,1.52),("বলিনি।",1.6,2.4)])}}]}
 ]}
json.dump(spec,open(W+"cartoon.json","w"),ensure_ascii=False,indent=1)
