from pecas import cr,fl,st,N,O,Q,svg,eyes
import cairosvg,cv2,numpy as np
VIS={'rest':(0,1,0),'M':(0,.93,0),'A':(1,1,.05),'E':(.62,1.05,.25),'I':(.34,1.1,.35),'O':(.85,.74,0),'U':(.45,.56,0),'F':(.17,.96,0),'L':(.5,.95,1),'S':(.22,1.04,.5),'X':(.36,.7,.3),'R':(.55,.9,.6)}
_k=[0]
def bico(o,w,t):
    X=255.5;u=1+(w-1)*.3;h=31.5*w;top=289;bot=330+o*19-(1 if o==0 and w==.93 else 0)
    low=[(X-h,top-4),(X-h*.86,top+(bot-top)*.38),(X-h*.52,top+(bot-top)*.82),(X,bot),(X+h*.52,top+(bot-top)*.82),(X+h*.86,top+(bot-top)*.38),(X+h,top-4)]
    s=f'<path d="{cr(low)}Z" fill="{O}" stroke="{N}" stroke-width="3.4" stroke-linejoin="round"/>'
    if o>.03:
        _k[0]+=1;i=f'bk{_k[0]}';a=min(1,o*3);ih=h-6;ib=310+(bot-7-310)*a
        q=[(X-ih,top-2),(X-ih*.84,top+(ib-top)*.42),(X-ih*.48,top+(ib-top)*.84),(X,ib),(X+ih*.48,top+(ib-top)*.84),(X+ih*.84,top+(ib-top)*.42),(X+ih,top-2)]
        d=cr(q)+'Z';s+=f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="#3B0A16"/><g clip-path="url(#{i})"><ellipse cx="{X}" cy="{ib+5-t*10}" rx="{ih*.62}" ry="{8+o*7}" fill="#F0483F"/></g><path d="{d}" fill="none" stroke="{N}" stroke-width="2"/>'
    p=lambda x,y:(X+(x-X)*u,y)
    up=[p(221,288),p(219,277),p(222,264),p(230,252),p(242,245),p(255.5,242),p(269,245),p(281,252),p(289,264),p(292,277),p(290,288)]
    edge=[p(290,288),p(279,294.5),p(268,303),p(261,308.5),p(255.5,310.5),p(250,308.5),p(243,303),p(232,294.5),p(221,288)]
    s+=f'<path d="{cr(up)} {cr(edge).replace("M","L",1)}Z" fill="{O}" stroke="{N}" stroke-width="3.4" stroke-linejoin="round"/>'
    return s+''.join(f'<ellipse cx="{x}" cy="257.5" rx="2.6" ry="5" fill="#C86C06" transform="rotate({r} {x} 257.5)"/>' for x,r in((242,-15),(269,15)))
if __name__=='__main__':
    l=[]
    for i,(n,v) in enumerate(VIS.items()):
        e=['normal','normal','feliz','normal','feliz','surpreso','normal','desconfiado','normal','feliz','envergonhado','normal'][i]
        b='<rect width="512" height="512" fill="#E4F0FA"/>'+Q['tronco']+Q['antena']+Q['crista']+Q['cabeca']+Q['orelhas']+Q['olhos_'+e]+bico(*v)
        a=cv2.imdecode(np.frombuffer(cairosvg.svg2png(bytestring=svg(b).encode(),output_width=620,output_height=620),np.uint8),-1)[130:460,85:535,:3].copy()
        cv2.putText(a,n,(10,30),0,.9,(74,48,31),2,cv2.LINE_AA);l.append(a)
    cv2.imwrite('bicos.png',np.vstack([np.hstack(l[i:i+4]) for i in(0,4,8)]))
