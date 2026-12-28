"""Look v2 test scenes (28 Dec): night yard with diyas, string lights and water / day picnic / burst. Copy the parts you need."""

from lib3d import *
import people as PP, sets as SE, studio as ST
P=PP.Person; WHO=["mama"]*3
def cam(lens=62,x=0,z=1.55,cz=2.9,f=2.): ST.camera((x,-9,cz),(x,0,z),lens=lens*1.09,fstop=f)
def a(T):
    SE.uthon(); cam(56,0,1.45,3.0,2.4); w=SE.water(-3,3,-4.2,-.75); d=P("dadu",-.5,.1,10); u=P("tumpa",.62,.1,-12)
    U=[w,SE.string_lights((-1.9,.9,3.35),(2.0,.9,3.25))]+[SE.diya(x,-.55,.0,1.2) for x in (-1.0,-.1,.35,1.1)]
    def up(t):
        [q(t) for q in U]; d.pose(t,0,"happy",(.5*math.sin(t*1.6),0),L=(-.35,-.42,.95+.05*math.sin(t*3)),R=(.55,-.42,1.25+.12*math.sin(t*3.2))); u.pose(t,0,"happy",(-.5+.3*math.sin(t*2),0),L=(-.4,-.4,1.3+.1*math.sin(t*4)),R=(.42,-.4,1.2+.1*math.sin(t*4+1.5)),hop=.03*abs(math.sin(t*4)))
    return up,lambda t:[(-3,-4.2,0),(3,-4.2,0),(-1.9,.9,3.5),(2,.9,3.4)]
def b(T):
    SE.picnic(True,False,False,True); cam(60,.1,1.5,2.8,2.2); m=P("mama",-.55,0,8)
    def up(t): m.pose(t,.6,"happy",(.5,0),L=(-.5,-.4,1.7),R=(.5,-.4,1.2))
    return up,lambda t:m.bbox()
def c(T):
    ST.burst("#B71C1C","#D32F2F"); cam(66,0,1.75,2.4); m=P("ma",0,0,0)
    def up(t): m.pose(t,.6,"shock",(0,0),L=(-.6,-.35,1.6),R=(.6,-.35,1.6))
    return up,lambda t:m.bbox()
SHOTS=[dict(lines=[0],build=a,grade="night",shadows=dict(night=True),fx=["embers"]),dict(lines=[1],build=b,grade="day"),dict(lines=[2],build=c)]
