import cairosvg,cv2,numpy as np,math
N='#0B0F1C';L='#A07BCB';LD='#8462B0';LL='#B596DB';C='#FDDCB0';CD='#EDBB8C';OR='#FFAA14';Y='#FFC42E';YD='#E8971A'
VX,VY,VS=-58,52,512;MG=70;W=1200;K=W/VS;SW=3
def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VX} {VY} {VS} {VS}" width="{W}" height="{W}">{b}</svg>'
def ren(b,big=False):
    q=svg(b)
    if big: z=round((VS+2*MG)*K);q=q.replace(f'viewBox="{VX} {VY} {VS} {VS}" width="{W}" height="{W}"',f'viewBox="{VX-MG} {VY-MG} {VS+2*MG} {VS+2*MG}" width="{z}" height="{z}"')
    a=cv2.imdecode(np.frombuffer(cairosvg.svg2png(bytestring=q.encode()),np.uint8),-1)
    f=a[:,:,3:4].astype(np.uint16);a[:,:,:3]=(a[:,:,:3]*f//255).astype(np.uint8);return a
def cr(p,closed=False,mv=True):
    n=len(p);g=(lambda i:p[i%n]) if closed else (lambda i:p[max(0,min(n-1,i))])
    s=('M' if mv else 'L')+'%.2f %.2f'%tuple(p[0])
    for i in range(n if closed else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        s+=' C%.2f %.2f %.2f %.2f %.2f %.2f'%(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,c[0],c[1])
    return s+('Z' if closed else '')
def multi(segs): return ' '.join(cr(s,False,i==0) for i,s in enumerate(segs))+'Z'
def pa(d,f='none',st=N,w=SW,x=''): return f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def nf(d,f,x=''): return f'<path d="{d}" fill="{f}" {x}/>'
def ln(p,w=SW,c=N,x=''): return pa(cr(p),'none',c,w,x)
def el(x,y,a,b,f,st='none',w=0): return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{a:.2f}" ry="{b:.2f}" fill="{f}" stroke="{st}" stroke-width="{w}"/>'
def limb(p,r,q,s):
    dx,dy=q[0]-p[0],q[1]-p[1];d=math.hypot(dx,dy);a=math.atan2(dy,dx);b=math.acos((r-s)/d)
    P=lambda c,R,t:(c[0]+R*math.cos(t),c[1]+R*math.sin(t))
    p1,p2,q1,q2=P(p,r,a+b),P(p,r,a-b),P(q,s,a+b),P(q,s,a-b)
    return 'M%.2f %.2f A%.2f %.2f 0 1 1 %.2f %.2f L%.2f %.2f A%.2f %.2f 0 0 1 %.2f %.2fZ'%(*p1,r,r,*p2,*q2,s,s,*q1)
def feather(b,t,w,f,c=0):
    dx,dy=t[0]-b[0],t[1]-b[1];d=math.hypot(dx,dy);u=(dx/d,dy/d);n=(-u[1],u[0])
    P=lambda k,s:(b[0]+dx*k+n[0]*(w*s+c*4*k*(1-k)),b[1]+dy*k+n[1]*(w*s+c*4*k*(1-k)))
    return pa(cr([P(0,.55),P(.45,.95),P(.8,.85),P(.97,.42),P(1.0,0),P(.97,-.42),P(.8,-.85),P(.45,-.95),P(0,-.55)],True),f)+ln([P(.62,.05),P(.88,0)],1.4,LD if f==L else '#6C4E96')
S={}
# corpo
body=[(135,380),(124,415),(119,455),(121,485),(128,508),(140,528),(155,543),(175,556),(200,563),(225,565),(250,563),(275,554),(295,540),(312,520),(325,498),(331,470),(330,440),(324,412),(308,380)]
belly=[(160,385),(145,408),(137,438),(135,465),(139,490),(149,513),(165,533),(190,548),(222,553),(255,547),(280,530),(297,508),(306,485),(308,455),(303,425),(296,404),(285,385)]
S['corpo']=pa(cr(body,True),L)+nf(cr(belly,True),C)+''.join(ln([(x-11,y-9),(x-7,y-2),(x,y),(x+7,y-2),(x+11,y-9)],2,CD) for x,y in[(172,464),(214,470),(256,466),(180,494),(224,500),(266,493),(202,524),(246,524)])+''.join(ln(p,1.8,'#6C4E96') for p in[[(125,470),(130,482)],[(131,496),(138,507)],[(325,470),(320,482)],[(317,498),(311,508)]])
# asa livre (lado direito da imagem), atras do corpo
SR,ER=(318,428),(354,466)
U=lambda x,y,a=0,q='#6C4E96':f'<g transform="rotate({a} {x} {y})">'+ln([(x-7,y-4),(x-4,y+1),(x,y+2.5),(x+4,y+1),(x+7,y-4)],1.8,q)+'</g>'
S['r_penas']=feather((348,470),(316,548),17,LD)+feather((356,474),(344,556),17,LD)+feather((362,470),(376,540),17,L)+feather((364,460),(402,508),16,L)+feather((362,450),(412,474),13,L)
S['r_braco']=feather((334,452),(330,508),13,L)+feather((346,458),(352,514),14,L)+pa(limb(SR,31,ER,23),L)+U(342,476,10)+U(358,474,-15)+U(338,456,10)+U(354,454,-10)+U(346,436,-10)
# asa da lupa (lado esquerdo da imagem): igual a outra, atras do corpo, com a lupa entre as penas
mx=lambda p:(449-p[0],p[1])
SL,EL,HL=mx(SR),mx(ER),(80,503)
S['l_atras']=feather(mx((362,450)),mx((412,474)),13,L)+feather(mx((364,460)),mx((402,508)),16,L)+feather(mx((348,470)),mx((316,548)),17,LD)+feather(mx((356,474)),mx((344,556)),17,LD)
S['l_frente']=feather(mx((350,474)),mx((330,546)),13,L)+feather(mx((362,470)),mx((374,541)),16,L)
S['l_braco']=feather(mx((334,452)),mx((330,508)),13,L)+feather(mx((346,458)),mx((352,512)),14,L)+pa(limb(SL,31,EL,23),L)+U(107,476,-10)+U(91,474,15)+U(111,456,-10)+U(95,454,10)+U(103,436,10)
lx,ly=HL
S['lupa']=(f'<g transform="rotate(-116 {lx} {ly})">'+pa(f'M{lx-5} {ly-30}L{lx-6.6} {ly+34}Q{lx} {ly+41} {lx+6.6} {ly+34}L{lx+5} {ly-30}Z','#9A531F')
  +pa(f'M{lx-6} {ly-42}H{lx+6}V{ly-30}H{lx-6}Z',Y,N,2.6)+el(lx,ly-73,33,33,'#F5AE1F',N,SW)+el(lx,ly-73,26,26,'#ACE5FB',N,2.4)+'</g>')
_a=math.radians(-116);_cx,_cy=lx+73*math.sin(_a),ly-73*math.cos(_a)
S['lupa']+=ln([(_cx-16,_cy+5),(_cx-17,_cy-5),(_cx-10,_cy-15)],5,'#FFFFFF')+ln([(_cx-11,_cy+14),(_cx-10,_cy+15)],5,'#FFFFFF')
# cabeca
head=[[(121,226),(110,219),(99,210),(95,209),(92,215),(93,227)],[(93,227),(89,229),(88,236),(91,245),(97,251)],[(97,251),(92,253),(92,259),(97,266),(105,270)],[(105,270),(102,273),(107,277),(115,275)],
 [(115,275),(107,291),(102,308),(100,324),(101,340),(105,354),(112,366),(122,378),(140,390),(170,399),(200,404),(225,405),(255,403),(285,396),(310,384),(326,369),(336,353),(341,336),(342,318),(340,301),(334,283),(327,268)],
 [(327,268),(333,268),(333,263),(328,260)],[(328,260),(336,257),(340,251),(338,246)],[(338,246),(343,239),(343,229),(340,224),(337,225)],[(337,225),(338,215),(336,207),(333,205),(327,208),(315,219),(303,227),(293,230)],[(293,230),(275,218),(240,212),(190,220),(150,232),(121,226)]]
face=[(212,318),(210,300),(204,280),(190,266),(170,260),(150,265),(135,280),(125,300),(121,322),(124,343),(133,362),(147,378),(170,390),(200,398),(225,400),(255,398),(285,386),(305,370),(318,350),(323,325),(321,300),(312,280),(297,264),(277,255),(258,261),(243,280),(237,300),(236,320),(224,331)]
S['cabeca']=pa(multi(head),L)+f'<clipPath id="hc"><path d="{multi(head)}"/></clipPath><g clip-path="url(#hc)"><g transform="translate(0 6)">'+nf(cr([(121,238),(160,250),(230,233),(300,220),(280,190),(200,190)],True),LD)+'</g></g>'+nf(cr(face,True),C)+''.join(ln(p,1.8,'#6C4E96') for p in[[(98,231),(103,238),(108,243)],[(101,254),(108,257)],[(332,230),(327,238),(322,242)],[(329,250),(322,254)],[(103,338),(108,350)],[(109,357),(116,367)],[(339,338),(334,350)],[(332,357),(325,367)],[(103,308),(106,300)],[(338,302),(335,294)]])
br=[(121,239),(122,226),(133,212),(148,198),(170,183),(195,173),(222,168),(242,167),(262,171),(280,179),(292,190),(298,203),(296,215),(288,223),(262,227),(230,233),(190,242),(160,249),(140,253),(128,250)]
pl=[[(118,236),(150,222),(200,206),(250,194),(302,189)],[(152,254),(146,230),(155,203),(172,180)],[(214,240),(201,215),(194,195),(196,170)],[(264,230),(271,205),(262,185),(235,164)]]
S['boina']=el(195,165.5,8,8,'#7A2632',N,SW)+nf(cr(br,True),'#8C2F3C')+f'<clipPath id="bc"><path d="{cr(br,True)}"/></clipPath><g clip-path="url(#bc)">'+''.join(ln(p,9,'#B84355','stroke-opacity=".75"') for p in pl)+''.join(ln(p,1.6,'#6A1F2B') for p in pl)+nf(cr([(118,240),(160,243),(230,226),(300,208),(300,240),(200,262),(120,262)],True),'#5E1B27','fill-opacity=".35"')+'</g>'+pa(cr(br,True))
sc=[[(118,369),(135,378),(160,386),(190,392),(225,395),(262,393),(295,385),(315,376),(328,368)],[(328,368),(335,375),(333,385)],[(333,385),(339,392),(337,402),(325,413),(308,422),(285,430),(262,434),(235,437),(205,436),(170,429),(140,419),(118,406),(109,396),(108,389),(113,385)],[(113,385),(110,377),(113,370),(118,369)]]
S['cachecol']=pa(multi(sc),Y)+ln([(114,386),(140,398),(175,408),(215,413),(262,411)],1.8,YD)+ln([(332,386),(322,395),(308,402)],1.8,YD)+ln([(150,410),(185,421),(225,425),(258,423)],1.4,YD)
tl=[(262,391),(272,389),(285,385),(293,384),(299,389),(306,407),(313,431),(318,456),(315,460),(300,464),(286,466),(274,464),(271,440),(269,412),(265,397)]
S['ponta']=''.join(pa(limb((x,461-(i>2)*2-(i>3)*2),5,(x+1,484-(i>2)*3-(i>3)*3),4.6),Y,N,2.6) for i,x in enumerate((279,288,297,306,313)))+pa(cr(tl,True),Y)+ln([(274,446),(292,447),(314,441)],1.8,YD)+ln([(281,396),(287,425),(290,460)],1.4,YD)+ln([(273,420),(290,421),(308,415)],1.4,YD)
# ---- rosto dinamico
EYES=[(173,319),(274,315)]
VIS={'rest':(0,1,0),'M':(0,.9,0),'A':(1,1,.05),'E':(.62,1.06,.25),'I':(.32,1.13,.35),'O':(.8,.7,0),'U':(.42,.48,0),'F':(.16,.95,0),'L':(.48,.95,1),'S':(.2,1.04,.5),'X':(.34,.64,.3),'R':(.52,.88,.6)}
# expressao: palp sup, palp inf, angulo palp, pupila(dx,dy), escala, sobr esq(dy,rot), sobr dir(dy,rot), sorriso
EXP={'neutra':(0,0,0,0,0,1,0,0,0,0,.25),'feliz':(0,.27,0,0,0,1.06,-3,0,-3,0,1),'curiosa':(0,0,0,3,-2,1.05,0,0,-9,6,.4),'desconfiada':(.40,.20,.10,6,1,.86,5,8,-4,4,-.2),
 'surpresa':(-.05,0,0,0,0,.78,-6,0,-9,0,0),'pensativa':(.18,0,0,7,-11,.95,-2,-4,-6,6,-.1),'orgulhosa':(.34,.24,-.06,0,0,1,-5,-6,-5,6,1),'preocupada':(.14,0,-.14,0,3,.95,-1,-16,-1,16,-.9)}
def rosto(v,e,blink=0,look=(0,0)):
    o,w,t=v;up,lo,an,px,py,ps,b1,r1,b2,r2,sm=e;px+=look[0];py+=look[1];s=''
    for i,(x,y) in enumerate(EYES):
        k=1 if i==0 else -1;rx,ry=30,33;cx=x+(7 if i==0 else -6)*.75+px;cy=y+4+py
        d=f'M{x-rx} {y}A{rx} {ry} 0 1 1 {x+rx} {y}A{rx} {ry} 0 1 1 {x-rx} {y}Z'
        s+=nf(d,'#FFFFFF')+f'<clipPath id="o{i}"><path d="{d}"/></clipPath><g clip-path="url(#o{i})">'
        s+=el(cx,cy,21*ps**.4,23*ps**.4,'#94500F',N,2)+nf(cr([(cx-17,cy+7),(cx-9,cy+18),(cx,cy+20.5),(cx+9,cy+18),(cx+17,cy+7),(cx+9,cy+12),(cx,cy+13.5),(cx-9,cy+12)],True),'#E5861A')
        s+=el(cx,cy,14.3*ps,16*ps,'#07070C')+el(cx-7.5,cy-9,5.8,5.8,'#FFFFFF')+el(cx+6.5,cy+8,2.4,2.4,'#FFFFFF')
        U=up+(.64-up)*blink;V=lo+(.36-lo)*blink
        if U>.045:
            q=y-ry+2*ry*U;b=5*(U-.25)*2;a=an*k*rx*(1-blink)
            e_=f'M{x-rx-3} {q-a}Q{x} {q+b*2+3} {x+rx+3} {q+a}';s+=nf(e_+f'V{y-ry-6}H{x-rx-3}Z',LL)+pa(e_,'none',N,3.4)
        if V>.03:
            q=y+ry-2*ry*V;e_=f'M{x-rx-3} {q+7*(1-blink)}Q{x} {q-7+blink*17} {x+rx+3} {q+7*(1-blink)}'
            s+=nf(e_+f'V{y+ry+6}H{x-rx-3}Z','#F1C79A')+pa(e_,'none',N,2.4)
        s+='</g>'+pa(d,'none',N,2)+pa(f'M{x-rx*.94:.2f} {y-ry*.34:.2f}A{rx} {ry} 0 0 1 {x+rx*.94:.2f} {y-ry*.34:.2f}','none',N,4.6)
    for (p,ox,oy,dy,r) in(([(143,271),(152,259),(166,252),(179,255),(189,266),(178,262),(166,260.5),(154,264)],166,260,b1,r1),([(255,264),(264,252),(277,247),(289,251),(298,262),(289,257.5),(277,255.5),(266,259)],277,255,b2,r2)):
        s+=f'<g transform="translate(0 {dy:.2f}) rotate({r:.2f} {ox} {oy})">'+pa(cr(p,True),'#48325F','#48325F',1.5)+'</g>'
    # bico
    X=224.5;h=17.5*w;top=346;bot=358+o*15.5;c=sm*2.6
    s+=pa(cr([(X-h,top-2-c),(X-h*.93,top+(bot-top)*.5),(X-h*.55,bot-2.5),(X,bot),(X+h*.55,bot-2.5),(X+h*.93,top+(bot-top)*.5),(X+h,top-2-c)])+'Z',OR,N,2.8)
    if o>.04:
        ih=h-4.2;ib=bot-4.6;d=cr([(X-ih,top-1-c),(X-ih*.9,top+(ib-top)*.5),(X-ih*.5,ib-1.8),(X,ib),(X+ih*.5,ib-1.8),(X+ih*.9,top+(ib-top)*.5),(X+ih,top-1-c)])+'Z'
        s+=f'<clipPath id="m"><path d="{d}"/></clipPath>'+nf(d,'#3B0A16')+'<g clip-path="url(#m)">'+el(X,ib+3-t*(ib-top)*.42,ih*.72,6+o*3.5,'#F0483F')+'</g>'+pa(d,'none',N,1.6)
    u=1+(w-1)*.3;q=lambda x,y:(X+(x-X)*u,y+(1.2 if w==.9 else 0))
    s+=pa(cr([q(205,345-c),q(209,336-c*.4),q(214,327),q(224.5,322),q(235,327),q(240,336-c*.4),q(244,345-c)])+' '+cr([q(244,345-c),q(237,345-c*.4),q(231,348),q(224.5,353),q(218,348),q(212,345-c*.4),q(205,345-c)],False,False)+'Z',OR,N,2.8)
    s+=el(217.5,332,1.6,2.1,'#B9650B')+el(231.5,332,1.6,2.1,'#B9650B')+ln([(219,328),(224,325.5)],2,'#FFD070')
    return s
R={k:ren(v,True) for k,v in S.items()}
def rot(cx,cy,d):
    t=math.radians(d);c,s=math.cos(t),math.sin(t);return np.array([[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy],[0,0,1]])
def tr(x,y):return np.array([[1,0,x],[0,1,y],[0,0,1.]])
Sc=np.array([[K,0,-VX*K],[0,K,-VY*K],[0,0,1.]]);Si=np.linalg.inv(Sc);Sb=np.array([[1/K,0,VX-MG],[0,1/K,VY-MG],[0,0,1.]])
def put(bg,a,M):
    w=cv2.warpAffine(a,(Sc@M@(Si if a.shape[0]==W else Sb))[:2],(W,W),flags=cv2.INTER_LINEAR)
    return cv2.add(cv2.multiply(bg,cv2.cvtColor(255-w[:,:,3],cv2.COLOR_GRAY2BGR),scale=1/255),w[:,:,:3])
def frame(v,e,blink=0,look=(0,0),h=0,lag=0,ls=0,le=0,lw=0,rs=0,re=0,by=0,bg=(250,240,228)):
    f=np.array(bg,np.uint8) if isinstance(bg,np.ndarray) else np.full((W,W,3),bg,np.uint8);B=tr(0,by)
    A=B@rot(*SR,rs);f=put(f,R['r_penas'],A@rot(*ER,re));f=put(f,R['r_braco'],A)
    A=B@rot(*SL,ls);F=A@rot(*EL,le);Q=F@rot(*HL,lw-.6*(ls+le))
    for k,M in(('l_atras',F),('lupa',Q),('l_frente',F),('l_braco',A)): f=put(f,R[k],M)
    f=put(f,R['corpo'],B)
    H=tr(0,by*1.4)@rot(223,388,h)
    f=put(f,R['cabeca'],H);f=put(f,ren(rosto(v,e,blink,look)),H);f=put(f,R['boina'],H@rot(210,240,lag*.8))
    for k,M in(('cachecol',B@rot(223,400,h*.18)),('ponta',B@rot(282,392,h*.18+lag*2.2))): f=put(f,R[k],M)
    return f
if __name__=='__main__':
    im=cv2.imread('src/v2.jpg');o=cv2.resize(im[100:564,0:],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
    l=[]
    for ls,le in((0,0),(-5,-5),(-5,8),(10,-8),(18,0),(22,10)):
        l.append(cv2.resize(frame(VIS['A'],EXP['neutra'],ls=ls,le=le,lw=0,rs=-ls,re=-le),None,fx=.58,fy=.58,interpolation=cv2.INTER_AREA))
    cv2.imwrite('asas.png',np.vstack([np.hstack(l[:3]),np.hstack(l[3:])]))
