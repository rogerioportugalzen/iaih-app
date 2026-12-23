/* tempos provisórios; com a voz real troca-se só FALAS e volume */
const FALAS=[[.95,1.35,'Oi!','feliz'],[1.7,2.95,'Eu sou o *Pixel*.'],[4.0,6.3,'Só que a IA às vezes *inventa*.'],[6.9,10.1,'E fala com tanta certeza que todo mundo *acredita*.']];
const DUR=11.6;
const volume=Array.from({length:Math.ceil(DUR*30)+2},(_,i)=>{const t=i/30;let v=0;FALAS.forEach(([a,b])=>{if(t>a&&t<b){const w=Math.min(1,(t-a)/.08,(b-t)/.1);v=w*(.35+.65*Math.abs(Math.sin((t-a)*15.5+Math.sin(t*3)*.9)))}});return v});
const R={volume,piscar:[3.3,5.3,8.1,10.6],acena:[{t:1.15,d:1.75,lado:'d'}],pose:[
{t:0,d:.01,y:760,exp:'feliz',cab:0},
{t:.2,d:.75,y:0,salto:1},
{t:.8,d:.4,od:34,cd:128,maod:'aberta',cab:-7,olhx:-8},
{t:1.75,d:.45,cab:6,olhx:6},{t:2.3,d:.45,cab:-5},
{t:2.95,d:.5,od:4,cd:0,maod:'solta',cab:0,olhx:0,exp:'normal'},
{t:3.45,d:.35,olhx:-62,cab:-4,caby:4},{t:3.8,d:.35,olhx:58,cab:5},
{t:4.15,d:.5,exp:'desconfiado',olhx:-14,cab:-8,od:-12,cd:-150,md:4,maod:'queixo',giro:-1.5},
{t:5.2,d:.5,cab:-10,olhx:-26,olhy:4},{t:6.0,d:.4,cab:-6,olhx:8},
{t:6.75,d:.5,exp:'normal',od:16,cd:104,maod:'aberta',oe:16,ce:104,maoe:'aberta',cab:5,olhx:0,olhy:-8,giro:1,md:0},
{t:7.55,d:.45,cab:-6,olhx:-12},{t:8.3,d:.45,cab:6,olhx:12},
{t:8.95,d:.5,exp:'surpreso',cab:0,olhx:0,olhy:0,oe:24,ce:126,od:24,cd:126},
{t:9.95,d:.55,oe:4,ce:0,maoe:'solta',od:-12,cd:-150,md:4,maod:'queixo',exp:'desconfiado',cab:-8,olhx:-10,giro:-1.5},
{t:10.75,d:.35,olhx:24,cab:-5}]};
