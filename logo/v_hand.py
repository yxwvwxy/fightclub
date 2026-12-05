import importlib.util,sys
spec=importlib.util.spec_from_file_location('h',__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'hand.py'));h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
h.GH=62
rr,cap=h.rr,h.cap
D=22  # everything from the N hand moved down to make room for the raised fingers
taper=lambda x,y: y>=28+D and (x<4+(y-27-D) or x>29-(y-27-D))
p1r=rr(4,12+D,19,21,3); p2r=rr(4,12+D,26.4,21,4)
# index base sits 2 rows below the middle finger's base: the palm under the index starts lower
p1=lambda x,y: p1r(x,y) and not (y<11+D and x>=17) and not taper(x,y) and not (x<=9 and y<14+D)
p2=lambda x,y: p2r(x,y) and not ((x==28 and y<14+D) or (x>=29 and y<16+D)) and not taper(x,y) and not (x<=9 and y<14+D)
# extended fingers: full length ~2x the folded visible part (~26 rows), spread into a V, palm side so no nails
# each finger's axis runs back to its own point on the arm (y=62), ordered left to right
# (thumb 9, index 10.5, middle 11, ring 16, pinky 18.5); index leans left, middle leans right so the five lines never cross
def ray(bx,by,ox,L,r,oy=62):
    dx,dy=bx-ox,by-oy; n=(dx*dx+dy*dy)**.5
    return cap(bx,by+3,bx+dx/n*L,by+dy/n*L,r)
idx=ray(7.5,14+D,10.5,22,3.0)
mid=ray(13.5,12+D,11,24,3.0)
# thumb: both segments visible, angled up across the curled ring and little fingers, tip ends on the ring finger
tc=cap(7,25+D,19,17.5+D,3.2)
# curled ring and little fingers lean along their own lines to the arm (ring -> x16, pinky -> x18.5 at y62):
# sheared about their middle row, so tops lean right and bottoms left; nails just slide along, keeping their shape
def lean(f,y0,k):
    # anchored at the finger's top row: visible tops stay flat and in place, lower part slides toward the thumb side
    return lambda x,y: f(x+round(k*(y-y0)),y)
rk,kk=0.14,0.2
rf=lean(rr(17,11+D,6,17,1),11+D,rk)
kf=lean(rr(23,12+D,5,14,2.5),12+D,kk)
rn=-round(rk*(25-11)); kn=-round(kk*(23-12))
# fingers first, palm on top: the finger bases end on the same line as the ring finger's top
S=[('i',idx),('m',mid),('w',rr(10,32+D,14,8,1)),('p',p1),('p',p2),('p',lambda x,y:(x,y)==(10,11+D)),
('k',kf),('r',rf),
('n4',rr(24+kn,21+D,2,4,0)),('n3',rr(18+rn,23+D,3,4,0)),
('t',tc)]
# thumbnail side strip on the thumb's upper edge near the tip
g=[[None]*h.GW for _ in range(h.GH)]
for y in range(h.GH):
    for x in range(h.GW):
        for i,f in S:
            if f(x,y): g[y][x]=i
tops=[(x,min(y for y in range(h.GH) if g[y][x]=='t')) for x in range(15,20) if any(g[y][x]=='t' for y in range(h.GH))]
nail={(x,y+1) for x,y in tops}
S.insert(S.index(('t',tc))+1,('tn',lambda x,y:(x,y) in nail))
X=4
h.GW+=X
S=[(i,(lambda f:(lambda x,y:f(x-X,y)))(f)) for i,f in S]
d=dict(h.diag);d['tL']='#D9B23A';d['n3']=d['n4']='#EFE8FF'
h.render(S,sys.argv[1]+'.png',d)
fin={'bg':'#0A0A1A','o':'#1E0B3A','s':'#F7CDB4','p':'#F7CDB4','w':'#F7CDB4','i':'#F7CDB4','m':'#F7CDB4','n':'#FFF0F5','n2':'#FFF0F5','aL':'#D9A08A','t':'#F7CDB4','tn':'#FFF0F5','tL':'#D9A08A','r':'#F7CDB4','k':'#F7CDB4','cL':'#D9A08A','n3':'#FFF0F5','n4':'#FFF0F5'}
h.render(S,sys.argv[1]+'c.png',fin)
print('ok')
