import json,os,sys,urllib.request as U,urllib.error as E
ENV=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
ROW=[i//4 for i in range(32)]
COL=[(i%4)*2+ROW[i]%2 for i in range(32)]
def S(r,c):
 return r*4+c//2 if 0<=r<8 and 0<=c<8 and (r+c)%2==0 else -1
ST=[];JP=[]
for i in range(32):
 a=[];b=[]
 for dr,dc in((-1,-1),(-1,1),(1,-1),(1,1)):
  t=S(ROW[i]+dr,COL[i]+dc)
  if t>=0:a.append((t,dr))
  m=S(ROW[i]+dr,COL[i]+dc);l=S(ROW[i]+2*dr,COL[i]+2*dc)
  if m>=0 and l>=0:b.append((m,l,dr))
 ST.append(a);JP.append(b)
ADV=[0,0,2,4,7,11,16,0]
P=[];M=[]
for i in range(32):
 P.append(ADV[ROW[i]]+(3 if 2<=ROW[i]<=5 and 2<=COL[i]<=5 else 0)-(1 if COL[i] in(0,7) else 0)+(8 if ROW[i]==0 and COL[i] in(2,6) else 4 if ROW[i]==0 and COL[i]==4 else 0))
 M.append(3*min(COL[i],7-COL[i])+min(ROW[i],7-ROW[i])-6)
def EV(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+P[i]
  elif p==2:s+=130+M[i]
  elif p==-1:s-=100+P[31-i]
  elif p==-2:s-=130+M[31-i]
 return s
TT={};ND=[0];AB=[False];LIM=20000
def MV(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p>0)==(s==1):JM(b,i,p,s,[i],c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p and (p>0)==(s==1):
   k=abs(p)==2
   for t,dr in ST[i]:
    if b[t]==0 and (k or (s==1 and dr==1) or (s==-1 and dr==-1)):m.append((i,t))
 return m
def JM(b,i,p,s,h,o):
 f=False;k=abs(p)==2
 for m,l,dr in JP[i]:
  if (k or (s==1 and dr==1) or (s==-1 and dr==-1)) and b[m] and b[m]*s<0 and b[l]==0:
   f=True;v=b[m];b[i]=0;b[m]=0;b[l]=p;h.append(l)
   if not k and ((s==1 and ROW[l]==7) or (s==-1 and ROW[l]==0)):
    b[l]=p*2;o.append(tuple(h))
   else:JM(b,l,p,s,h,o)
   h.pop();b[l]=0;b[m]=v;b[i]=p
 if not f and len(h)>1:o.append(tuple(h))
def AP(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0;c=0
 for a,z in zip(m,m[1:]):
  if abs(ROW[a]-ROW[z])==2:
   q=S((ROW[a]+ROW[z])//2,(COL[a]+COL[z])//2)
   if n[q]:n[q]=0;c+=1
 n[m[-1]]=p
 if abs(p)==1:
  if p==1 and ROW[m[-1]]==7:n[m[-1]]=2
  if p==-1 and ROW[m[-1]]==0:n[m[-1]]=-2
 return n,c
def QS(b,s,a,z,y):
 ND[0]+=1
 if ND[0]>LIM:AB[0]=True;return 0
 ms=MV(b,s)
 if not ms:return -10000+y
 st=s*EV(b)
 if st>=z:return z
 if st>a:a=st
 cs=[m for m in ms if abs(ROW[m[0]]-ROW[m[1]])==2]
 if not cs:return a
 for m in cs:
  if y>12:break
  n,_=AP(b,m);v=-QS(n,-s,-z,-a,y+1)
  if v>a:a=v
  if a>=z:break
 return a
def SR(b,s,d,a,z,y):
 ND[0]+=1
 if ND[0]>LIM:AB[0]=True;return 0
 k=(tuple(b),s,d)
 if k in TT:
  v,f=TT[k]
  if f==0 or (f==1 and v>=z) or (f==-1 and v<=a):return v
 ms=MV(b,s)
 if not ms:return -10000+y
 if d<=0:return QS(b,s,a,z,y)
 o=a;ms.sort(key=lambda m:-AP(b,m)[1]);r=-10**9
 for m in ms:
  n,_=AP(b,m);v=-SR(n,-s,d-1,-z,-a,y+1)
  if AB[0]:return 0
  if v>r:r=v
  if v>a:a=v
  if a>=z:break
 TT[k]=(r,0 if o<r<z else 1 if r>=z else -1);return r
def CH(b,s,L):
 if len(L)<2:return L[0]
 best=L[0];ND[0]=0
 L.sort(key=lambda m:(-AP(b,m)[1],not(abs(b[m[0]])==1 and ((s==1 and ROW[m[-1]]==7) or (s==-1 and ROW[m[-1]]==0)))))
 for d in(2,4,6,8,10):
  AB[0]=False;cb=None;cs=-10**9;a=-10**9
  for m in L:
   n,_=AP(b,m);v=-SR(n,-s,d-1,-10**9,-a,1)
   if AB[0]:break
   if v>cs:cs,cb=v,m
   if v>a:a=v
  if not AB[0] and cb:
   best=cb;L.remove(best);L.insert(0,best)
  if AB[0] or cs>9000:break
 return best
def POST(p,x):
 q=U.Request(ENV+p,data=json.dumps(x).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q) as r:return json.load(r)
 except E.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
def BD(p):
 return [{".":0,"b":1,"B":2,"w":-1,"W":-2}[c] for c in p.split()[0]]
def IX(t):
 return S(int(t[1])-1,F.index(t[0]))
def NM(i):
 return F[COL[i]]+str(ROW[i]+1)
def SP(t):
 return [t[i:i+2] for i in range(0,len(t),2)]
while 1:
 g=POST("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  s=1 if g["position"].split()[1]=="b" else -1
  L=[tuple(IX(x) for x in SP(t)) for t in g["legal_moves"]]
  g=POST("/move",{"game":g["game"],"move":"".join(NM(i) for i in CH(BD(g["position"]),s,L))})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
