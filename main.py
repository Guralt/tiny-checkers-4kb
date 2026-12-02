import json as j,os,sys,urllib.request as u,urllib.error as e
A=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
def P(p,b):
 r=u.Request(A+p,data=j.dumps(b).encode())
 try:
  with u.urlopen(r)as x:return j.load(x)
 except e.HTTPError as v:sys.exit(p+" "+str(v.code))
R=[i//4 for i in range(32)]
Q=[(i%4)*2+i//4%2 for i in range(32)]
N=[F[Q[i]]+str(R[i]+1)for i in range(32)]
DV=[(1,-1),(1,1),(-1,-1),(-1,1)]
ST=[[-1]*4 for _ in range(32)]
J=[[(-1,-1)]*4 for _ in range(32)]
for i in range(32):
 for d,(a,c) in enumerate(DV):
  r1,f1=R[i]+a,Q[i]+c
  if 0<=r1<8 and 0<=f1<8:
   ST[i][d]=r1*4+(f1-r1%2)//2
   r2,f2=r1+a,f1+c
   if 0<=r2<8 and 0<=f2<8:J[i][d]=(ST[i][d],r2*4+(f2-r2%2)//2)
CR=(7,0)
W=[0,3,8,15,24,35,50,0]
M=[0]*32
K=[0]*32
for i in range(32):
 r,f=R[i],Q[i];v=W[r]
 if 2<=r<=5 and 2<=f<=5:v+=4
 if f==0 or f==7:v-=2
 if r==0:v+=10 if f in(2,6)else 5 if f==4 else 0
 M[i]=100+v
 c=min(f,7-f)+min(r,7-r);K[i]=300+3*c-6
E=[[0]*32,M,K,[-M[31-i]for i in range(32)],[-K[31-i]for i in range(32)]]
VL=[0,100,300,100,300]
DD=[0,(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
def V(b,s):
 t=m=n=0
 for i,p in enumerate(b):
  if p:t+=E[p][i];m+=100 if p%2 else 300;n+=1
 t+=m*(24-n)//96
 return t if s==0 else-t
def _j(b,q,k,d,t,a,o,s):
 y=0
 for x in d:
  w,z=J[q][x]
  if z>=0 and b[z]==0:
   p=b[w]
   if p and(p-1)//2!=s:
    y=1;b[w]=0;n=t|1<<w
    if not k and R[z]==CR[s]:o.append(a|z<<5|1<<10|n<<11)
    else:_j(b,z,k,d,n,a,o,s)
    b[w]=p
 if not y and t:o.append(a|q<<5|t<<11)
def G(b,s):
 c=[]
 for i in range(32):
  p=b[i]
  if p and(p-1)//2==s:
   k=p%2==0;b[i]=0;_j(b,i,k,DD[p],0,i,c,s);b[i]=p
 if c:return c,1
 v=[]
 for i in range(32):
  p=b[i]
  if p and(p-1)//2==s:
   k=p%2==0
   for x in DD[p]:
    t=ST[i][x]
    if t>=0 and b[t]==0:v.append(i|t<<5|(0 if k else R[t]==CR[s])<<10)
 return v,0
def D(b,m):
 f=m&31;t=m>>5&31;c=m>>10&1;g=m>>11;p=b[f];o=b[:];o[f]=0
 while g:
  l=g&-g;g^=l;o[l.bit_length()-1]=0
 o[t]=p+1 if c else p
 return o
T={};H=[[0]*32 for _ in range(32)];KL=[[0,0]for _ in range(99)];NC=[0];L=[20000];AB=[0]
def S(b,s,d,a,be,y,q):
 NC[0]+=1
 if AB[0]:return 0
 if NC[0]>L[0]:AB[0]=1;return 0
 if q>=40:return 0
 v,c=G(b,s)
 if not v:return-100000+y
 if d<=0 and not c:return V(b,s)
 if d<0:d=0
 k=(bytes(b),s,q);r=T.get(k);tm=-1
 if r and r[0]>=d:
  z=r[1]
  if r[2]==0:return z
  if r[2]==1 and z>=be:return z
  if r[2]==2 and z<=a:return z
  tm=r[3]
 w=[]
 for m in v:
  if m==tm:sc=1<<30
  elif m>>11:
   cp=m>>11;sv=0;g=cp
   while g:
    l=g&-g;g^=l;sv+=VL[b[l.bit_length()-1]]
   sc=10000+sv+(300 if(m>>10)&1 else 0)
  else:
   sc=H[m&31][m>>5&31]
   if m==KL[y][0]or m==KL[y][1]:sc+=5000
  w.append((-sc,m))
 w.sort()
 best=-100001;bm=v[0];a0=a
 for _,m in w:
  nq=0 if m>>11 else q+1
  sc=-S(D(b,m),1-s,d-1,-be,-a,y+1,nq)
  if AB[0]:return 0
  if sc>best:best=sc;bm=m
  if sc>a:a=sc
  if a>=be:
   if not(m>>11)and not((m>>10)&1):
    if KL[y][0]!=m:KL[y][1]=KL[y][0];KL[y][0]=m
    H[m&31][m>>5&31]+=d*d+1
   break
 fl=1 if best>=be else(2 if best<=a0 else 0)
 T[k]=(d,best,fl,bm)
 if len(T)>200000:T.clear()
 return best
def C(b,s,q):
 v,c=G(b,s)
 if len(v)==1:return v[0]
 o=v[:];best=v[0];n=32-b.count(0)
 L[0]=12000*(1+(n<=14)+(n<=8))
 NC[0]=0;AB[0]=0
 for d in range(1,13):
  a=-100001;sc=[]
  for m in o:
   nq=0 if m>>11 else q+1
   w=-S(D(b,m),1-s,d-1,-100001,-a,1,nq)
   if AB[0]:break
   sc.append((w,m))
   if w>a:a=w
  if AB[0]or not sc:break
  sc.sort(key=lambda t:-t[0]);o=[m for _,m in sc];best=o[0]
  if sc[0][0]>99900:break
 return best
def Y(legal,m):
 f=N[m&31];t=N[m>>5&31];c=(m>>11).bit_count()
 for s in legal:
  if s[:2]==f and s[-2:]==t and(c==0 or len(s)//2==c+1):return s
 return legal[0]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split();b=[".bBwW".index(ch)for ch in z[0]]
  m=C(b,0 if z[1]=="b" else 1,int(z[2]))
  g=P("/move",{"game":g["game"],"move":Y(g["legal_moves"],m)})
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
