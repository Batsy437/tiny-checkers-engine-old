import os,json,urllib.request as u
NB=[];JM=[]
for s in range(64):
 f=s%8
 NB+=[tuple(s+z if 0<=s+z<64 and(f>0 if z in(7,-9)else f<7)else-1 for z in(7,9,-9,-7))]
 JM+=[tuple((s+z,s+2*z)if 0<=s+2*z<64 and(f>1 if z in(7,-9)else f<6)else(-1,-1)for z in(7,9,-9,-7))]
A=(6,2,0,4,8,14,22,0);C=(-3,1,4,4,4,4,1,-3);D=(0,2,4,4,4,4,2,0);E=(-4,2,6,6,6,6,2,-4)
PM=[A[q//8]+C[q%8]for q in range(64)];PK=[D[q//8]+E[q%8]for q in range(64)]
Z=((PM,100),(PK,250),(PM,-100),(PK,-250))
T={};N=0;BUD=20000
class X(Exception):pass
def cs(m):return-m[2].bit_count()
def bt(b):
 while b:
  l=b&-b;yield l.bit_length()-1;b^=l
def ev(B,bl):
 s=0;n=0
 for i,(P,v)in enumerate(Z):
  for q in bt(B[i]):s+=v+(P[q]if v>0 else -P[63-q]);n+=1
 s+=(s*(24-n))//64
 return s if bl else-s
def dfs(s,g,B,bl,kg,cp,out):
 o=0 if bl else 2;e=2-o
 eb=B[e]|B[e+1];oc=B[0]|B[1]|eb;f=0
 for d in(range(4)if kg else((0,1)if bl else(2,3))):
  m,t=JM[s][d]
  if t>=0 and(eb>>m)&1 and not(oc>>t)&1:
   f=1
   C=list(B);C[o+kg]&=~(1<<s);C[e]&=~(1<<m);C[e+1]&=~(1<<m)
   if(not kg and((t>=56)if bl else(t<8))):out.append((g,t,cp|(1<<m),1))
   else:C[o+kg]|=1<<t;dfs(t,g,tuple(C),bl,kg,cp|(1<<m),out)
 if not f and cp:out.append((g,s,cp,0))
def gen(B,bl):
 o=0 if bl else 2;oc=B[0]|B[1]|B[2]|B[3];out=[]
 for s in bt(B[o]|B[o+1]):dfs(s,s,B,bl,(B[o+1]>>s)&1,0,out)
 if out:return list(dict.fromkeys(out))
 for s in bt(B[o]):
  for d in((0,1)if bl else(2,3)):
   t=NB[s][d]
   if t>=0 and not(oc>>t)&1:out.append((s,t,0,(t>=56)if bl else(t<8)))
 for s in bt(B[o+1]):
  for d in range(4):
   t=NB[s][d]
   if t>=0 and not(oc>>t)&1:out.append((s,t,0,0))
 return out
def do(B,bl,m):
 f,t,cp,cr=m;o=0 if bl else 2;e=2-o;C=list(B)
 if(C[o]>>f)&1:C[o]&=~(1<<f);C[o+1 if cr else o]|=1<<t
 else:C[o+1]&=~(1<<f);C[o+1]|=1<<t
 C[e]&=~cp;C[e+1]&=~cp
 return tuple(C)
def qs(B,bl,al,be,pl,mv):
 global N;N+=1
 if N>BUD:raise X
 if not mv:return-99999+pl
 if not mv[0][2]:return ev(B,bl)
 st=ev(B,bl)
 if st>=be:return be
 a=max(al,st)
 mv.sort(key=cs)
 for m in mv:
  nb=do(B,bl,m)
  sc=-qs(nb,not bl,-be,-a,pl+1,gen(nb,not bl))
  if sc>=be:return be
  if sc>a:a=sc
 return a
def sr(B,bl,d,al,be,pl):
 global N;N+=1
 if N>BUD:raise X
 ky=B+(bl,)
 e=T.get(ky);tt=None
 if e and e[0]>=d:
  tt=e[3]
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  elif e[2]==2:be=min(be,e[1])
  if al>=be:return e[1]
 ao=al;bo=be
 mv=gen(B,bl)
 if not mv:return-99999+pl
 if d<=0:return qs(B,bl,al,be,pl,mv)
 mv.sort(key=lambda m:(10000 if tt==(m[0],m[1])else 0)+(5000 if m[2]else 0)+m[2].bit_count()*100,reverse=True)
 bs=-10**9;bmv=None;a=al
 for m in mv:
  nb=do(B,bl,m)
  sc=-sr(nb,not bl,d-1,-be,-a,pl+1)
  if sc>bs:bs=sc;bmv=(m[0],m[1])
  if sc>a:a=sc
  if a>=be:break
 T[ky]=(d,bs,2 if bs<=ao else 1 if bs>=bo else 0,bmv)
 if len(T)>4e5:T.clear()
 return bs
def rt(B,bl,mv):
 global N;N=0
 mv.sort(key=cs)
 bs=mv[0]
 for d in range(1,13):
  try:
   a=-10**9;bmv=bs
   for m in mv:
    nb=do(B,bl,m)
    sc=-sr(nb,not bl,d-1,-10**9,-a,1)
    if sc>a:a=sc;bmv=m
   bs=bmv
   mv.remove(bs);mv.insert(0,bs)
  except X:break
 return bs
U=os.environ['MAKEFUN_ENV_URL']
def post(p,o):
 for _ in range(3):
  try:
   q=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
   with u.urlopen(q,timeout=9)as r:return json.load(r)
  except Exception:pass
 raise RuntimeError
def pp(p):
 b,sd,nc=p.split();B=[0,0,0,0]
 for i,ch in enumerate(b):
  if ch!='.':B['bBwW'.index(ch)]|=1<<(2*i+(i//4&1))
 return tuple(B),sd=='b'
def pm(mv,B,bl):
 q=[(ord(mv[i])-97)+(int(mv[i+1])-1)*8 for i in range(0,len(mv),2)];f=q[0];t=q[-1];cp=0
 for a,b in zip(q,q[1:]):
  if abs(b-a)>10:cp|=1<<((a+b)//2)
 cr=(bl and(B[0]>>f)&1 and t>=56)or((not bl)and(B[2]>>f)&1 and t<8)
 return(f,t,cp,cr)
if __name__=='__main__':
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   B,bl=pp(g['position']);lm=g['legal_moves']
   if len(lm)==1:mv=lm[0]
   else:
    ms=[pm(x,B,bl)for x in lm]
    b=rt(B,bl,ms[:])
    mv=lm[ms.index(b)]
   if mv not in lm:mv=lm[0]
   g=post('/move',{'game':g['game'],'move':mv})
