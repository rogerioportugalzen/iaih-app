import json,wave,math,sys,subprocess,numpy as np,cv2,cairosvg
src=open('cena.py').read()
def bloco(a,b):
    i=src.index(a);return src[i:src.index(b,i)]
import duda_c as D
from pecas import Q
from bico import bico
FPS=25
F=json.load(open('fones_abertura.json'));A={k:[list(r) for r in x['f']] for k,x in F.items()}
exec(bloco('VA={','VD,ED='))
MP['ZH']='X';MP['AY']='A';DI['AY']=('A','I')
exec(bloco('def at(','T0=.5'));exec(bloco('def ease(','# ---- mundo'))
exec(bloco('# ---- mundo','DE=['))
exec(bloco('# ---- Tagarela','TE=['))
PAN=.62
def W(v,p,n=0):  # início da palavra p (n-ésima)
    return [s for w,s,e in F[v]['seg'] if w==p][n]
def gest(L,rest):  # [(t, valor, duração segurando)] -> chaves com volta ao repouso
    k=[(-9,rest)]
    for t,v,d in L:
        if k[-1][0]>t-.4: k=[x for x in k if x[0]<=t-.4] or [(-9,rest)]; 
        if k[-1][1]==rest: k.append((t-.4,rest))
        k+= [(t+.08,v),(t+.08+d,v),(t+.6+d,rest)]
    return k+[(99,rest)]
def meneio(v,amp):  # cabeça: balanço leve, puxado pelas palavras longas
    k=[(-9,0),(0,0)];s=-1
    for w,a,b in F[v]['seg']:
        if w!='<sil>' and b-a>.33 and a+.12-k[-1][0]>.42: k.append((a+.12,s*amp*min(1,.55+(b-a)*.6)));s=-s
    e=F[v]['seg'][-1][1];k=[x for x in k if x[0]<e-.15]
    return k+[(e+.12,0),(99,0)]
def pisca(v,ex):
    # nas pausas e na troca de expressão, nunca no começo nem no fim
    e=F[v]['seg'][-1][1];L=[a+.05 for w,a,b in F[v]['seg'] if w=='<sil>' and .4<a<e-.3]+[t for t in ex if .4<t<e-.3];L.sort();o=[]
    for t in L:
        if not o or t-o[-1]>1.5:o.append(t)
    return o
w=W
R_=lambda t,rs=-20,re=-12,d=.35:((t,rs,d),(t,re,d))
C={}
def duda(v,pan,ex,dir=(),esq=(),olha=(),amp=3.6):
    C[v]=dict(q='D',pan=pan,ex=[(-9,ex[0][1])]+ex[1:],RS=gest([(t,a,d) for t,a,b,d in dir],0),RE=gest([(t,b,d) for t,a,b,d in dir],0),LS=gest([(t,a,.3) for t,a in esq],0),
        LW=gest([(t+.15,4,.2) for t,a in esq],0),DL=gest([(t,x,d) for t,x,y,d in olha],0),DV=gest([(t,y,d) for t,x,y,d in olha],0),DH=meneio(v,amp),B=pisca(v,[t-.06 for t,_ in ex[1:]]))
def taga(v,pan,ex,e=(),d=(),cab=(),ant=(),amp=3.8):
    C[v]=dict(q='T',pan=pan,ex=[(-9,ex[0][1])]+ex[1:],SE=gest([(t,a,h) for t,a,b,h in e],-15),EE=gest([(t,b,h) for t,a,b,h in e],-12),SR=gest([(t,a,h) for t,a,b,h in d],-15),ER=gest([(t,b,h) for t,a,b,h in d],-12),
        TV=gest(list(cab),0),AN=gest(list(ant),0),TH=meneio(v,amp),B=pisca(v,[t-.08 for t,_ in ex[1:]]))
duda('a1',0,[(0,'feliz'),(w('a1','detetive')-.05,'orgulhosa'),(w('a1','meu')-.05,'curiosa'),(w('a1','duvida'),'atenta'),(w('a1','investiga')-.05,'feliz')],
  dir=[(.12,-24,-16,.7),(w('a1','detetive'),-15,-12,.6),(w('a1','lema'),-14,-14,.4),(w('a1','investiga'),-24,-14,.4)],esq=[(w('a1','detetive')+.2,9),(w('a1','investiga'),10)],olha=[(w('a1','quem'),-8,-3,.6)])
