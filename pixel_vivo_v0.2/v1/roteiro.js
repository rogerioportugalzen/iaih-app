/* Cada fala tem início e fim (tempos.json, da voz real). Os gestos são frações da fala: mudou a voz, tudo acompanha. */
const TXT=[
['a','Oi!'],['a2','Eu sou o Pixel, o robô do Iaih!'],
['b','Você já usa inteligência artificial?'],['b2','Então vem aprender a usar bem!'],
['c','Aqui, a gente descobre como ela funciona por dentro,'],['c2','sem precisar programar.'],
['d','Aprende a pesquisar:'],['d2','fazer boas perguntas...'],['d3','e procurar em mais de um lugar.'],
['e','Aprende a avaliar cada resposta...'],['e2','porque, às vezes, a IA inventa.'],
['f','Usa a IA para estudar e criar,'],['f2','sem deixar ela pensar no nosso lugar.'],
['g','E conhece os cuidados:'],['g2','senha, endereço e foto...'],['g3','a gente não conta pra ela.'],
['h','Tudo em missões curtas, com jogos e figurinhas.'],['h2','E sempre tem missão nova chegando!'],['h3','Qual vai ser a sua primeira?']];
function monta(T,vol){
 if(!T){let t=1.0;T={};TXT.forEach(([k,s],i)=>{const d=.25+s.length/16;T[k]=[t,t+d];const n=TXT[i+1];t+=d+(n&&n[0][0]!==k[0]?.75:.22)})}
 const dur=T.h3[1]+2,P=[],pis=[],ac=[],at=(k,u)=>T[k][0]+(T[k][1]-T[k][0])*u;
 const q=(k,u,o,off)=>P.push(Object.assign({t:at(k,u)+(off||0),d:.45},o));
 const BAIXO={oe:4,ce:0,me:0,maoe:'solta',od:4,cd:0,md:0,maod:'solta'};
 P.push({t:0,d:.01,y:760,exp:'feliz'},{t:.15,d:.8,y:0,salto:1});
 q('a',0,{od:30,cd:128,maod:'aberta',cab:-7,olhx:-8},-.25);ac.push({t:at('a',0),d:at('a2',.55)-at('a',0),lado:'d'});
 q('a2',.05,{cab:6,olhx:8});q('a2',.45,{cab:-5,olhx:-4});q('a2',.8,Object.assign({cab:3},BAIXO));
 q('b',0,{exp:'normal',cab:-9,olhx:-22,olhy:-8,caby:6},-.15);q('b',.45,{cab:8,olhx:24,exp:'pensativo'});q('b',.95,{cab:0,olhx:0,olhy:0,caby:0});
 q('b2',0,{exp:'estrela',oe:18,ce:122,od:18,cd:122,maoe:'aberta',maod:'aberta',y:-14,salto:1},-.1);q('b2',.5,{cab:6,y:0});q('b2',.85,Object.assign({cab:-3},BAIXO));
 q('c',0,{exp:'normal',cab:5,olhx:16,olhy:10},-.1);q('c',.3,{cab:-6,olhx:-16});q('c',.55,{simb:'engrenagem',cab:7,olhx:0,olhy:0});q('c',.8,{cab:-7});
 q('c2',.05,{simb:'',exp:'feliz',cab:5,oe:14,ce:92,maoe:'aberta',od:14,cd:92,maod:'aberta'});q('c2',.8,Object.assign({cab:0},BAIXO));
 q('d',0,{exp:'normal',cab:-5,olhx:-10,oe:20,ce:132,maoe:'aponta'},-.1);q('d',.3,{simb:'lupa',cab:5,olhx:0});
 q('d2',0,{simb:'',exp:'duvida',cab:-8,od:4});q('d2',.75,{exp:'normal',oe:4,ce:0,maoe:'solta'});
 q('d3',0,{olhx:-66,cab:-8,d:.3});q('d3',.28,{olhx:66,cab:8,d:.5});q('d3',.6,{olhx:-60,cab:-6,olhy:14,d:.5});q('d3',.9,{olhx:0,olhy:0,cab:0});
 q('e',0,{exp:'pensativo',od:-12,cd:-150,md:4,maod:'queixo',cab:-6,olhx:-12},-.1);q('e',.5,{cab:5,olhx:16});
 q('e2',0,{exp:'desconfiado',cab:-10,olhx:-20,giro:-1.5});q('e2',.5,{cab:-4,olhx:14});q('e2',.75,{exp:'surpreso',cab:3,olhx:0,giro:0,y:-10});q('e2',1.05,Object.assign({y:0,exp:'normal'},BAIXO));
 q('f',0,{exp:'feliz',cab:6,oe:16,ce:104,maoe:'aberta'},-.1);q('f',.32,{simb:'lampada',cab:-6,od:16,cd:104,maod:'aberta'});
 q('f2',0,{simb:'',exp:'normal',oe:4,ce:0,maoe:'solta',od:36,cd:168,maod:'aponta',cab:6,olhx:18,olhy:-6});q('f2',.45,{exp:'firme',cab:-6,olhx:-10});q('f2',.65,{cab:6});q('f2',.95,Object.assign({cab:0,olhx:0,olhy:0},BAIXO));
 q('g',0,{exp:'normal',cab:0,caby:4},-.1);q('g',.2,{simb:'cadeado',caby:0});
 q('g2',0,{simb:'',exp:'firme',olhx:-40,cab:-6,d:.3});q('g2',.36,{olhx:0,cab:0,d:.3});q('g2',.72,{olhx:40,cab:6,d:.3});
 q('g3',0,{olhx:0,cab:-6,od:8,cd:-196,maod:'aberta',d:.4});q('g3',.3,{cab:6,d:.3});q('g3',.5,{cab:-6,d:.3});q('g3',.7,{cab:5,d:.3});q('g3',1,Object.assign({cab:0,exp:'normal'},BAIXO));
 q('h',0,{exp:'feliz',cab:-5,oe:16,ce:104,maoe:'aberta'},-.1);q('h',.5,{exp:'estrela',cab:6,od:16,cd:104,maod:'aberta'});
 q('h2',0,{exp:'surpreso',oe:18,ce:126,od:18,cd:126,cab:-4,y:-12,salto:1});q('h2',.6,Object.assign({y:0,cab:4,exp:'feliz'},BAIXO));
 q('h3',0,{exp:'normal',cab:-8,olhx:-6,od:20,cd:134,maod:'aponta'},-.1);q('h3',.7,{cab:4,exp:'feliz'});q('h3',1,{simb:'coracao',cab:-5,caby:-4},.2);
 P.sort((a,b)=>a.t-b.t);const tr=P.filter(p=>p.exp||p.simb!==undefined).map(p=>p.t);
 for(let t=2.6;t<dur;t+=2.7+.8*Math.sin(t*7))if(tr.every(x=>Math.abs(x-t)>.35))pis.push(t);
 const volume=vol||Array.from({length:Math.ceil(dur*30)+2},(_,i)=>{const t=i/30;let v=0;for(const k in T){const[a,b]=T[k];if(t>a&&t<b)v=Math.min(1,(t-a)/.08,(b-t)/.1)*(.3+.7*Math.abs(Math.sin((t-a)*15.5+Math.sin(t*3)*.9)))}return v});
 return{T,dur,R:{pose:P,piscar:pis,acena:ac,volume}};
}
