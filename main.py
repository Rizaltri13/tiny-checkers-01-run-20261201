import json,os,urllib.request as u
M=100000;V=175
E=[(lambda a,b:a*4+(b>>1)if 0<=a<8 and 0<=b<8 else-1)((q>>2)+(1,1,-1,-1)[d],((q&3)*2+(q>>2&1))+(-1,1,-1,1)[d])for q in range(32)for d in range(4)]
J=[E[E[i]*4+i%4]if E[i]>=0 else-1 for i in range(128)]
R=(0xF<<28,15)
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
O=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
H=0x9E3779B9;T={};Y=[0]*260;A_=[]
Q=lambda s,d:s-d*(s>M-128)+d*(s<-M+128)
def e():
 m=p=0
 for u,g in((B,1),(W,-1)):
  while u:
   a=u&-u;u^=a;a=a.bit_length()-1;b=a if g>0 else 31-a;k=K>>a&1
   m+=g*(V if k else 100);p+=g*(O[b]if k else P[b])
 return (m+p+int(m*(24-(B|W).bit_count())/96))*(1-2*s)
def z(v):
 for i in range(len(U)-1,-1,-1):
  if U[i]&31!=v&31:break
  if U[i]==v:return
 U.append(v)
def j(a,b,c,d,e,f,g,h,i):
 k=0
 for l in range(d,e+1):
  n=J[b*4+l]
  if n<0 or g>>n&1:continue
  o=E[b*4+l]
  if not h>>o&1:continue
  k=1;q=f|1<<o
  z(a|n<<5|1<<10|q<<11)if not c and i>>n&1 else j(a,n,c,d,e,q,g&~(1<<o),h&~(1<<o),i)
 if not k and f:z(a|b<<5|f<<11)
def g():
 global U
 us,th=(B,W)if s==0 else(W,B);U=[];o=B|W;u=us
 while u:
  a=u&-u;u^=a;a=a.bit_length()-1;k=K>>a&1
  if k:j(a,a,1,0,3,0,o&~(1<<a),th,R[s])
  else:j(a,a,0,2*s,2*s+1,0,o&~(1<<a),th,R[s])
 if U:return U
 u=us
 while u:
  a=u&-u;u^=a;a=a.bit_length()-1;k=K>>a&1
  d,e=(0,3)if k else(2*s,2*s+1)
  for l in range(d,e+1):
   n=E[a*4+l]
   if n<0 or o>>n&1:continue
   U.append(a|n<<5|(1<<10 if not k and R[s]>>n&1 else 0))
 return U
def m(v):
 global B,W,K,s,t,y
 A_.append((B,W,K,s,t));a,b,c,w=v&31,v>>5&31,v>>10&1,v>>11
 if s==0:B^=1<<a|1<<b;W&=~w
 else:W^=1<<a|1<<b;B&=~w
 if K>>a&1:K^=1<<a|1<<b
 elif c:K|=1<<b
 K&=~w;t=0 if w else t+1;s^=1;y+=1
def x():
 global B,W,K,s,t,y
 B,W,K,s,t=A_.pop();y-=1
def k():
 return (B*H^W*0x85EBCA6B^K*0xC2B2AE35^s*0x27D4EB2F^t*0x165667B1^(C-y)*H)&(1<<64)-1
def o(v,a,b):
 d=[]
 for i in range(len(v)):
  e=v[i];f=e>>11;q=600 if e==b else 500+f.bit_count()*4+(f&K).bit_count()if f else 400 if e>>10&1 else 301 if e==Y[a*2]else 300 if e==Y[a*2+1]else 0
  d.append((-q,i))
 d.sort()
 return [v[i] for _,i in d]
def f(a,b,c,d):
 global n,L,X
 n+=1
 if L and n>=L:X=1;return 0
 if t>=40:return 0
 v=g()
 if not v:return -M+d
 if y>=C:return 0
 h=v[0]>>11!=0
 if a<=0 and not h:return e()
 x_=k();r=T.get(x_,(0,0,0,-1));u=r[3]
 if r[0]>=a:
  S=Q(r[2],d)
  if r[1]==1 or r[1]==2 and S>=c or r[1]==3 and S<=b:return S
 v=o(v,d,u);p=b;A=-M-1;D=v[0];F=D>>11
 for i in range(len(v)):
  G=v[i];J=G>>11;m(G);r_=i>=3 and a>=3 and J==0 and not G>>10&1 and G!=u
  S=-f(a-1-r_,-c,-b,d+1)
  if r_ and not X and S>b:S=-f(a-1,-c,-b,d+1)
  x()
  if X:return 0
  if S>A:A,D,F=S,G,J
  if S>b:b=S
  if b>=c:
   if J==0 and not G>>10&1 and Y[d*2]!=G:Y[d*2+1]=Y[d*2];Y[d*2]=G
   break
 S=Q(A,d)
 T[x_]=(a,3 if A<=p else 2 if A>=c else 1,S,D)
 return A
def d(v):
 global n,L,X
 l=len(v)
 if l==1:return 0
 o=list(range(l));b=0;n=0
 for a in range(1,15):
  L=10000*(a>1);X=0;z=-M-1;u={}
  for i in o:
   m(v[i]);s_=-f(a-1,-M-1,-z,1);x()
   if X:break
   u[i]=s_;z=max(z,s_)
  if X:break
  o.sort(key=lambda i:-u[i]);b=o[0]
  if u[b]>=M-128:break
 return b
F=os.environ["MAKEFUN_ENV_URL"]
def q(a,b):
 with u.urlopen(u.Request(F+a,data=json.dumps(b).encode())) as v:return json.load(v)
def p(a):
 global B,W,K,s,t
 b,s,t=a.split();B=W=K=0
 for i,c in enumerate(b):B|=(c in 'bB')<<i;W|=(c in 'wW')<<i;K|=(c in 'BW')<<i
 s=0 if s=='b' else 1;t=int(t)
def w(a):
 q=[a[i:i+2]for i in range(0,len(a),2)];b,c=[(int(x[1])-1)*4+(ord(x[0])-97>>1)for x in(q[0],q[-1])];d=0
 for e,f in zip(q,q[1:]):
  if abs(int(f[1])-int(e[1]))==2:d|=1<<((int(e[1])+int(f[1]))//2-1)*4+(((ord(e[0])+ord(f[0]))//2-97)>>1)
 return b|c<<5|(1<<10 if not K>>b&1 and R[s]>>c&1 else 0)|d<<11
def c(a,b):
 p(a);A_.clear();z=list(map(w,b));return b[d(z)]
if __name__=="__main__":
 while 1:
  G=q("/game",{})
  if G["status"]=="done":break
  y=G["plies"];C=G["max_plies"]
  while G["status"]=="your_move":G=q("/move",{"game":G["game"],"move":c(G["position"],G["legal_moves"])});y=G["plies"]