taga('a2',1,[(0,'feliz'),(w('a2','um')-.05,'normal'),(w('a2','inteligencia_')-.05,'feliz'),(w('a2','voce_')-.05,'normal'),(w('a2','sempre')-.05,'surpreso'),(w('a2','nunca')-.05,'normal'),(w('a2','resposta')-.05,'feliz')],
  e=[(.2,20,16,.4),(w('a2','papagaio'),24,18,.4),(w('a2','voce_'),8,18,.3),(w('a2','sempre'),24,20,.25),(w('a2','resposta'),24,18,.3)],
  d=[(.2,20,16,.4),(w('a2','inteligencia_'),16,20,.5),(w('a2','respondo'),14,18,.3),(w('a2','sempre'),24,20,.25),(w('a2','nunca'),6,18,.3),(w('a2','resposta'),24,18,.3)],ant=[(w('a2','robo_'),12,.1),(w('a2','sempre'),-14,.1)])
duda('a3',1,[(0,'surpresa'),(w('a3','hmm')-.1,'desconfiada'),(w('a3','isso'),'curiosa'),(w('a3','olha')-.05,'atenta'),(w('a3','ontem'),'cumplice')],
  dir=[(w('a3','hmm'),-12,-16,.5),(w('a3','curiosa'),-18,-14,.5),(w('a3','olha'),-24,-14,.7)],esq=[(w('a3','curiosa'),8)],olha=[(w('a3','nunca')+.1,-9,1,.7),(w('a3','hmm'),5,-7,.4),(w('a3','aconteceu'),7,3,.5)])
taga('a5',0,[(0,'feliz'),(w('a5','foi')-.05,'normal'),(w('a5','carlos')-.05,'feliz'),(w('a5','em')-.05,'normal'),(w('a5','discovery')-.05,'surpreso'),(w('a5','a',0)-.05,'normal'),(w('a5','onze')-.05,'feliz')],
  e=[(.1,22,18,.35),(w('a5','carlos'),20,16,.5),(w('a5','novecentos'),6,18,.4),(w('a5','espacial'),24,20,.6),(w('a5','onze'),22,18,.3)],
  d=[(.1,22,18,.35),(w('a5','engenheiro'),8,18,.4),(w('a5','noventa'),18,20,.4),(w('a5','espacial'),24,20,.6),(w('a5','onze'),22,18,.3)],ant=[(.1,-12,.1),(w('a5','discovery'),12,.2)])
VIZ={'a2':('D','feliz'),'a3':('T','feliz')}
TR={v:trilha(v) for v in C}
def des_duda(t,s,c=None,v=None,ex=None):
    if c is None: return D.frame((0,1,0),X[ex],0,(0,0),0,0,0,0,0,0,0,1.5+1.2*math.sin(t*2.3),bg=regD)
    a=at(TR[v][0],s,np.array(VA['rest']));e=at(TR[v][1],s,0.);h=key(s,c['DH']);l=key(s-.13,c['DH'])-h
    x=list(mixe(s,c['ex'],X,.24));x[6]-=e*2.2;x[8]-=e*2.2
    return D.frame(tuple(a),tuple(x),blk(s,c['B']),(key(s,c['DL']),key(s,c['DV'])),h+math.sin(t*4.1)*.5*min(1,e*3),l,key(s,c['LS']),0,key(s,c['LW']),key(s,c['RS']),key(s,c['RE']),1.5+1.2*math.sin(t*2.3)-e*3.2,bg=regD)
