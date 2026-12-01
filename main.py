import os,json
from urllib.request import urlopen
M=100000;KV=175;NODES=16000;D=((1,-1),(1,1),(-1,-1),(-1,1));U=os.environ['MAKEFUN_ENV_URL']
ST=[];JU=[];MP=[];KP=[];NM=[];t=lambda a,b:a*4+b//2 if 0<=a<8 and 0<=b<8 else -1
for q in range(32):
 r=q//4;f=(q&3)*2+(r&1)
 MP.append([0,0,2,4,7,11,16,0][r]+3*(1<r<6)*(1<f<6)-(f%7==0)+4*(r==0)*(2*(f in(2,6))+(f==4)))
 KP.append(3*(min(f,7-f)+min(r,7-r))-6);NM.append(chr(97+f)+str(r+1))
 ST.append([t(r+dr,f+df) for dr,df in D]);JU.append([t(r+2*dr,f+2*df) for dr,df in D])
PP=[MP,KP];CR=[0xF0000000,15]
def ev(B,W,K,s):
 mt=0;ps=0;m=B|W;pc=m.bit_count()
 while m:
  b=m&-m;m^=b;q=b.bit_length()-1;k=K>>q&1;v=(100,KV)[k]
  if B>>q&1:mt+=v;ps+=PP[k][q]
  else:mt-=v;ps-=PP[k][31-q]
 sc=mt+ps+int(mt*(24-pc)/96)
 return sc if s==0 else -sc
def jmps(st,q,k,a,z,oc,th,tk,cr,mv,cp,pa,pth):
 an=False
 for d in range(a,z+1):
  l=JU[q][d]
  if l<0 or oc>>l&1:continue
  md=ST[q][d]
  if not th>>md&1:continue
  an=True;t=tk|1<<md
  if not k and cr>>l&1:mv.append(st|l<<5|1024);cp.append(t);pa.append(pth+(l,))
  else:jmps(st,l,k,a,z,oc^1<<md,th^1<<md,t,cr,mv,cp,pa,pth+(l,))
 if not an and tk:mv.append(st|q<<5);cp.append(tk);pa.append(pth)
def gen(B,W,K,s):
 us,th=(B,W) if s==0 else (W,B);oc=us|th;cr=CR[s];f0=2*s
 mv=[];cp=[];pa=[];m=us
 while m:
  b=m&-m;m^=b;q=b.bit_length()-1;k=K>>q&1
  jmps(q,q,k,0 if k else f0,3 if k else f0+1,oc^b,th,0,cr,mv,cp,pa,(q,))
 if mv:return mv,cp,pa
 m=us
 while m:
  b=m&-m;m^=b;q=b.bit_length()-1;k=K>>q&1
  for d in range(0 if k else f0,4 if k else f0+2):
   t=ST[q][d]
   if t>=0 and not oc>>t&1:
    c=q|t<<5|1024*(1-k)*(cr>>t&1);mv.append(c);cp.append(0);pa.append(c)
 return mv,cp,pa
def make(B,W,K,s,c,t,qu):
 f=c&31;u=c>>5&31;w=1<<f^1<<u
 B,W=(B&~t,W^w) if s else (B^w,W&~t)
 K&=~t
 if K>>f&1:K^=w
 elif c>>10&1:K|=1<<u
 return B,W,K,0 if t else qu+1
TT={};HI=[0]*2048;ND=[0];LM=[0]
class AB(Exception):pass
def srch(B,W,K,s,qu,gp,dep,al,be,pl):
 ND[0]+=1
 if ND[0]>LM[0]>0:raise AB
 if qu>=40:return 0
 mv,cp,pa=gen(B,W,K,s)
 if not mv:return -M+pl
 if gp>=400:return 0
 if dep<=0 and not cp[0]:return ev(B,W,K,s)
 key=B^W<<32^K<<64^s<<96^qu<<97^(400-gp if gp>272 else 0)<<104
 e=TT.get(key);ttm=e[3] if e else -1
 if e and e[0]>=dep:
  sc=e[2]-pl if e[2]>M-1000 else e[2]+pl if e[2]<-M+1000 else e[2]
  if e[1]==1 or e[1]==2 and sc>=be or e[1]==3 and sc<=al:return sc
 o=[]
 for i in range(len(mv)):
  c=mv[i];t=cp[i]
  if c==ttm:v=6<<30
  elif t:v=5<<30+t.bit_count()*8+(c>>10&1)
  elif c>>10&1:v=4<<30
  else:v=HI[s*1024+(c&1023)]
  o.append((-v,i))
 o.sort()
 best=-M-1;bm=mv[o[0][1]];a0=al
 for _,i in o:
  c=mv[i];t=cp[i]
  B2,W2,K2,q2=make(B,W,K,s,c,t,qu)
  sc=-srch(B2,W2,K2,1-s,q2,gp+1,dep-1,-be,-al,pl+1)
  if sc>best:best=sc;bm=c
  if sc>al:al=sc
  if al>=be:
   if not t and c<1024:HI[s*1024+(c&1023)]+=dep*dep+1
   break
 sc=best
 if sc>M-1000:sc+=pl
 elif sc<-M+1000:sc-=pl
 TT[key]=(dep,3 if best<=a0 else 2 if best>=be else 1,sc,bm)
 if len(TT)>300000:TT.clear()
 return best
def choose(B,W,K,s,qu,gp):
 ND[0]=0
 mv,cp,pa=gen(B,W,K,s);bi=0
 if len(mv)>1:
  od=[*range(len(mv))]
  for d in range(1,13):
   LM[0]=NODES*(d>1)
   try:
    al=-M-1;sc=[0]*len(mv)
    for i in od:
     B2,W2,K2,q2=make(B,W,K,s,mv[i],cp[i],qu)
     sc[i]=-srch(B2,W2,K2,1-s,q2,gp+1,d-1,-M-1,-al,1)
     if sc[i]>al:al=sc[i]
    od.sort(key=sc.__getitem__,reverse=True);bi=od[0]
    if sc[bi]>=M-200:break
   except AB:break
 p=pa[bi]
 return p if type(p) is tuple else (p&31,p>>5&31)
def parse(p):
 b,s,q=p.split()
 f=lambda t:sum(1<<i for i,c in enumerate(b) if c in t)
 return f('bB'),f('wW'),f('BW'),s=='w',int(q)
def post(p,o):
 for _ in range(3):
  try:return json.loads(urlopen(U+p,json.dumps(o).encode()).read())
  except Exception:pass
 1/0
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   try:
    B,W,K,s,qu=parse(g['position'])
    mv=''.join(NM[q] for q in choose(B,W,K,s,qu,g['plies']))
   except Exception:mv=g['legal_moves'][0]
   try:g=post('/move',{'game':g['game'],'move':mv})
   except Exception:g=post('/game',{})
main()
