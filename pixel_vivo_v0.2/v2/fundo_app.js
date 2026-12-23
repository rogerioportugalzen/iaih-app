/* Cenário animado do próprio app (trilha), 7 s em loop a 24 quadros */
const LP=20,TAU=Math.PI*2,V=innerHeight>innerWidth,W=innerWidth,H=innerHeight,id=i=>document.getElementById(i),APP=1;
const IM=Array.from({length:168},(_,i)=>{const m=new Image();m.src=`app/${V?'9x16':'16x9'}/${String(i+1).padStart(3,'0')}.jpg`;return m});
const cv=id('ap');cv.width=W;cv.height=H;const cx2=cv.getContext('2d');
function camada(y,r,per,c1,c2,s){let d='';const n=Math.round(per/(r*1.15)),L=W+2*per;for(let i=0;i*per/n<L+per;i++){const j=i%n,x=-per+i*per/n,q=r*(.72+.5*Math.abs(Math.sin(j*2.3+s)));d+=`M${(x-q).toFixed(1)} ${(y-22*Math.abs(Math.sin(j*1.7+s))).toFixed(1)}a${q.toFixed(1)} ${q.toFixed(1)} 0 1 0 ${(2*q).toFixed(1)} 0a${q.toFixed(1)} ${q.toFixed(1)} 0 1 0 ${(-2*q).toFixed(1)} 0`}
 return `<defs><linearGradient id=g${s} x1=0 x2=0 y1="${y-r}" y2="${H}" gradientUnits=userSpaceOnUse><stop stop-color="${c1}"/><stop offset=1 stop-color="${c2}"/></linearGradient></defs><g data-per="${per}" fill="url(#g${s})"><path d="${d}"/><rect x="${-2*per}" y="${y-r*.3}" width="${W+5*per}" height="${H-y+r+90}"/></g>`}
id('n3').innerHTML=camada(H-(V?60:26),V?84:74,V?480:560,'#FFABD8','#FF82C8',3);const N3=id('n3').querySelector('g');
let T0=0;function fundo(t){const i=Math.floor(T0*24+1e-6)%168;cx2.drawImage(IM[i],0,0,W,H);N3.setAttribute('transform',`translate(${-560*(V?480/560:1)*t/LP} ${Math.sin(TAU*3*t/LP)*4})`)}
