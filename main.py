import json,os,sys,urllib.request as u
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q>>2;f=(q&3)*2+((q>>2)&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+(y>>1)
def D(p):return(0,4)if p&3==2 else((0,2)if p<4 else(2,4))
def C(s,q):return q>=28 if s==0 else q<4
def U(b,q,p,t,c,o,s):
 a=0
 for d in range(*D(p)):
  l=J[q][d]
  if l<0 or b[l]:continue
  m=S[q][d];v=b[m]
  if not v or v>>2==s:continue
  a=1;b[m]=0;t.append(l);c.append(m)
  if p&3==1 and C(s,l):o.append((tuple(t),tuple(c),1))
  else:U(b,l,p,t,c,o,s)
  c.pop();t.pop();b[m]=v
 if not a and c:o.append((tuple(t),tuple(c),0))
def G(b,s,o):
 for q in range(32):
  p=b[q]
  if p and p>>2==s:b[q]=0;U(b,q,p,[q],[],o,s);b[q]=p
def L(b,s):
 o=[];G(b,s,o)
 if o:return o
 for q in range(32):
  p=b[q]
  if p and p>>2==s:
   for d in range(*D(p)):
    t=S[q][d]
    if t>=0 and not b[t]:o.append(((q,t),(),1 if p&3==1 and C(s,t) else 0))
 return o
def M(b,w):
 t,c,k=w;f=w[0][0];e=w[0][-1];p=b[f];a=[]
 for x in c:a.append(b[x]);b[x]=0
 b[f]=0;b[e]=p+1 if k else p
 return(f,e,p,a)
def N(b,w,u):
 f,e,p,a=u;b[e]=0;b[f]=p
 for x,y in zip(w[1],a):b[x]=y
P=(0,4,8,12,18,26,40,0)
def A1(r,f):return P[r]+(3 if 2<=f<=5 else-2)
def A2(r,f):return 6 if 2<=r<=5 and 2<=f<=5 else(-4 if f in(0,7)or r in(0,7)else 0)
def V(b,s):
 v=0;m=0;t=0
 for q in range(32):
  p=b[q]
  if not p:continue
  t+=1;r=q>>2;f=(q&3)*2+((q>>2)&1)
  if p==1:x=100+A1(r,f);m+=100;v+=x
  elif p==2:x=300+A2(r,f);m+=300;v+=x
  elif p==5:x=100+A1(7-r,7-f);m-=100;v-=x
  else:x=300+A2(7-r,7-f);m-=300;v-=x
 if m>0:v+=(24-t)*2
 elif m<0:v-=(24-t)*2
 return v if s==0 else-v
A=100000;B=30000;n=0;T={};H={}
class O(Exception):pass
def Q(b,s,a,z,y):
 global n;n+=1
 if n>B:raise O
 v=V(b,s)
 if v>=z:return z
 if v>a:a=v
 if y>48:return a
 o=[];G(b,s,o)
 if not o:return a
 o.sort(key=lambda w:-len(w[1]))
 for w in o:
  u=M(b,w)
  try:v=-Q(b,s^1,-z,-a,y+1)
  finally:N(b,w,u)
  if v>a:a=v
  if a>=z:break
 return a
def R(b,s,d,a,z,y):
 global n;n+=1
 if n>B:raise O
 if d<=0:return Q(b,s,a,z,y)
 w=L(b,s)
 if not w:return-A+y
 k=(bytes(b),s);e=T.get(k);t=None;a0=a
 if e and e[0]>=d:
  t=e[3]
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=z:return e[1]
  if e[2]==-1 and e[1]<=a:return e[1]
 w.sort(key=lambda m:(-(100000 if m==t else 0)-len(m[1])*100-(50 if m[2]else 0)-H.get((s,m[0][0],m[0][-1]),0)))
 x=-A;c=None
 for m in w:
  u=M(b,m)
  try:v=-R(b,s^1,d-1,-z,-a,y+1)
  finally:N(b,m,u)
  if v>x:x=v;c=m
  if v>a:a=v
  if a>=z:break
 if c is not None and a<z:H[(s,c[0][0],c[0][-1])]=H.get((s,c[0][0],c[0][-1]),0)+d*d
 T[k]=(d,x,-1 if x<=a0 else(1 if x>=z else 0),c)
 return x
def K(b,s):
 global n
 w=L(b,s)
 if len(w)==1:return w[0]
 n=0;c=w[0];e=0;y=0
 try:
  for d in range(1,40):
   a=-A;g=-A;h=c
   w.sort(key=lambda m:(-(100000 if m==c else 0)-len(m[1])*100))
   for m in w:
    u=M(b,m)
    try:v=-R(b,s^1,d-1,-A,-a,1)
    finally:N(b,m,u)
    if v>g:g=v;h=m
    if v>a:a=v
   e=d;y=g;c=h
 except O:pass
 print(X(c),y,e,("up"if y>50 else"dn"if y<-50 else"=="),file=sys.stderr)
 return c
F="abcdefgh"
def P2(t):
 z=t.split();d={".":0,"b":1,"B":2,"w":5,"W":6}
 return([d[c]for c in z[0]],0 if z[1]=="b" else 1)
def W(q):
 r=q>>2;f=(q&3)*2+((q>>2)&1)
 return F[f]+str(r+1)
def X(w):return "".join(W(q)for q in w[0])
def Y(p,o):
 q=u.Request(E+p,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except u.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
while 1:
 g=Y("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s=P2(g["position"]);g=Y("/move",{"game":g["game"],"move":X(K(b,s))})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
