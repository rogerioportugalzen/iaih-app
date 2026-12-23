import numpy as np,wave,json,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;D=44.0;N=int(SR*D);B=.5;rg=np.random.default_rng(5)
L=np.zeros(N+SR*3);R=L.copy()
def bota(x,t,g=1,pan=0):
    i=int(t*SR);n=min(len(x),len(L)-i);a=(pan+1)*np.pi/4;L[i:i+n]+=x[:n]*g*np.cos(a)*1.3;R[i:i+n]+=x[:n]*g*np.sin(a)*1.3
f=lambda m:440*2**((m-69)/12)
def marimba(m,v=1,d=.9):
    t=np.arange(int(SR*d))/SR;q=f(m);k=(76/max(m,40))**1.5
    x=np.sin(2*np.pi*q*t)*np.exp(-t*4.2/k)+.32*np.sin(2*np.pi*3.93*q*t)*np.exp(-t*17)+.12*np.sin(2*np.pi*9.5*q*t)*np.exp(-t*42)
    x+=sosfilt(butter(2,[500,3000],'band',fs=SR,output='sos'),rg.normal(size=len(t)))*np.exp(-t*160)*.25
    return x*np.minimum(1,t/.0015)*np.minimum(1,(d-t)/.05)*v
def corda(m,d=.7,v=1):
    p=int(SR/f(m));b=rg.uniform(-1,1,p);b=np.convolve(b,np.ones(3)/3,'same');n=int(SR*d);o=np.zeros(n+p+1);o[:p]=b
    i=p
    while i<n:
        k=min(p-1,n-i);o[i:i+k]=(o[i-p:i-p+k]+o[i-p+1:i-p+1+k])*.496;i+=k
    t=np.arange(n)/SR;return o[:n]*np.exp(-t*4)*np.minimum(1,(d-t)/.05)*v
def baixo(m,d=.42):
    t=np.arange(int(SR*d))/SR;q=f(m);return (np.sin(2*np.pi*q*t)+.35*np.sin(4*np.pi*q*t)+.1*np.sin(6*np.pi*q*t))*np.exp(-t*4)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.05)
def ruido(d,lo,hi,k):
    t=np.arange(int(SR*d))/SR;return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(size=len(t)))*np.exp(-t*k)*np.minimum(1,t/.004)
def palma():
    x=np.zeros(int(SR*.25))
    for o,g in((0,.6),(.011,.7),(.022,1)):
        r=ruido(.2,900,3800,28);i=int(o*SR);x[i:i+len(r)]+=r*g
    return x
def bumbo():
    t=np.arange(int(SR*.28))/SR;return np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-t*32))))*np.exp(-t*13)
def blip(m,d=.09):
    t=np.arange(int(SR*d))/SR;return np.sign(np.sin(2*np.pi*f(m)*t))*np.exp(-t*24)*.3
AC=dict(C=(48,[60,64,67,72]),G=(43,[59,62,67,71]),Am=(45,[60,64,69,72]),F=(41,[60,65,69,72]),Dm=(50,[62,65,69,74]))
PR=['C','C','C','G','Am','F','C','G','F','G','C','Am','Dm','G','C','G','Am','F','F','G']
M1=[(0,76),(.75,79),(1.5,76),(2,74),(2.5,72),(3.5,74)];M2=[(0,79),(1,76),(1.5,79),(2.5,81),(3,79)];M3=[(0,72),(.5,74),(1,76),(2,79),(3,76)];M4=[(0,81),(.75,79),(1.5,77),(2.5,76),(3,74)]
ME=[M1,None,M1,M2,M3,M4,M1,None,M4,M2,M1,M3,None,M2,M1,M2,M3,M4,M4,M2]
sh=ruido(.09,5500,13000,55);cl=palma();bb=bumbo()
for b,c in enumerate(PR):
    t0=b*4*B;bs,n=AC[c];cheio=b>=2
    for j,i in enumerate((0,2,1,3,2,1,3,2)): bota(marimba(n[i],.55 if j%2 else .75),t0+j*B/2,.20 if cheio else .30,-.35)
    if ME[b]:
        pool=[p+12*o for p in n for o in(0,1)]
        for x,m in ME[b]:
            if x in(0,2): m=min(pool,key=lambda q:abs(q-m))   # tempo forte sempre em nota do acorde
            bota(marimba(m,1),t0+x*B,.25,.18)
    if cheio:
        for x,m in((0,bs),(1.5,bs),(2,bs+7 if bs<46 else bs-5),(3,bs)): bota(baixo(m),t0+x*B,.34)
        for x in range(8): bota(sh,t0+x*B/2,.10 if x%2 else .055,.4)
        for x in(0,2): bota(bb,t0+x*B,.32)
    if b>=4:
        for x in(1,3): bota(cl,t0+x*B,.15,-.1)
        for x in(.5,1.5,2.5,3.5):
            for k,m in enumerate(n): bota(corda(m,.35),t0+x*B+k*.011,.085,.45)
    if b%4==3:
        for k,m in enumerate((83,86,91)): bota(blip(m),t0+3.25*B+k*.09,.07,.6)
# virada e acorde final aos 40 s, junto com a marca
for k,m in enumerate((60,64,67,72,76,79,84,88)): bota(marimba(m,.9),39.5+k*.0625,.2,-.5+k*.13)
for k,m in enumerate((48,60,64,67,72,76,84)): bota(marimba(m,1,2.6),40+k*.012,.26,-.3+k*.1)
bota(baixo(36,1.8),40,.45);bota(bb,40,.4);bota(cl,40,.2)
for k,m in enumerate((60,64,67,72)): bota(corda(m,1.8),40+k*.018,.16,.3)
for x,m in((41.5,79),(41.75,84),(42,88)): bota(marimba(m,1,1.8),x,.24,.2)
ir=rg.normal(size=int(SR*.9))*np.exp(-np.arange(int(SR*.9))/SR*6.5);ir=sosfilt(butter(2,[300,7000],'band',fs=SR,output='sos'),ir);ir/=np.sqrt((ir**2).sum())
L2=L+.13*fftconvolve(L,ir)[:len(L)];R2=R+.13*fftconvolve(R,np.roll(ir,701))[:len(R)]
x=np.stack([L2,R2],1)[:N];x*=np.minimum(1,(D-np.arange(N)/SR)/1.2)[:,None];x/=np.abs(x).max()*1.12
def salva(n,y):
    w=wave.open(n,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
salva('v1/trilha_pixel_v1.wav',x)
# mistura: a música abaixa quando o Pixel fala
v=np.frombuffer(subprocess.run('ffmpeg -loglevel error -i v1/voz.wav -f s16le -ac 1 -ar 48000 -'.split(),capture_output=True).stdout,'<i2')/32768
v=np.pad(v,(0,max(0,N-len(v))))[:N]
T=json.load(open('v1/tempos.json'))['T'];g=np.ones(N)
for a,b in T.values(): g[int((a-.12)*SR):int((b+.28)*SR)]=0
j=int(SR*.22);w=np.hanning(j);g=np.convolve(g,w/w.sum(),'same')
r=lambda y:np.sqrt((y**2).mean());fala=np.concatenate([v[int(a*SR):int(b*SR)] for a,b in T.values()])
rv=r(fala);rm=r(x[4*SR:36*SR]);gb=rv*10**(-17/20)/rm;ga=rv*10**(-7/20)/rm
mix=v[:,None]+x*(gb+(ga-gb)*g)[:,None];salva('v1/mix_bruto.wav',mix/np.abs(mix).max()*.95)
print('musica 17 dB abaixo na fala, 7 dB nas pausas')
