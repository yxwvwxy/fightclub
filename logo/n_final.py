import importlib.util,sys
spec=importlib.util.spec_from_file_location('h',__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'hand.py'));h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
rr,cap=h.rr,h.cap
# thumb tip ends at the ring finger's right edge (x=23)
tc=cap(5,23,18.6,8.2,3.4)
# find thumb's bottom-right visible cell above the ring top (row 10)
row=10
xs=[x for x in range(h.GW) if tc(x,row)]
cx=max(xs)
cut=lambda x,y: (x,y) in {(cx,row),(cx+1,row-1)}
p1r=rr(4,6,19,27,5)
# palm right of the pinky slopes down from the pinky's top instead of a square corner
p2r=rr(4,12,26.4,21,4)
# taper the bottom of the palm toward the wrist, one pixel per row
taper=lambda x,y: y>=28 and (x<4+(y-27) or x>29-(y-27))
# nothing above the ring finger to the right of the thumb: keep the palm out of that corner
p1=lambda x,y: p1r(x,y) and not (y<11 and x>=17) and not taper(x,y)
S=[('w',rr(10,32,14,8,1)),('p',lambda x,y: p1(x,y) and not cut(x,y)),('p',lambda x,y: p2r(x,y) and not ((x==28 and y<14) or (x>=29 and y<16)) and not taper(x,y)),
('k',rr(23,12,5,14,2.5)),
('t',lambda x,y: tc(x,y) and not cut(x,y)),('tn',lambda x,y:(x,y) in {(17,6),(18,6),(19,6),(17,7)}),
('r',rr(17,11,6,17,1)),
('i',rr(4,4,7,18,3)),('m',rr(11,3,6,17,3)),
('n',rr(6,17,3,4,0)),('n2',rr(12,15,3,4,0)),('n4',rr(24,21,2,4,0)),('n3',rr(18,23,3,4,0))]
d=dict(h.diag);d['tL']='#D9B23A';d['n3']=d['n4']='#EFE8FF'
h.render(S,sys.argv[1]+'.png',d)
fin={'bg':'#0A0A1A','o':'#1E0B3A','s':'#F7CDB4','p':'#F7CDB4','w':'#F7CDB4','i':'#F7CDB4','m':'#F7CDB4','n':'#FFF0F5','n2':'#FFF0F5','aL':'#D9A08A','t':'#F7CDB4','tn':'#FFF0F5','tL':'#D9A08A','r':'#F7CDB4','k':'#F7CDB4','cL':'#D9A08A','n3':'#FFF0F5','n4':'#FFF0F5'}
h.render(S,sys.argv[1]+'c.png',fin)
print('cut cell',cx,row)
