import cairosvg,cv2,numpy as np,os,math
G,D,F2,DI='#3FAE57','#28954A','#2FA050','#238A45'
N='#0B0F1C'; O='#FF9E0A'; Y='#FFD21A'; R='#FF2D26'; S='#212A31'
im=cv2.imread('src/frente.jpg')
def px(x,y):
    b,g,r=np.median(im[y-2:y+3,x-2:x+3].reshape(-1,3),0); return '#%02X%02X%02X'%(int(r),int(g),int(b))
G=px(215,430);D='#28954A';F2=px(35,390);DI=px(169,360);O=px(256,270);Y=px(268,70);R=px(205,80);S=px(256,170)
print(dict(G=G,D=D,F2=F2,DI=DI,O=O,Y=Y,R=R,S=S))
def cr(p,closed=False):
    n=len(p);g=(lambda i:p[i%n]) if closed else (lambda i:p[max(0,min(n-1,i))])
    s='M%.2f %.2f'%p[0]
    for i in range(n if closed else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        s+=' C%.2f %.2f %.2f %.2f %.2f %.2f'%(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,c[0],c[1])
    return s+('Z' if closed else '')
def st(p,w=3.4,c=N,closed=False): return f'<path d="{cr(p,closed)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def fl(p,c): return f'<path d="{cr(p,True)}" fill="{c}"/>'
def poly(open_,inner,c):  # curva visivel + fechamento interno reto
    return f'<path d="{cr(open_)} '+' '.join('L%.1f %.1f'%q for q in inner)+f'Z" fill="{c}"/>'
def circ(x,y,r,f,w=0,sc=N): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{sc}" stroke-width="{w}"/>'
mir=lambda p:[(511-x,y) for x,y in p]
def sym(h): return h+mir(h[1:-1])[::-1] if h[0][0]==255.5 and h[-1][0]==255.5 else h
flip=lambda s:f'<g transform="translate(511 0) scale(-1 1)">{s}</g>'
P={}
# ---- asa (lado esquerdo da imagem)
f1=[(113,375),(109,366),(99,356.5),(78,342.5),(50,329),(32,323),(20,328),(16.5,339),(21,352),(31,362),(45,371),(58,375.5),(71,375)]
c2=[(64,377),(62,388),(66,401),(76,409),(90,412)]
f2=[(29,361),(18,363),(10.5,373),(11,386),(17,398),(30,406),(45,408),(58,406),(69,403)]
f3=[(36,408),(31,414),(32,424),(40,433.5),(54,437),(67,434),(80,425),(90,413)]
f4=[(67,434),(62.5,443),(66,452),(77,457.5),(90,456),(102,449)]
bk=[(102,449),(106,450),(115,445),(122,433),(126.5,418),(126,404)]
P['asa_antebraco']=(poly(f4+bk[1:],[(117,390),(88,408)],F2)+fl([(118,398),(119,415),(110,432),(104,444),(105,450),(115,445),(122,433),(126.5,418),(126,404)],D)
  +st(f4)+st(bk)+poly(f3,[(85,400),(50,400)],F2)+st(f3)+poly(f2,[(85,390),(60,362)],F2)+st(f2)
  +poly(c2+[(103,408),(112,401)],[(117,390),(100,380),(70,372)],G)+st(c2)+st([(90,412),(102,408.5),(111,401)],2)
  +poly(f1,[(84,385),(100,389),(117,390)],G)+st(f1)+st([(76,343),(69,351),(67.5,362),(72,375),(84,385),(101,389)],2)+circ(116.5,390.5,15,G))
ua=[(120,375),(126,364),(140,354),(155,346),(168,345)]
cx_,cy_,RR=116.5,390.5,39.5
fecho=[(cx_+RR*math.cos(math.radians(t)),cy_+RR*math.sin(math.radians(t))) for t in range(78,181,12)]
ub=[(168,378),(161,406),(151,417),(140,424.8)]+fecho
P['asa_braco']=(poly(ua+ub,[(95,378)],G)
  +poly([(166,385),(154,401),(140,411),(124,415),(108,412),(94,403),(86,390)],fecho[::-1]+[(140,424.8),(151,417),(161,406)],D)
  +st(ua)+st(ub))
P['disco_ombro']=circ(169.5,360,19.2,G,3.4)+circ(169.5,360,11.2,DI,1.8)
P['disco_cotovelo']=circ(116.5,390.5,18.2,G,3.4)+circ(116.5,390.5,10.2,DI,1.8)
# ---- corpo
sh=[(222,306),(205,322),(190,334),(180,343),(171,360),(166,382),(161,400),(160.5,420),(163.5,440),(169,455)]
hip=[(178.5,486),(180,500),(181.5,520)]
half=[(255.5,296),(222,300),(204,328),(195,344),(188,358),(180,380),(175,404),(171.5,430),(169.5,455),(172,470),(178,485),(187,500),(201,513),(222,524),(255.5,530)]
tor=sym(half)
def ds(p,w=3.4): return st(p,w)+st(mir(p),w)
b=''
for m in(lambda p:p,mir):
    b+=poly(m(sh),m([(200,455),(230,340)]),G)+fl(m([(163,415),(161,425),(164,440),(169,455),(175,450),(172,420)]),D)+st(m(sh))+poly(m(hip),m([(230,520),(210,490)]),D)+st(m(hip))
b+=fl(tor,G)
b+=f'<clipPath id="t"><path d="{cr(tor,True)}"/></clipPath><g clip-path="url(#t)">'
for m in(lambda p:p,mir): b+=fl(m([(165,425),(174,432),(177,452),(184,470),(196,486),(213,501),(235,512),(255.5,517),(255.5,540),(170,540),(150,470)]),D)
b+=f'<path d="M180 290H332V345Q256 349 180 345Z" fill="{D}"/></g>'
b+=st(tor,3.4,N,True)+ds([(209,335),(206,350),(207,365),(212,376),(222,383),(240,386.3),(255.5,387)],2)+ds([(172,421),(180,431),(200,447),(225,455),(255.5,457.5)],2)+st([(255.5,387),(255.5,526)],2)
P['tronco']=b
# ---- cabeca
P['antena']=f'<path d="M392 125L372 176L382 184L403 128Z" fill="#373A42" stroke="{N}" stroke-width="3.4" stroke-linejoin="round"/>'+circ(374,188,9,G,3.4)+circ(402.8,111,16,'#F9B908',3.4)+circ(401,108.5,12.6,Y)+circ(399,106,5.2,'#FFFFFF')
rf=[(222,140),(212,125),(197,109),(185,92),(180,74),(184,58),(194,51),(207,51),(219,58),(228,70),(238,100),(246,140)]
yf=[(255.5,14),(242,18),(233,28),(228,45),(227.5,72),(232,98),(240,120),(245,142),(255.5,145)]
P['crista']=''.join(fl(m(rf),R)+st(m(rf),3.4,N,True)+st(m([(198,66),(204,87),(214,104),(225,115)]),1.6,'#B8100E') for m in(lambda p:p,mir))+fl(sym(yf),Y)+st(sym(yf),3.4,N,True)+st([(255.5,32),(255.5,115)],1.6,'#C9930A')
hd=[(255.5,121.5),(230,122.5),(205,126),(180,133),(160,144),(145,158),(135,174),(129,191),(124,215),(122,243),(125,270),(131,291),(140,304),(155,315.5),(175,325),(200,331),(230,334),(255.5,335)]
sc=[(255.5,149.5),(225,150.5),(195,155),(172,164),(158,180),(151,200),(148,230),(150,260),(156,280),(166,292),(182,297),(205,298.5),(255.5,299)]
P['cabeca']=fl(sym(hd),G)+st(sym(hd),3.4,N,True)+fl(sym(sc),S)+st(sym(sc),3.2,N,True)
pl=[(125,195.5),(132,204),(136.5,220),(138,243),(136.5,266),(132,283),(125,290),(115,286),(108,265),(106,243),(108,220),(115,201)]
yr=[(115,205.5),(119,220),(120.5,243),(119,267),(114,282.5),(107,277),(101.5,262),(99.5,244),(101,228),(107,213)]
gi=[(107,213),(111,226),(112.5,244),(111,263),(107,277),(101.5,262),(99.5,244),(101,228)]
ear=fl(pl,G)+fl([(110,270),(124,274),(136,268),(132,283),(125,290),(115,286)],D)+st(pl,3.4,N,True)+fl(yr,Y)+fl(gi,G)+st(gi,2.4,N,True)+st(yr,3.4,N,True)
P['orelhas']=ear+flip(ear)
bh=[(255.5,242),(242,245),(230,252),(222,264),(219,277),(221,288),(226,302),(233,314),(244,324),(255.5,330)]
P['bico_neutro']=fl(sym(bh),O)+''.join(f'<ellipse cx="{x}" cy="257.5" rx="2.6" ry="5" fill="#C86C06" transform="rotate({r} {x} 257.5)"/>' for x,r in((242,-15),(270,15)))+st(sym(bh),3.4,N,True)+ds([(221,287),(232,294),(243,302.5),(250,308),(255.5,310)],3)
# ---- olhos de LED
_n=[0]
def led(polys,cx,cy=218,p=3.7):
    _n[0]+=1;i_='e%d'%_n[0]
    d=' '.join('M'+' L'.join('%.2f %.2f'%(cx+x,cy+y) for x,y in q)+'Z' for q in polys)
    s=f'<clipPath id="{i_}"><path d="{d}" clip-rule="evenodd"/></clipPath><g clip-path="url(#{i_})"><rect x="{cx-40}" y="{cy-40}" width="80" height="80" fill="#1893B6"/>'
    for j in range(-10,11):
        for i in range(-10,11): s+=f'<circle cx="{cx+i*p:.2f}" cy="{cy+j*p:.2f}" r="1.62" fill="#48DEF7"/>'
    return s+'</g>'
def el(a,b,t0=0,t1=360,cy=0): return [(a*math.cos(math.radians(t)),cy+b*math.sin(math.radians(t))) for t in np.linspace(t0,t1,60)]
ring=[q for q in [el(28,30,0,360)+el(16,18,360,0)]]
arco=[[(-32.5,24)]+el(32.5,32.5,180,360,9)+[(32.5,24),(18.5,24)]+el(18.5,18.5,360,180,9)+[(-18.5,24)]]
def desc(k): return [[(x,max(y,-6)) for x,y in el(26,23)]]
def verg(k): return [[(k*x,y) for x,y in [(-20,-24),(20,-5),(20,5),(-20,24),(-20,12),(5,0),(-20,-12)]]]
eyes={'normal':lambda k:[el(18,26)],'piscando':lambda k:[[(-27,1),(27,1),(27,11),(-27,11)]],'feliz':lambda k:arco,'desconfiado':desc,'surpreso':lambda k:ring,'envergonhado':verg}
for n,f in eyes.items(): P['olhos_'+n]=led(f(1),202)+led(f(-1),309)
flat=['tronco']
ORD=['tronco','asa_braco_E','asa_antebraco_E','disco_cotovelo_E','disco_ombro_E','asa_braco_D','asa_antebraco_D','disco_cotovelo_D','disco_ombro_D','antena','crista','cabeca','orelhas']+['olhos_'+n for n in eyes]+['bico_neutro']
Q={k:v for k,v in P.items() if not k.startswith(('asa','disco'))}
for k in('asa_braco','asa_antebraco','disco_cotovelo','disco_ombro'): Q[k+'_E']=P[k];Q[k+'_D']=flip(P[k])
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="3000" height="3000">{body}</svg>'
if __name__=='__main__':
    os.makedirs('svg',exist_ok=True);os.makedirs('png',exist_ok=True)
    for k in ORD:
        open(f'svg/{k}.svg','w').write(svg(Q[k])); cairosvg.svg2png(bytestring=svg(Q[k]).encode(),write_to=f'png/{k}.png')
    vis=[k for k in ORD if not k.startswith('olhos_') or k=='olhos_feliz']
    cairosvg.svg2png(bytestring=svg('<rect width="512" height="512" fill="#fff"/>'+''.join(Q[k] for k in vis)).encode(),write_to='montado.png',output_width=1024,output_height=1024)
    m=cv2.imread('montado.png');o=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_CUBIC)
    s=cv2.resize(m,(512,512),interpolation=cv2.INTER_AREA);d=np.abs(s.astype(int)-im).max(2)
    print('dif>60: %.2f%%'%((d>60).mean()*100))
    cv2.imwrite('comp.png',np.hstack([o,m]));cv2.imwrite('dif.png',255-np.clip(d*2,0,255).astype(np.uint8))
    c=[]
    for n in eyes:
        c.append(cairosvg.svg2png(bytestring=svg(Q['cabeca']+Q['olhos_'+n]+Q['bico_neutro']).encode(),output_width=360,output_height=360))
    c=[cv2.imdecode(np.frombuffer(x,np.uint8),-1)[75:245,60:300,:3] for x in c]; cv2.imwrite('olhos.png',np.vstack([np.hstack(c[:3]),np.hstack(c[3:])]))
