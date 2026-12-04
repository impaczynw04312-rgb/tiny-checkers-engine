import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
S=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i in range(32):
 r,f=i>>2,(i&3)*2+(i>>2&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   s=x*4+(y-(x&1))//2;S[i].append((s,d))
   x2,y2=r+2*a,f+2*b
   if 0<=x2<8 and 0<=y2<8:J[i].append((s,x2*4+(y2-(x2&1))//2,d))
TT={};ND=[0];LIM=20000;H={};K=[0]*40
X=Exception
def jm(i,k,d0,d1,oc,fo,ek,pa,ca,va,ou,t):
 a=False
 for mid,la,d in J[i]:
  if d<d0 or d>=d1 or oc>>la&1 or not fo>>mid&1:continue
  a=True
  cr=not k and (la>27 if t==0 else la<4)
  p2=pa+(la,);c2=ca|1<<mid;v2=va+(200 if ek>>mid&1 else 100)
  if cr:ou.append((p2,c2,1,v2))
  else:jm(la,k,d0,d1,oc^1<<mid^1<<i^1<<la,fo^1<<mid,ek,p2,c2,v2,ou,t)
 if not a and ca:ou.append((pa,ca,0,va))
def gen(bm,bk,wm,wk,t):
 om,ok=(bm,bk) if t==0 else (wm,wk)
 fo=(wm|wk) if t==0 else (bm|bk);ek=wk if t==0 else bk
 oc=bm|bk|wm|wk;ou=[];pc=[]
 m=om|ok
 while m:
  l=m&-m;i=l.bit_length()-1;m^=l;k=ok>>i&1
  pc.append((i,k,(0,4) if k else ((0,2) if t==0 else (2,4))))
 for i,k,(d0,d1) in pc:
  jm(i,k,d0,d1,oc,fo,ek,(i,),0,0,ou,t)
 if ou:return ou
 for i,k,(d0,d1) in pc:
  for to,d in S[i]:
   if d<d0 or d>=d1 or oc>>to&1:continue
   cr=not k and (to>27 if t==0 else to<4)
   ou.append(((i,to),0,1 if cr else 0,0))
 return ou
def mk(st,t,mv):
 bm,bk,wm,wk=st;pa,ca,cr,va=mv;fr=pa[0];to=pa[-1]
 if t==0:
  if bk>>fr&1:bk^=1<<fr|1<<to
  else:
   bm^=1<<fr
   if cr:bk|=1<<to
   else:bm|=1<<to
  wm&=~ca;wk&=~ca
 else:
  if wk>>fr&1:wk^=1<<fr|1<<to
  else:
   wm^=1<<fr
   if cr:wk|=1<<to
   else:wm|=1<<to
  bm&=~ca;bk&=~ca
 return bm,bk,wm,wk
def ev(bm,bk,wm,wk):
 s=0;n=0
 for b,k,w in ((bm,0,0),(bk,1,0),(wm,0,1),(wk,1,1)):
  m=b
  while m:
   l=m&-m;i=l.bit_length()-1;m^=l;n+=1
   r=i>>2;f=(i&3)*2+(r&1)
   if k:u=200+3*(2<=r<=5)*(2<=f<=5)
   else:
    a=r if w==0 else 7-r
    u=100+a*5+6*(a==0)+2*(2<=f<=5)
   s+=u if w==0 else -u
 return s+s*(24-n)//48
def ab(st,t,d,al,be,nc,pl,p):
 ND[0]+=1
 if ND[0]>LIM:raise X
 if nc>=40 or pl>=400:return 0
 key=st+(t,nc);e=TT.get(key) if d>0 else None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  else:be=min(be,e[1])
  if al>=be:return e[1]
 mv=gen(*st,t)
 if not mv:return -10000+p
 if d<=0:
  mv=[m for m in mv if m[1]]
  if not mv or p>24:
   v=ev(*st);return v if t==0 else -v
 mv.sort(key=lambda m:(-m[3],-m[2],-H.get((t,m[0][0],m[0][-1]),0)))
 if K[p] and K[p] in mv:mv.remove(K[p]);mv.insert(0,K[p])
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 alo=al;bs=-100000;bmv=None
 for m in mv:
  v=-ab(mk(st,t,m),1-t,d-1,-be,-al,0 if m[1] else nc+1,pl+1,p+1)
  if v>bs:bs=v;bmv=m
  if bs>al:al=bs
  if al>=be:
   h=(t,m[0][0],m[0][-1]);H[h]=H.get(h,0)+d*d;K[p]=m;break
 if d>0:TT[key]=(d,bs,1 if bs>=be else 2 if bs<=alo else 0,bmv)
 return bs
def rt(st,t,nc,pl):
 mv=gen(*st,t)
 if len(mv)==1:return mv[0]
 if len(TT)>299999:TT.clear()
 ND[0]=0;bmv=mv[0]
 for d in range(1,10):
  try:
   al=-100000;bb=None
   for m in mv:
    v=-ab(mk(st,t,m),1-t,d-1,-100000,100000,0 if m[1] else nc+1,pl+1,1)
    if v>al:al=v;bb=m
   bmv=bb;mv.remove(bmv);mv.insert(0,bmv)
  except X:break
 return bmv
def post(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 for _ in range(3):
  try:
   with u.urlopen(r) as x:return json.load(x)
  except Exception as e:print(e)
def main():
 while True:
  g=post("/game",{})
  if not g:return
  if g["status"]=="done":break
  while g["status"]=="your_move":
   p,s,nc=g["position"].split();B=[0,0,0,0]
   for i,c in enumerate(p):
    q="bBwW".find(c)
    if q>=0:B[q]|=1<<i
   bm,bk,wm,wk=B
   mv=rt((bm,bk,wm,wk),0 if s=='b' else 1,int(nc),g["plies"])
   ms="".join(F[(i&3)*2+((i>>2)&1)]+str((i>>2)+1) for i in mv[0]);L=g["legal_moves"]
   if ms not in L:ms=L[0]
   g=post("/move",{"game":g["game"],"move":ms})
   if not g:return
  print(g['game'],g.get('outcome'))
 print("done",g['wins'],g['draws'],g['losses'])
if __name__=="__main__":main()
