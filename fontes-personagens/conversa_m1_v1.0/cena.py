import json,wave,math,sys,subprocess,numpy as np,cv2,cairosvg
import duda_c as D
from pecas import Q,svg as tsvg
from bico import bico
FPS=30;OUT='missao1_V3_V4_v0.1.mp4'
A=json.load(open('fones.json'))
# "e a" da fala do Tagarela vem depois da pausa
n=0
for r in A['v4']:
    if r[0]=='e' and n==0 and r[2]<3.2: r[2],r[3]=3.50,.09;n=1
    elif r[0]=='a' and r[2]<3.2: r[2],r[3]=3.59,.13
VA={'rest':(0,1,0),'M':(0,.93,0),'A':(1,1,.05),'a':(.66,1,.1),'E':(.62,1.05,.25),'I':(.33,1.11,.35),'O':(.82,.72,0),'U':(.42,.52,0),'F':(.15,.95,0),'L':(.38,.97,1),'S':(.2,1.04,.5),'X':(.33,.67,.3),'R':(.45,.92,.5)}
MP=dict(M='M',P='M',B='M',AA='A',AH='a',EH='E',IY='I',Y='I',UW='U',W='U',F='F',V='F',T='L',D='L',N='L',L='L',S='S',Z='S',SH='X',CH='X',JH='X',R='R',K='R',G='R',HH='R',SIL='rest')
DI={'AW':('A','U'),'OY':('O','I'),'EY':('E','I'),'OW':('O','O')}
def trilha(v):
    x=np.frombuffer(wave.open(v+'.wav').readframes(10**9),np.int16).astype(float);n=len(x)//160
    e=np.array([np.sqrt((x[max(0,i*160-240):i*160+400]**2).mean()) for i in range(n)]);e=np.clip(e/np.percentile(e,92),0,1.2)
    a=np.tile(np.array(VA['rest'],float),(n+60,1));cl=np.zeros(n+60)
    for w,p,s,d in A[v]:
        i,j=int((s-.03)*100),int((s+d-.03)*100);i=max(0,i)
        if p in DI: m=(i+j)//2;a[i:m]=VA[DI[p][0]];a[m:j]=VA[DI[p][1]]
        else: a[i:j]=VA[MP[p]]
        if MP.get(p)=='M' : cl[(i+j)//2]=1
    k=np.exp(-.5*(np.arange(-10,11)/3.0)**2);k/=k.sum()
    a=np.stack([np.convolve(a[:,c],k,'same') for c in range(3)],1)
    g=np.exp(-.5*(np.arange(-10,11)/3.2)**2);a[:,0]*=1-np.clip(np.convolve(cl,g,'same'),0,1)
    en=np.concatenate([e,np.zeros(60)]);ks=np.ones(9)/9;es=np.convolve(en,ks,'same');a[:,0]*=np.clip(.35+.8*es**.6,0,1.1)
    a[:,0]*=np.clip(np.convolve((en>.035).astype(float),np.ones(7)/7,'same')*1.6,0,1)
    return a,np.convolve(en,np.ones(17)/17,'same')
VD,ED=trilha('v3');VT,ET=trilha('v4')
def at(a,t,z):
    i=t*100
    if i<0 or i>=len(a)-1:return z
    k=int(i);return a[k]+(a[k+1]-a[k])*(i-k)
T0=.5;T1=T0+13.17+.2;PAN=.62;T2=T1+PAN+.12;DUR=T2+7.39+1.0
def ease(u):u=min(1,max(0,u));return u*u*(3-2*u)
def key(t,ks):
    if t<=ks[0][0]:return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<=b:return x+(y-x)*ease((t-a)/(b-a))
    return ks[-1][1]
def mixe(t,seq,tab,d):
    i=max([k for k,(a,_) in enumerate(seq) if a<=t] or [0]);a,n=seq[i]
    if i==0:return tab[n]
    u=ease((t-a)/d);return tuple(x+(y-x)*u for x,y in zip(tab[seq[i-1][1]],tab[n]))
blk=lambda t,L:max([0]+[1-abs((t-x-.08)/.08)**2 for x in L if x<t<x+.16])
# ---- mundo
H=1920;bg=cv2.imread('fundo.png');Z=H/bg.shape[0];bg=cv2.resize(bg,(round(bg.shape[1]*Z),H),interpolation=cv2.INTER_CUBIC);BW=bg.shape[1]
def nuvens():
    w=BW+900;m=np.zeros((H,w),np.uint8);m2=m.copy()
    rng=np.random.RandomState(4)
    for x in range(-40,w+100,170): cv2.circle(m,(x+rng.randint(-15,15),1590+rng.randint(-14,14)),rng.randint(105,135),255,-1,cv2.LINE_AA)
    m[1600:]=255
    for x in range(20,w+100,210): cv2.circle(m2,(x+rng.randint(-20,20),1740+rng.randint(-16,16)),rng.randint(125,160),255,-1,cv2.LINE_AA)
    m2[1750:]=255
    return m,m2
c1,c2=nuvens()
def faixa(f,m,off,ca,cb,y0):
    a=(m[y0:,off:off+f.shape[1]].astype(np.uint16))[:,:,None];g=np.linspace(0,1,H-y0)[:,None,None]
    c=(np.array(ca)*(1-g)+np.array(cb)*g)
    f[y0:]=((c*a+f[y0:].astype(np.float32)*(255-a))/255).astype(np.uint8)
# ---- Duda
DX,DY=BW-1080-24,322
regD=cv2.copyMakeBorder(bg,0,0,0,300,cv2.BORDER_REPLICATE)[DY:DY+D.W,DX:DX+D.W].copy()
X=D.EXP;X['orgulhosa']=(.17,.22,-.05,0,0,1.03,-5,-5,-5,5,1);X['atenta']=(0,.05,0,0,0,1.03,-4,-3,-4,3,.4);X['cumplice']=(.16,.14,.03,0,0,.97,-1,2,-6,5,.5)
DE=[(0,'neutra'),(.35,'surpresa'),(1.35,'feliz'),(2.2,'atenta'),(3.5,'curiosa'),(4.15,'orgulhosa'),(5.6,'neutra'),(7.05,'curiosa'),(8.55,'feliz'),(9.45,'atenta'),(11.3,'feliz'),(13.0,'cumplice')]
DH=[(0,0),(.45,0),(.95,-4),(1.6,2),(2.4,-2),(3.5,3),(4.3,-3),(5.0,2),(5.9,0),(6.6,-2),(7.2,4),(8.3,4),(8.9,-2),(9.6,-3),(10.6,2),(11.5,-3),(12.6,2),(13.2,-3),(20,-3)]
DL=[(0,0),(2.9,0),(3.4,-9),(4.1,-9),(4.4,0),(9.3,0),(9.8,7),(10.7,-7),(11.4,-7),(12.3,0),(13.0,0),(13.35,-8),(20,-8)];DV=[(0,0),(3,0),(3.5,-9),(4.1,-9),(4.4,0),(9.4,0),(9.9,-5),(11.5,-9),(12.2,-3),(12.7,0),(20,0)]
LS=[(0,0),(.55,0),(.95,10),(1.7,0),(4.1,0),(4.6,8),(5.3,0),(9.4,0),(10.2,10),(11.3,11),(12.4,3),(13.1,0),(20,0)]
RS=[(0,0),(.55,0),(.95,-18),(1.7,0),(3,0),(3.6,-16),(4.2,-3),(5.3,0),(7.1,0),(7.6,-14),(8.7,-4),(9.4,0),(10.2,-20),(11.3,-24),(12.4,-4),(13.1,0),(20,0)]
RE=[(0,0),(.6,0),(1.0,-10),(1.7,0),(3.1,0),(3.6,-14),(4.3,0),(7.2,0),(7.7,-8),(8.7,0),(9.5,0),(10.3,-12),(11.4,-16),(12.5,0),(20,0)]
LW=[(0,0),(.9,0),(1.3,4),(1.9,-4),(2.5,0),(4.6,0),(5.2,-4),(5.8,0),(10.2,0),(10.8,4),(12.4,-4),(13.1,0),(20,0)]
DB=[1.95,3.42,5.55,7.0,9.35,11.25,12.95]
def duda(t):
    a=at(VD,t-T0,np.array(VA['rest']));e=at(ED,t-T0,0.);h=key(t,DH);l=key(max(0,t-.13),DH)-h
    x=list(mixe(t,DE,X,.24));x[6]-=e*2.2;x[8]-=e*2.2
    return D.frame(tuple(a),tuple(x),blk(t,DB),(key(t,DL),key(t,DV)),h+math.sin(t*4.1)*.5*min(1,e*3),l,key(t,LS),0,key(t,LW),key(t,RS),key(t,RE),1.5+1.2*math.sin(t*2.3)-e*3.2,bg=regD)
# ---- Tagarela
TW=1010;TK=TW/512;TX,TY=62,512
regT=bg[TY:TY+TW,TX:TX+TW].copy()
MG=60
def ren(b,w=512+2*MG,o=-MG):
    z=round(w*TK);a=cv2.imdecode(np.frombuffer(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{o} {o} {w} {w}" width="{z}" height="{z}">{b}</svg>'.encode()),np.uint8),-1)
    f=a[:,:,3:4].astype(np.uint16);a[:,:,:3]=(a[:,:,:3]*f//255).astype(np.uint8);return a
TL={k:ren(Q[k]) for k in['tronco','antena','crista']+[p+s for p in('asa_braco','asa_antebraco','disco_ombro','disco_cotovelo') for s in('_E','_D')]};TL['cab']=ren(Q['cabeca']+Q['orelhas'])
for n in('normal','piscando','feliz','desconfiado','surpreso','envergonhado'):TL['o_'+n]=ren(Q['olhos_'+n])
def ptT(f,a,M,big=True):
    S=np.array([[TK,0,0],[0,TK,0],[0,0,1.]]);I=np.array([[1/TK,0,-MG],[0,1/TK,-MG],[0,0,1.]])
    w=cv2.warpAffine(a,(S@M@I)[:2],(TW,TW),flags=cv2.INTER_LINEAR)
    return cv2.add(cv2.multiply(f,cv2.cvtColor(255-w[:,:,3],cv2.COLOR_GRAY2BGR),scale=1/255),w[:,:,:3])
rot,tr=D.rot,D.tr
TE=[(-9,'surpreso'),(1.15,'normal'),(1.95,'surpreso'),(3.3,'desconfiado'),(3.75,'normal'),(4.7,'surpreso'),(5.75,'normal'),(6.05,'envergonhado'),(8.05,'feliz')]
TB=[1.08,2.62,3.68,4.35,5.68,7.97]
TH=[(-1,0),(0,4),(.35,-3),(1.1,0),(1.7,-4),(2.4,4),(3.1,3),(3.6,0),(4.2,-4),(4.9,3),(5.6,-2),(6.1,0),(6.5,-6),(7.2,-5),(8.2,-2),(9,-2)]
TV=[(-1,0),(5.9,0),(6.4,7),(7.4,7),(8.3,2),(9,2)]
AN=[(-1,0),(0,0),(.12,-14),(.4,6),(.7,0),(6,0),(6.5,20),(7.4,18),(8.1,0),(9,0)]
SE=[(-1,-15),(-.1,-15),(.2,24),(.8,8),(1.3,-15),(2.0,-12),(2.5,12),(3.1,-15),(3.7,-15),(4.6,10),(5.7,-12),(6.1,-12),(6.6,-34),(7.5,-34),(8.2,-15),(9,-15)]
EE=[(-1,-15),(-.1,-15),(.2,20),(.8,10),(1.3,-10),(2.5,18),(3.1,-10),(4.6,20),(5.7,-10),(6.6,-20),(7.5,-20),(8.2,-12),(9,-12)]
SR=[(-1,-15),(-.1,-15),(.2,24),(.8,8),(1.4,20),(2.0,28),(2.8,10),(3.3,-10),(3.8,18),(4.4,28),(5.0,12),(5.6,20),(6.1,0),(6.6,-34),(7.5,-34),(8.2,-15),(9,-15)]
ER=[(-1,-15),(-.1,-15),(.2,20),(.8,10),(1.4,5),(1.8,24),(2.2,-4),(2.6,20),(3.3,-10),(3.9,20),(4.4,-5),(5.0,20),(5.6,0),(6.6,-20),(7.5,-20),(8.2,-12),(9,-12)]
def tag(t):
    s=t-T2;a=at(VT,s,np.array(VA['rest']));e=at(ET,s,0.);h=key(s,TH);l=(key(s-.13,TH)-h)*.9;by=1.5+1.3*math.sin(t*2.7)-min(1.4,e*2)
    f=regT.copy();B=tr(0,by);f=ptT(f,TL['tronco'],B)
    for z,x1,x2,g,q,r in(('_E',169.5,116.5,1,key(s,SE),key(s,EE)),('_D',341.5,394.5,-1,key(s,SR),key(s,ER))):
        A1=B@rot(x1,360,g*q);F=A1@rot(x2,390.5,g*r)
        for k,M in(('asa_braco',A1),('asa_antebraco',F),('disco_cotovelo',F),('disco_ombro',A1)):f=ptT(f,TL[k+z],M)
    M=tr(0,3+by*.4-e*2.4+key(s,TV))@rot(255.5,318,h)
    f=ptT(f,TL['antena'],M@rot(374,188,l*1.6+key(s,AN)));f=ptT(f,TL['crista'],M@rot(255.5,130,l));f=ptT(f,TL['cab'],M)
    o=[n for a_,n in TE if a_<=s][-1]
    if blk(s,TB)>.25:o='piscando'
    f=ptT(f,TL['o_'+o],M@tr(2.5,0));return ptT(f,ren(bico(*a)),M)
def quadro(t):
    u=ease((t-T1)/PAN);u=u*u*(3-2*u) if 0<u<1 else u
    cx=(BW-1080)*(1-u)+(0 if 0<u<1 else 0);w=bg
    vis=[]
    f=np.empty((H,1080,3),np.uint8);x0=int(round(cx));f[:]=bg[:,x0:x0+1080]
    def cola(r,X,Y):
        a,b=max(X,x0),min(X+r.shape[1],x0+1080)
        if a<b:f[Y:Y+r.shape[0],a-x0:b-x0]=r[:min(r.shape[0],H-Y),a-X:b-X]
    if DX+D.W>x0 and DX<x0+1080 and t<T1+PAN*.75:cola(duda(t),DX,DY)
    if TX<x0+1080 and t>T1+PAN*.25 and TX+TW>x0:cola(tag(t),TX,TY)
    o=int(x0*1.2+18*math.sin(t*.5)+30)
    faixa(f,c1,o,(214,150,255),(226,120,245),1440);faixa(f,c2,int(x0*1.24+26*math.sin(t*.42+1)+40),(232,186,255),(225,110,205),1560)
    if 0<u<1:
        v=abs(ease((t+.01-T1)/PAN)-ease((t-.01-T1)/PAN))*50*2333/FPS*.55;k=int(v)//2*2+1
        if k>3:f=cv2.blur(f,(min(k,161),1))
    return f
if __name__=='__main__':
    print('T1 %.2f T2 %.2f DUR %.2f'%(T1,T2,DUR))
    if len(sys.argv)>1:
        L=[0,1.0,3.6,4.6,7.6,10.4,13.3,T1+.3,T2+.15,T2+2.2,T2+4.4,T2+6.7,DUR-.05]
        s=[cv2.resize(quadro(t),(270,480),interpolation=cv2.INTER_AREA) for t in L];s.append(np.full_like(s[0],255));cv2.imwrite('folha.png',np.vstack([np.hstack(s[:7]),np.hstack(s[7:])]))
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(FPS),'-i','-','-i','v3.mp3','-i','v4.mp3','-filter_complex',f'[1:a]adelay={int(T0*1000)}:all=1[a];[2:a]adelay={int(T2*1000)}:all=1[b];[a][b]amix=inputs=2:normalize=0,apad[o]','-map','0:v','-map','[o]','-t',f'{DUR:.3f}','-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
        for i in range(int(DUR*FPS)):p.stdin.write(quadro(i/FPS).tobytes())
        p.stdin.close();print(p.wait())
