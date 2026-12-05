import sys
import zlib,struct
GW,GH=33,41
def rr(x0,y0,w,h,r):
    def f(px,py):
        cx,cy=px+.5,py+.5
        if cx<x0 or cx>x0+w or cy<y0 or cy>y0+h: return False
        dx=max(x0+r-cx,0,cx-(x0+w-r)); dy=max(y0+r-cy,0,cy-(y0+h-r))
        return dx*dx+dy*dy<=r*r
    return f
def render(S,out,pal):
    g=[[None]*GW for _ in range(GH)]
    for y in range(GH):
        for x in range(GW):
            for id,f in S:
                if f(x,y): g[y][x]=id
    grp=lambda i:'A' if i in('i','m','n','n2') else 'C' if i in('r','k','n3','n4') else 'T' if i in('t','tn') else i
    at=lambda a,b: None if a<0 or b<0 or a>=GW or b>=GH else g[b][a]
    W,H=GW+8,GH+6
    hexc=lambda s:tuple(int(s[i:i+2],16) for i in (1,3,5))
    px=[[hexc(pal['bg'])]*W for _ in range(H)]
    for y in range(GH):
        for x in range(GW):
            id=g[y][x]
            if id is None: continue
            nb=[at(x+1,y),at(x-1,y),at(x,y+1),at(x,y-1)]
            if None in nb: col=pal['o']
            else:
                diff=[v for v in (at(x+1,y),at(x,y+1)) if v!=id and id not in ('n','n2','n3','n4','tn')]
                if diff:
                    same=all(grp(v)==grp(id) for v in diff)
                    col=(pal['aL'] if grp(id)=='A' else pal['cL'] if grp(id)=='C' else pal.get('tL',pal['o']) if grp(id)=='T' else pal['o']) if same else pal['o']
                else: col=pal.get(id,pal['s'])
            px[3+y][4+x]=hexc(col)
    s=12
    raw=b''.join(b'\x00'+b''.join(bytes(px[y//s][x//s]) for x in range(W*s)) for y in range(H*s))
    def ch(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    open(out,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',W*s,H*s,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b''))
diag={'bg':'#FFFFFF','o':'#222222','s':'#F4F4F4','p':'#F4F4F4','w':'#F4F4F4','i':'#FFB3C7','m':'#FFB3C7','n':'#FFE3EC','n2':'#FFE3EC','aL':'#E57A9A','t':'#FFE066','tn':'#FFF4BF','r':'#B9A6E8','k':'#B9A6E8','cL':'#8B74C9'}
def cap(ax,ay,bx,by,r):
    def f(px,py):
        cx,cy=px+.5,py+.5
        dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy
        t=max(0,min(1,((cx-ax)*dx+(cy-ay)*dy)/L))
        qx,qy=ax+t*dx-cx,ay+t*dy-cy
        return qx*qx+qy*qy<=r*r
    return f