def des_tag(t,s,c=None,v=None,ex=None):
    rest=c is None;a=np.array(VA['rest']) if rest else at(TR[v][0],s,np.array(VA['rest']));e=0. if rest else at(TR[v][1],s,0.)
    k=lambda n,z:z if rest else key(s,c[n]);h=k('TH',0);l=0 if rest else (key(s-.13,c['TH'])-h)*.9;by=1.5+1.3*math.sin(t*2.7)-min(1.4,e*2)
    f=regT.copy();B=tr(0,by);f=ptT(f,TL['tronco'],B)
    for z,x1,x2,g,q,r in(('_E',169.5,116.5,1,k('SE',-15),k('EE',-12)),('_D',341.5,394.5,-1,k('SR',-15),k('ER',-12))):
        A1=B@rot(x1,360,g*q);F_=A1@rot(x2,390.5,g*r)
        for n,M in(('asa_braco',A1),('asa_antebraco',F_),('disco_cotovelo',F_),('disco_ombro',A1)):f=ptT(f,TL[n+z],M)
    M=tr(0,3+by*.4-e*2.4+k('TV',0))@rot(255.5,318,h)
    f=ptT(f,TL['antena'],M@rot(374,188,l*1.6+k('AN',0)));f=ptT(f,TL['crista'],M@rot(255.5,130,l));f=ptT(f,TL['cab'],M)
    o=ex if rest else [n for a_,n in c['ex'] if a_<=s][-1]
    if not rest and blk(s,c['B'])>.25:o='piscando'
    f=ptT(f,TL['o_'+o],M@tr(2.5,0));return ptT(f,ren(bico(*a)),M)
def tempos(v):
    c=C[v];t0=.08+PAN+.05 if c['pan'] else .25
    fim=t0+F[v]['seg'][-1][1]+.55;return t0,fim
def quadro(v,t):
    c=C[v];t0,_=tempos(v);s=t-t0;u=0
    if c['pan']:
        P=lambda z:(lambda q:q*q*(3-2*q))(ease((z-.08)/PAN));u=P(t)
        p=u if c['q']=='T' else 1-u
        mov=0<u<1
    else: p=0 if c['q']=='D' else 1;mov=False
    x0=int(round((BW-1080)*(1-p)));f=bg[:,x0:x0+1080].copy()
    def cola(r,X_,Y):
        a,b=max(X_,x0),min(X_+r.shape[1],x0+1080)
        if a<b:f[Y:Y+r.shape[0],a-x0:b-x0]=r[:min(r.shape[0],H-Y),a-X_:b-X_]
    viz=VIZ.get(v)
    if DX+D.W>x0 and DX<x0+1080 and p<.75: cola(des_duda(t,s,c,v) if c['q']=='D' else des_duda(t,s,ex=viz[1]),DX,DY)
    if TX<x0+1080 and TX+TW>x0 and p>.25: cola(des_tag(t,s,c,v) if c['q']=='T' else des_tag(t,s,ex=viz[1]),TX,TY)
    faixa(f,c1,int(x0*1.2+18*math.sin(t*.5)+30),(214,150,255),(226,120,245),1440);faixa(f,c2,int(x0*1.24+26*math.sin(t*.42+1)+40),(232,186,255),(225,110,205),1560)
    if mov:
        k=int(abs(P(t+.01)-P(t-.01))*50*2333/FPS*.55)//2*2+1
        if k>3:f=cv2.blur(f,(min(k,161),1))
    return f
if __name__=='__main__':
    m=sys.argv[1]
    for v in sys.argv[2:]:
        t0,fim=tempos(v)
        if m=='folha':
            L=np.linspace(0,fim-.04,10);cv2.imwrite(f'f_{v}.png',np.hstack([cv2.resize(quadro(v,t),(243,432),interpolation=cv2.INTER_AREA) for t in L]))
        else:
            n=round(fim*FPS);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','540x960','-r',str(FPS),'-i','-','-i',v+'.m4a','-filter_complex',f'[1:a]adelay={int(t0*1000)}:all=1,apad[o]','-map','0:v','-map','[o]','-t',f'{n/FPS:.3f}','-c:v','libx264','-crf','26','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ac','1','-ar','44100','-movflags','+faststart',f'out/{v}.mp4'],stdin=subprocess.PIPE)
            for i in range(n):p.stdin.write(cv2.resize(quadro(v,i/FPS),(540,960),interpolation=cv2.INTER_AREA).tobytes())
            p.stdin.close();print(v,p.wait(),n,round(fim,2),flush=True)
