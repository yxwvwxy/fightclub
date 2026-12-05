import zlib,struct,sys
def load(fn,s=12):
    d=open(fn,'rb').read();i=8;idat=b''
    while i<len(d):
        L=struct.unpack('>I',d[i:i+4])[0];t=d[i+4:i+8]
        if t==b'IHDR': W,H=struct.unpack('>II',d[i+8:i+16])
        if t==b'IDAT': idat+=d[i+8:i+8+L]
        i+=12+L
    raw=zlib.decompress(idat);st=1+W*3
    return [[tuple(raw[y*s*st+1+x*s*3:y*s*st+1+x*s*3+3]) for x in range(W//s)] for y in range(H//s)]
def crop(g,bg):
    ys=[y for y,r in enumerate(g) if any(c!=bg for c in r)]
    xs=[x for x in range(len(g[0])) if any(r[x]!=bg for r in g)]
    return [r[min(xs):max(xs)+1] for r in g[min(ys):max(ys)+1]]
suf=sys.argv[1]; out=sys.argv[2]; neon=len(sys.argv)>3
hx=lambda c:tuple(int(c[i:i+2],16) for i in (1,3,5))
# neon nightclub palette: unified skin, shade lines, pink neon letters
REMAP={hx('#0A0A1A'):hx('#1B1030'),hx('#1E0B3A'):hx('#0B0614'),hx('#F7CDB4'):hx('#FFD3A8'),hx('#D9A08A'):hx('#E89A74'),hx('#FFF0F5'):hx('#FFF6EC')}
PINK=hx('#FF4F9A')
FONT={'V':["o...o","o...o",".o.o.",".o.o.","..o.."],'N':["o...o","oo..o","o.o.o","o..oo","o...o"]}
V=load('Vfin'+suf+'.png'); N=load('Nfin'+suf+'.png'); bg=V[0][0]
hands=[crop(V,bg),crop(V,bg),crop(N,bg)]
gap,mx,my=3,4,3
LS,LG=2,4  # letter scale, gap between wrist and letters
H=max(len(h) for h in hands); W=sum(len(h[0]) for h in hands)+gap*2
LH=(5*LS+LG) if neon else 0
px=[[bg]*(W+2*mx) for _ in range(H+LH+2*my)]
x0=mx
for h in hands:
    oy=my+H-len(h)  # wrists sit on one baseline
    for y,r in enumerate(h):
        for x,c in enumerate(r):
            if c!=bg: px[oy+y][x0+x]=c
    if neon:
        ch_=FONT['VVN'[hands.index(h) if h is not hands[1] else 1]]
        lw=len(ch_[0])*LS; lx=x0+(len(h[0])-lw)//2; ly=my+H+LG
        for yy,row in enumerate(ch_):
            for xx,c in enumerate(row):
                if c=='o':
                    for a in range(LS):
                        for b in range(LS): px[ly+yy*LS+a][lx+xx*LS+b]=PINK
    x0+=len(h[0])+gap
if neon: px=[[REMAP.get(c,c) for c in r] for r in px]
s=12;Wt,Ht=len(px[0]),len(px)
raw=b''.join(b'\x00'+b''.join(bytes(px[y//s][x//s]) for x in range(Wt*s)) for y in range(Ht*s))
def ch(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
open(out,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',Wt*s,Ht*s,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b''))
print(Wt,Ht)
