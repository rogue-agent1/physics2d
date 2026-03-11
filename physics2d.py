#!/usr/bin/env python3
"""2D physics engine with circle collision."""
import sys, math
class Circle:
    def __init__(self,x,y,r,vx=0,vy=0,m=1):
        self.x,self.y,self.r,self.vx,self.vy,self.m=x,y,r,vx,vy,m
def collide(a,b):
    dx,dy=b.x-a.x,b.y-a.y; d=math.hypot(dx,dy)
    if d>=a.r+b.r or d==0: return
    nx,ny=dx/d,dy/d; overlap=a.r+b.r-d
    a.x-=nx*overlap/2; a.y-=ny*overlap/2
    b.x+=nx*overlap/2; b.y+=ny*overlap/2
    dvx,dvy=a.vx-b.vx,a.vy-b.vy; dvn=dvx*nx+dvy*ny
    if dvn>0: return
    j=-(1+0.9)*dvn/(1/a.m+1/b.m)
    a.vx+=j*nx/a.m; a.vy+=j*ny/a.m
    b.vx-=j*nx/b.m; b.vy-=j*ny/b.m
bodies=[Circle(10,10,2,3,0),Circle(30,12,3,-2,0),Circle(20,5,2,0,2)]
for t in range(30):
    for b in bodies: b.x+=b.vx*0.1; b.y+=b.vy*0.1; b.vy+=1*0.1
    for i in range(len(bodies)):
        for j in range(i+1,len(bodies)): collide(bodies[i],bodies[j])
    if t%10==0:
        print(f"t={t*0.1:.1f}")
        for b in bodies: print(f"  pos=({b.x:.1f},{b.y:.1f}) vel=({b.vx:.1f},{b.vy:.1f})")
