import json,os,urllib.request as q
U=os.environ["MAKEFUN_ENV_URL"]
N=8000
M=100000
V=200
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for a in range(32):
 r,f=a//4,(a%4)*2+a//4%2
 for d,(x,y) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  b,c=r+x,f+y
  if 0<=b<8 and 0<=c<8:
   S[a][d]=b*4+c//2
   b+=x;c+=y
   if 0<=b<8 and 0<=c<8:J[a][d]=b*4+c//2
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
C=(15<<28,15)
def e(b,w,k):
 m=p=0
 x=b|w;n=x.bit_count()
 while x:
  t=x&-x;a=t.bit_length()-1;x^=t
  v=(b>>a&1)*2-1
  s=a if v>0 else 31-a
  if k>>a&1:m+=v*V;r=s//4;f=s%4*2+r%2;p+=v*(3*(min(f,7-f)+min(r,7-r))-6)
  else:m+=v*100;p+=v*P[s]
 return m+p+int(m*(24-n)/96)
def j(s,a,g,d0,d1,o,t,u,v,y,k):
 f=0
 for d in range(d0,d1+1):
  l=J[a][d]
  if l<0 or o>>l&1:continue
  h=S[a][d]
  if not t>>h&1:continue
  f=1
  n=u|1<<h
  w=v+(V if k>>h&1 else 100)
  if not g and C[y]>>l&1:Y.append(s|l<<5|n<<10|1<<42|w<<43)
  else:j(s,l,g,d0,d1,o^1<<h,t^1<<h,n,w,y,k)
 if not f and u:Y.append(s|a<<5|u<<10|v<<43)
def g(b,w,k,s):
 global Y
 Y=[]
 u=b if s==0 else w
 t=w if s==0 else b
 o=b|w
 m=u
 while m:
  x=m&-m;a=x.bit_length()-1;m^=x
  n=k>>a&1
  d0=0 if n or s==0 else 2
  d1=3 if n else d0+1
  j(a,a,n,d0,d1,o^x,t,0,0,s,k)
 if Y:return Y
 m=u
 while m:
  x=m&-m;a=x.bit_length()-1;m^=x
  n=k>>a&1
  d0=0 if n or s==0 else 2
  d1=3 if n else d0+1
  for d in range(d0,d1+1):
   l=S[a][d]
   if l>=0 and not o>>l&1:Y.append(a|l<<5|(1<<42 if not n and C[s]>>l&1 else 0))
 return Y
def a(b,w,k,s,m):
 f=m&31;t=m>>5&31;c=m>>10&0xFFFFFFFF
 if s==0:b=(b^1<<f)|1<<t;w&=~c
 else:w=(w^1<<f)|1<<t;b&=~c
 n=k>>f&1
 k&=~(1<<f)&~c
 if n or m>>42&1:k|=1<<t
 return b,w,k
class A(Exception):pass
TT={}
def D(b,w,k,s,u,q,d,al,be,cl):
 global n
 n+=1
 if n>L:raise A
 if u>=40:return 0
 c=cl-q
 y=b|w<<32|k<<64|s<<96|u<<97|min(c,30)<<103
 z=TT.get(y)
 v=z[3] if z else 0
 if z and z[0]>=d:
  F=z[1]
  if F>M-200:F-=q
  elif F<-M+200:F+=q
  if z[2]==1 or z[2]==2 and F>=be or z[2]==3 and F<=al:return F
 mv=g(b,w,k,s)
 if not mv:return -M+q
 if c<=0:return 0
 if d<=0 and not mv[0]>>10&0xFFFFFFFF:
  x=e(b,w,k)
  return x if s==0 else -x
 if d<0:d=0
 a0=al
 B=-M-1
 R=mv[0]
 o=lambda m:-((m>>43)+(100 if m>>42&1 else 0)+(100000 if m==v else 5000 if m==K[q*2] or m==K[q*2+1] else H[s*1024+m&1023]>>4))
 for m in sorted(mv,key=o):
  b2,w2,k2=a(b,w,k,s,m)
  x=-D(b2,w2,k2,s^1,0 if m>>10&0xFFFFFFFF else u+1,q+1,d-1,-be,-al,cl)
  if x>B:B=x;R=m
  if x>al:al=x
  if al>=be:
   if not m>>10&0xFFFFFFFF and not m>>42&1:
    if K[q*2]!=m:K[q*2+1]=K[q*2];K[q*2]=m
    H[s*1024+m&1023]+=d*d+1
   break
 F=3 if B<=a0 else 2 if B>=be else 1
 E=B+q if B>M-200 else B-q if B<-M+200 else B
 TT[y]=(d,E,F,R)
 return B
def h(b,w,k,s,u,cl,lg):
 global n,L,PP,H,K
 TT.clear();K=[0]*256;H=[0]*2048
 mv=g(b,w,k,s)
 t={};Q={}
 for m,ms in zip(mv,lg):
  z=(m&31,m>>5&31,m>>10&0xFFFFFFFF)
  t.setdefault(z,m);Q.setdefault(z,ms)
 if len(mv)==1:PP=lg[0];return mv[0]
 mv=list(t.values())
 B=mv[0]
 sc={m:0 for m in mv}
 for d in range(1,13):
  n=0
  L=N if d>1 else 10**9
  al=-M-1
  ol=sorted(mv,key=lambda m:-sc[m])
  try:
   for m in ol:
    b2,w2,k2=a(b,w,k,s,m)
    x=-D(b2,w2,k2,s^1,0 if m>>10&0xFFFFFFFF else u+1,1,d-1,-M-1,-al,cl)
    if x==al and al>-M-1:
     x=-D(b2,w2,k2,s^1,0 if m>>10&0xFFFFFFFF else u+1,1,d-1,-M-1,M+1,cl)
    sc[m]=x
    if x>al:al=x
  except A:break
  B=sorted(mv,key=lambda m:-sc[m])[0]
 PP=Q[(B&31,B>>5&31,B>>10&0xFFFFFFFF)]
 return B
def y(p):
 t,s,u=p.split()
 b=w=k=0
 for i,ch in enumerate(t):
  if ch!=".":
   v=1<<i
   if ch in"bB":b|=v
   else:w|=v
   if ch.isupper():k|=v
 return b,w,k,int(s=="w"),int(u)
O=q.build_opener(q.ProxyHandler({}))
def p(P,B):
 R=q.Request(U+P,data=json.dumps(B).encode())
 try:
  with O.open(R,timeout=30)as r:return json.load(r)
 except Exception:return{"_e":1}
while 1:
 G=p("/game",{})
 if G.get("status")=="done":break
 while G.get("status")=="your_move":
  b,w,k,s,u=y(G["position"])
  h(b,w,k,s,u,400-G.get("plies",0),G["legal_moves"])
  G=p("/move",{"game":G["game"],"move":PP})
  if "_e"in G:G=p("/game",{})
