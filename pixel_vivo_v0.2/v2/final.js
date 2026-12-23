const LEG={a:'Oi!',a2:'Eu sou o *Pixel,* o robô do Iaih!',b:'Você já usa inteligência artificial?',b2:'Então vem aprender a *usar bem!*',c:'Aqui, a gente descobre *como ela funciona* por dentro,',c2:'sem precisar programar.',d:'Aprende a *pesquisar:*',d2:'fazer boas perguntas...',d3:'e procurar em mais de um lugar.',e:'Aprende a *avaliar* cada resposta...',e2:'porque, às vezes, a IA inventa.',f:'Usa a IA para *estudar* e *criar,*',f2:'sem deixar ela pensar no nosso lugar.',g:'E conhece os *cuidados:*',g2:'senha, endereço e foto...',g3:'a gente não conta pra ela.',h:'Tudo em missões curtas, com jogos e figurinhas.',h2:'E sempre tem *missão nova* chegando!',h3:'Qual vai ser a sua *primeira?*'};
let M,pixel,KS,at=-1;const bb=id('bal'),px=id('px');
function inicia(D){M=monta(D.T,D.vol);M.W=D.W;KS=Object.keys(LEG);
 if(V)M.R.pose.forEach(p=>{for(const k of ['ce','cd'])if(p[k]>85&&p[k]<125)p[k]=132;for(const k of ['oe','od'])if(p[k]>12&&p[k]<19)p[k]=12});
 const PW=V?1130:1090,PH=PW*1060/1120;px.style.cssText=`width:${PW}px;height:${PH}px;left:${V?540-PW/2:(typeof APP!=='undefined'?1230:1330)-PW/2}px;top:${H-PH+(V?10:24)}px`;pixel=Pixel.criar(px,{solto:true});
 id('lg').style.cssText='z-index:3';id('site').style.top=V?'742px':'376px';if(!V)id('site').style.fontSize='100px';
 bb.style.cssText=V?'left:50%;width:max-content;max-width:930px;bottom:'+(H-797)+'px;--ox:50%;--oy:110%;text-align:center;font-size:100px':'right:'+(typeof APP!=='undefined'?1140:1050)+'px;width:max-content;max-width:'+(typeof APP!=='undefined'?700:790)+'px;top:49%;--ox:110%;--oy:50%';
 id('rabo').style.cssText=V?'left:calc(50% - 56px);bottom:-112px':'right:-112px;top:calc(50% - 60px)';const r=id('rabo').firstChild;r.setAttribute('d',V?'M0 -2 L60 104 L112 -2':'M-2 0 L104 74 L-2 104');r.setAttribute('style','fill:#FFF6E0;stroke:#1A1033;stroke-width:8;stroke-linejoin:round');FE=39.05;M.dur=44;M.R.pose=M.R.pose.filter(p=>p.t<FE);
 M.R.pose.push({t:FE,d:.5,od:4,cd:0,maod:'solta',cab:0},{t:39.85,d:.45,simb:'',exp:'feliz',cab:-6,caby:0,od:30,cd:128,maod:'aberta'},{t:40.9,d:.5,cab:6},{t:41.8,d:.5,cab:-5},{t:42.7,d:.5,cab:2});M.R.acena.push({t:40,d:3.2,lado:'d'});return M.dur}
let FE;const suave=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)},mola=u=>{u=Math.max(0,Math.min(1,u));return 1+2.4*Math.pow(u-1,3)+1.4*Math.pow(u-1,2)};
/* fecho: a marca do canto cresce até o centro, entra o endereço e o Pixel acena */
function fecho(t){const u=suave((t-FE)/.85),m=t>FE?mola((t-FE-.1)/.85):0,L=id('lg'),w=L.offsetWidth,h=L.offsetHeight,x0=V?540:70+w/2,y0=(V?110:60)+h/2,x1=W/2,y1=V?500:212,e=V?2.75:2;
 L.style.left='0';L.style.top='0';L.style.transform=`translate(${x0+(x1-x0)*m-w/2}px,${y0+(y1-y0)*m-h/2}px) scale(${1+(e-1)*m}) rotate(${t>FE+1?Math.sin(t*2)*.8:0}deg)`;
 px.style.transformOrigin='50% 100%';px.style.transform=V?`translateY(${u*70}px)`:`translate(${u*(W/2-1230)}px,${u*62}px) scale(${1-.42*u})`;
 const s=id('site'),k=(t-40.12)/.4;s.style.opacity=k>0?1:0;s.style.transform=`translateX(-50%) scale(${Math.max(.01,mola(k))}) rotate(${-Math.sin(t*2)*.6}deg)`}
function desenha(t){if(typeof APP!=='undefined')T0=t;
 const s=pixel.tocar(M.R,t);fundo(t%LP,s.cab*1.4);
 fecho(t);let k=-1;KS.forEach((f,i)=>{if(t>=M.T[f][0]-.1)k=i});if(k<0){bb.style.opacity=0;return}
 const K=KS[k],f=M.T[K],n=KS[k+1],fim=n?Math.max(f[1]-.02,M.T[n][0]-.2):FE-.1;
 if(at!==k){at=k;let forte=0;id('tx').innerHTML=LEG[K].split(' ').map(w=>{const ab=w[0]==='*';if(ab)forte=1;const fe=/\*$/.test(w),x=w.replace(/\*/g,''),h=forte?`<b>${x}</b>`:x;if(fe)forte=0;return `<i>${h}</i>`}).join(' ');id('tx').style.fontSize=LEG[K].length>50?(V?'82px':'76px'):''}
 const u=Math.min(1,(t-f[0]+.1)/.22),e=1+2.7*Math.pow(u-1,3)+1.7*Math.pow(u-1,2),sa=Math.max(0,Math.min(1,(t-fim)/.1));
 bb.style.opacity=sa>=1?0:1;bb.style.transform=`${V?'translateX(-50%)':'translateY(-50%)'} scale(${Math.max(.01,(.6+.4*e)*(1-.25*sa))}) rotate(${Math.sin(t*1.5)*.7}deg)`;
 const ws=[...id('tx').querySelectorAll('i')],wt=M.W[K];ws.forEach((w,i)=>w.style.opacity=Math.max(0,Math.min(1,(t-(wt[Math.min(i,wt.length-1)]-.1))/.1)));
}
