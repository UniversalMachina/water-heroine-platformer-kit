"""Deterministic G00 placeholder model at fixed 60Hz; provisional reach math."""
from dataclasses import dataclass
@dataclass
class Body:
 x:float=180.; y:float=620.; vx:float=0.; vy:float=0.; grounded:bool=True; checkpoint:float=180.; dash:float=0.; leap:bool=False
FLOOR=620.; GRAVITY=1400.; WALK=240.; JUMP=-520.; DASH=600.; DT=1/60
PLATFORMS=((0.,576.,620.),(576.,832.,556.),(832.,1408.,620.),(1600.,2560.,620.),(2560.,3840.,428.))
def step(b,direction=0,jump=False,dash=False,leap=False):
 oldx,oldy=b.x,b.y
 if dash and b.grounded:b.dash=.50
 if leap and b.leap and b.grounded:b.vy=-900.;b.grounded=False;b.leap=False
 elif jump and b.grounded:b.vy=JUMP;b.grounded=False
 dashing=b.dash>0
 if dashing:b.vx=DASH;b.vy=0.;b.grounded=True;b.dash=max(0.,b.dash-DT)
 else:b.vx=max(-WALK,min(WALK,direction*WALK))
 b.x=max(0.,min(3840.,b.x+b.vx*DT))
 if dashing and b.dash==0 and not any(b.x+12>x0 and b.x-12<x1 for x0,x1,y in PLATFORMS):b.vy=1.;b.y=FLOOR
 crossed = any(b.x+12>x0 and oldx+12<=x0 for x0,x1,y in PLATFORMS[1:] if y<oldy)
 if crossed and b.y-36<min(r[2] for r in PLATFORMS[1:] if b.x+12>r[0] and b.x-12<r[1]): b.x=oldx;b.vx=0.
 if not dashing:b.vy+=GRAVITY*DT;b.y+=b.vy*DT
 b.grounded=False
 if b.vy>=0:
  tops=[y for x0,x1,y in PLATFORMS if b.x+12>x0 and b.x-12<x1 and oldy<=y<=b.y]
  if tops:b.y=min(tops);b.vy=0.;b.grounded=True
 elif b.vy<0:
  ceilings=[y+500 for x0,x1,y in PLATFORMS if b.x+12>x0 and b.x-12<x1 and oldy-36>=y+500>=b.y-36]
  if ceilings:b.y=max(ceilings)+36;b.vy=0.
 if b.x>=1024:b.checkpoint=1024.
 if b.y>820:b.x=b.checkpoint;b.y=FLOOR;b.vx=b.vy=0.;b.grounded=True
 if b.x>=1600 and b.y<=620:b.leap=True
 return b
def simulate(b,n,direction=0,events=None):
 events=events or {}
 for i in range(n):step(b,direction,**events.get(i,{}))
 return b
if __name__=='__main__':
 b=Body();peak=b.y
 for i in range(120):step(b,1,jump=i==0);peak=min(peak,b.y)
 print('jump height',620-peak,'x after2s',b.x)
 b=Body(x=1330.);simulate(b,23,1,{0:{'dash':True}});print('dash gap after23frames',b.x,'grounded',b.grounded)
