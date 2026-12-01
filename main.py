import os,json,urllib.request as u
N=12000
B=0
T={}
NB=[];PM=[];PK=[];MI=[]
for s in range(32):
 r=s//4;f=s%4*2+(r&1);v=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x=r+a;y=f+b;v.append(x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 else -1)
 NB.append(v);PM.append((0,1,2,3,4,6,8,12)[r]);PK.append(3-(abs(2*r-7)+abs(2*f-7))//4);q=7-r;MI.append(q*4+(f-(q&1))//2)
def ps(b,t,m):
 s=0
 while b:
  l=b&-b;i=l.bit_length()-1;s+=t[MI[i]] if m else t[i];b^=l
 return s
def ev(a,b,c,d):
 p,q,r,s=map(int.bit_count,(a,b,c,d))
 n=p+q+r+s;m=(p-r)*100+(q-s)*175
 e=m+ps(a,PM,0)-ps(c,PM,1)+ps(b,PK,0)-ps(d,PK,1)+5*(((a|b)&15).bit_count()-(((c|d)>>28)&15).bit_count())
 return e+m*(24-n)//16
def jp(P,bl,s,m,l,k):
 Q=list(P);o=0 if bl else 2;e=2-o
 if (Q[e]>>m)&1:Q[e]&=~(1<<m)
 else:Q[e+1]&=~(1<<m)
 Q[o+k]&=~(1<<s)
 c=0 if k else (l//4==7 if bl else l//4==0)
 Q[o+1 if c or k else o]|=1<<l
 return tuple(Q),c
def cx(P,bl,s,k,p,cm):
 o=0 if bl else 2;e=2-o;en=P[e]|P[e+1];oc=P[0]|P[1]|P[2]|P[3]
 for d in (range(4) if k else range(2) if bl else range(2,4)):
  m=NB[s][d]
  if m<0 or not(en>>m)&1:continue
  l=NB[m][d]
  if l<0 or(oc>>l)&1:continue
  Q,c=jp(P,bl,s,m,l,k)
  if c:yield p+(l,),cm|(1<<m),1
  else:
   g=0
   for q in cx(Q,bl,l,k,p+(l,),cm|(1<<m)):g=1;yield q
   if not g:yield p+(l,),cm|(1<<m),0
def gn(P,bl):
 o=0 if bl else 2;R=[];b=P[o]|P[o+1]
 while b:
  l=b&-b;s=l.bit_length()-1;b^=l;R+=list(cx(P,bl,s,(P[o+1]>>s)&1,(s,),0))
 if R:return R
 oc=P[0]|P[1]|P[2]|P[3];b=P[o]|P[o+1]
 while b:
  l=b&-b;s=l.bit_length()-1;b^=l;k=(P[o+1]>>s)&1
  for d in (range(4) if k else range(2) if bl else range(2,4)):
   t=NB[s][d]
   if t>=0 and not(oc>>t)&1:R.append(((s,t),0,not k and(t//4==7 if bl else t//4==0)))
 return R
def ap(P,bl,v):
 p,cm,c=v;o=0 if bl else 2;e=2-o;Q=list(P);k=(P[o+1]>>p[0])&1
 Q[o]&=~(1<<p[0]);Q[o+1]&=~(1<<p[0]);Q[e]&=~cm;Q[e+1]&=~cm
 Q[o+1 if k or c else o]|=1<<p[-1]
 return tuple(Q)
class X(Exception):pass
def qs(P,bl,a,b):
 global B;B+=1
 if B>=N:raise X
 s=ev(*P)
 if not bl:s=-s
 m=gn(P,bl)
 if not m:return -100000
 if s>=b:return s
 if s>a:a=s
 for v in m:
  if not v[1]:continue
  w=-qs(ap(P,bl,v),not bl,-b,-a)
  if w>=b:return w
  if w>a:a=w
 return a
def nm(P,bl,d,a,b):
 global B;B+=1
 if B>=N:raise X
 if d<=0:return qs(P,bl,a,b)
 h=hash((P,bl))
 e=T.get(h)
 if e and e[0]>=d:return e[1]
 m=gn(P,bl)
 if not m:return -100000-d
 bv=-10**9;bm=0
 for v in sorted(m,key=lambda v:(0 if e and e[2]==v else 1,-v[1],-v[2])):
  w=-nm(ap(P,bl,v),not bl,d-1,-b,-a)
  if w>bv:bv=w;bm=v
  if w>a:a=w
  if a>=b:break
 T[h]=(d,bv,bm)
 return bv
def rt(P,bl,m):
 if len(m)==1:return m[0]
 global B;B=0;best=m[0];d=1
 while d<=14:
  try:
   bv=-10**9;bb=best
   for v in sorted(m,key=lambda v:(0 if v==best else 1,-v[1],-v[2])):
    w=-nm(ap(P,bl,v),not bl,d-1,-10**9,10**9)
    if w>bv:bv=w;bb=v
   best=bb;d+=1
  except X:break
 return best
def post(url,j):
 return json.loads(u.urlopen(u.Request(url,json.dumps(j).encode(),{"Content-Type":"application/json"}),timeout=9).read())
def gt(d,*ks):
 for k in ks:
  if k in d:return d[k]
def dec(s,o):
 d=''.join(c for c in s if c.isdigit())
 return tuple(int(d[i:i+2])-o for i in range(0,len(d),2))
def main():
 base=os.environ.get("MAKEFUN_ENV_URL","").rstrip("/")
 G=base+"/game";M=base+"/move"
 while 1:
  g=post(G,{})
  if isinstance(g,dict) and isinstance(g.get("game"),dict):g=g["game"]
  if gt(g,"done","trial_done","finished"):break
  p=gt(g,"position","board","fen")
  if not p or len(p)<32:break
  lm=gt(g,"legal_moves","moves","legalMoves")or[]
  if not lm:break
  P=[0,0,0,0]
  for i,c in enumerate(p[:32]):
   if c in"bBwW":P["bBwW".index(c)]|=1<<i
  P=tuple(P);bl=True;r=p[32:].strip()
  if r and r[0] in"bw":bl=r[0]=="b"
  else:
   s=gt(g,"side","turn","color","colour")
   if s:bl=str(s).lower().startswith("b")
  mv=gn(P,bl);ch=rt(P,bl,mv) if mv else None;ms=lm[0]
  if ch:
   S=set(x[0] for x in mv)
   for o in(0,1):
    if all(dec(x,o) in S for x in lm):ms="".join("%02d"%(x+o) for x in ch[0]);break
  gi=gt(g,"game","game_id","id")
  post(M,{"game":gi,"game_id":gi,"move":ms})
if __name__=="__main__":main()
