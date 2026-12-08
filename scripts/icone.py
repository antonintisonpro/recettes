"""Génère l'icône de l'appli (marmite fumante + pot à ustensiles, fond beige)."""
from PIL import Image, ImageDraw
import math
def bez(p0,p1,p2,p3,n=80):
    return [tuple((1-t)**3*p0[i]+3*(1-t)**2*t*p1[i]+3*(1-t)*t**2*p2[i]+t**3*p3[i] for i in range(2)) for t in [k/n for k in range(n+1)]]
FOND="#efe3cf"; ROUGE="#e4572e"; ROUGE_F="#c8431d"; BOIS="#a8743f"; BOIS_F="#7f5226"; POT="#ffffff"; POT_B="#e0cfb3"; ACIER="#8d8a85"
def icone(S):
    k=4; T=S*k; im=Image.new("RGB",(T,T),FOND); d=ImageDraw.Draw(im)
    u=T/136; ox=T/2-58*u; oy=T/2-60*u
    P=lambda x,y:(ox+x*u,oy+y*u)
    def rr(x1,y1,x2,y2,r,c): d.rounded_rectangle([*P(x1,y1),*P(x2,y2)],radius=r*u,fill=c)
    def ellpts(cx,cy,rx,ry,ang=0,n=60):
        return [(cx+rx*math.cos(t/n*2*math.pi)*math.cos(ang)-ry*math.sin(t/n*2*math.pi)*math.sin(ang), cy+rx*math.cos(t/n*2*math.pi)*math.sin(ang)+ry*math.sin(t/n*2*math.pi)*math.cos(ang)) for t in range(n+1)]
    def ell(cx,cy,rx,ry,c,ang=0): d.polygon([P(*p) for p in ellpts(cx,cy,rx,ry,ang)],fill=c)
    def pinceau(pts,c,w):
        R=w*u/2
        for (x,y) in pts:
            X,Y=P(x,y); d.ellipse([X-R,Y-R,X+R,Y+R],fill=c)
    def seg(a,b,c,w,n=60): pinceau([(a[0]+(b[0]-a[0])*t/n,a[1]+(b[1]-a[1])*t/n) for t in range(n+1)],c,w)
    for x in (40,54,68): pinceau(bez((x,32),(x-7,25),(x+7,19),(x,10)),"white",5.5)
    rr(5,58,22,67,4.5,ROUGE_F); rr(82,58,99,67,4.5,ROUGE_F)
    d.chord([*P(22,34),*P(82,62)],180,360,fill=ROUGE_F)
    ell(52,34,5.5,4.5,ROUGE_F)
    rr(12,46,92,54,4,ROUGE)
    rr(18,52,86,96,14,ROUGE)
    rr(25,60,30,82,2.5,"#ee8061")
    seg((80,98),(75,56),BOIS,4.5); ell(74.2,49,5,8,BOIS,math.radians(-6))
    seg((88,98),(91,58),BOIS_F,4.5); rr(86.5,40,96.5,58,4,BOIS_F)
    ang=math.radians(8)
    seg((97,98),(101,66),ACIER,4)
    for rx in (6.5,3.8,1.0):
        pinceau(ellpts(102.8,53,rx,13,ang,160),ACIER,1.8)
    ell(91,113,18,3,"#e2d3bb")
    rr(73,76,109,113,8,POT)
    rr(71,74,111,81,3.5,POT_B)
    rr(78,88,104,92,2,"#f2e9da")
    return im.resize((S,S),Image.LANCZOS)
if __name__=="__main__":
    for s in (180,192,512): icone(s).save(f"icon-{s}.png")
    icone(512).save("/tmp/icone-finale.png")
