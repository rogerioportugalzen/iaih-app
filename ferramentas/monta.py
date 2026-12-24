import subprocess
R='/home/claude/sitev/app/'
s=subprocess.run(['git','-C',R,'show','origin/main:site/index.html'],capture_output=True,text=True).stdout
def t(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
nuv="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='360' height='84' viewBox='0 0 360 84'%3E%3Cg fill='%23FFF6E0'%3E%3Ccircle cx='0' cy='74' r='44'/%3E%3Ccircle cx='70' cy='66' r='50'/%3E%3Ccircle cx='150' cy='76' r='44'/%3E%3Ccircle cx='226' cy='62' r='54'/%3E%3Ccircle cx='304' cy='74' r='46'/%3E%3Ccircle cx='360' cy='74' r='44'/%3E%3C/g%3E%3C/svg%3E"
css='''<style>
/* personagens em cena, dezembro de 2026 */
.pers{position:absolute;pointer-events:none;height:auto;max-width:none}
.px{line-height:0}
@keyframes boia{50%{transform:translateY(-9px) rotate(1.2deg)}}
@keyframes boia2{50%{transform:translateY(-7px) rotate(-1.4deg)}}
.hero{background:#3a2394 url(a/trilha_pc_poster.jpg) center bottom/cover no-repeat}
.hero .mundo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center bottom}
.hero .nav{z-index:5}.hero .nav .in{max-width:1240px}
.hero:after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:84px;background:url("'''+nuv+'''") center bottom/360px 84px repeat-x;z-index:4}
.hero>.in{position:relative;z-index:3;max-width:1240px;grid-template-rows:none;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:12px;padding-top:120px;align-items:center}
.hero .txt{text-align:left;justify-items:start;margin:0 0 84px;max-width:620px}
.hero h1{font-size:clamp(34px,4vw,55px)}
.palco{position:relative;align-self:end;width:100%;max-width:740px;justify-self:end;aspect-ratio:1/.86;margin-right:-24px}
.palco .pers{bottom:-4%}
.palco .d{width:55%;left:-11%;bottom:2%;animation:boia 5.2s ease-in-out infinite}
.palco .t{width:51%;right:-8%;bottom:-8%;animation:boia2 4.6s ease-in-out infinite}
.palco .px{position:absolute;left:18%;width:67%;aspect-ratio:1120/1060;bottom:0;z-index:2;cursor:pointer;-webkit-tap-highlight-color:transparent}
.chat{padding-top:150px}.chat>.bq,.chat>.carimbo,.chat>.ex{z-index:1}.chat>.bq,.chat>.ex{position:relative}
.chat .pers{width:248px;right:0;top:-26px}
.apr .grade{margin-top:140px}
.apr .selo{position:relative}
.apr .selo .px{position:absolute;left:50%;bottom:calc(100% - 6px);width:158px;height:118px;transform:translateX(-50%);overflow:hidden;z-index:-1}
.apr{position:relative;z-index:0}
.como .trilha{margin-top:138px}
.passo .pers,.passo .px{position:absolute;z-index:-1;right:12px;top:-62px;width:168px}
.passo .px{top:-74px;height:160px;overflow:hidden}
.passo .t{top:-84px;width:158px}
.passo{z-index:1}.passo .card{position:relative}
.missao{overflow:hidden;padding-bottom:230px}
.missao .in>div:last-child{position:relative}
.missao .braco{top:calc(100% + 16px);left:128px;width:122px}
.pais .grade{position:relative;z-index:0}
.pais .grade .pers{width:300px;right:14px;top:-238px;z-index:-1}
.esc{overflow:hidden}.esc .in{grid-template-columns:1fr auto auto}
.esc .pers{position:static;width:250px;margin:-20px 0 -108px;align-self:end}
.qs{position:relative}
.faq .px{position:absolute;left:-8px;bottom:calc(100% - 5px);width:190px;height:152px;overflow:hidden}
.fim .par{position:relative;width:500px;max-width:86vw;height:372px;align-self:end}
.fim .par img{position:absolute;right:0;bottom:0;width:320px;max-width:62%;z-index:2}
.fim .par .px{position:absolute;left:0;bottom:-6px;width:310px;max-width:62%;aspect-ratio:1120/1060}
@media (max-width:860px){
 .hero{background-image:url(a/trilha_cel_poster.jpg)}
 .hero:before{background:linear-gradient(rgba(42,24,120,.5),rgba(58,35,148,.42) 60%,rgba(58,35,148,0) 78%);z-index:1}
 .hero>.in{grid-template-columns:minmax(0,1fr);padding-top:128px;padding-bottom:0;gap:6px}
 .hero .txt{text-align:center;justify-items:center;margin:0 auto}
 .palco{max-width:430px;justify-self:center;aspect-ratio:1/.8;margin:0}
 .palco .d{left:-9%;width:54%}.palco .t{right:-9%;width:52%}.palco .px{left:20%;width:62%}
 .prob{padding-top:64px}
 .chat{padding-top:128px;margin-top:20px}.chat .pers{width:210px;top:-22px}
 .apr .grade{row-gap:132px}
 .como .trilha{gap:104px}
 .missao .braco{left:50%;margin-left:-50px;width:110px}
 .missao{padding-bottom:230px!important}
 .pais .grade{margin-top:200px}.pais .grade .pers{width:240px;top:-190px;right:50%;margin-right:-120px}
 .esc .in{grid-template-columns:1fr;justify-items:start}.esc .pers{justify-self:center;order:3;width:240px;margin:14px 0 -132px}
 .faq h2{margin-bottom:26px}.faq .px{position:relative;left:auto;bottom:auto;margin:0 auto -20px}
 .fim .par{justify-self:center;height:auto;aspect-ratio:500/360}
}
@media (prefers-reduced-motion:reduce){.hero .mundo{display:none}.palco .pers{animation:none}}
</style>
</head>'''
t('</head>',css)
t('<section class="hero">','<section class="hero">\n    <video class="mundo" autoplay muted loop playsinline aria-hidden="true" tabindex="-1"></video>')
t('<img class="duo" src="a/duda_tag.webp" alt="Duda, a coruja detetive, e Tagarela, o papagaio robô">','''<div class="palco">
      <img class="pers d" src="a/duda_oi.webp" width="640" height="571" alt="Duda, a coruja detetive, acenando">
      <img class="pers t" src="a/tag_oi.webp" width="640" height="743" alt="Tagarela, o papagaio robô, acenando">
      <div class="px" id="pixel-vivo"></div>
    </div>''')
t('<span class="cap ex">Exemplo da missão 1</span>','<img class="pers" src="a/duda_desconfiada.webp" width="560" height="521" loading="lazy" alt="Duda desconfiada da resposta">\n      <span class="cap ex">Exemplo da missão 1</span>')
for n,cor,q in((1,'background:var(--sun)','{"simb":"engrenagem","cab":-4}'),(2,'background:var(--pink);color:#fff','{"exp":"desconfiado","cab":-9,"olhx":-14}'),(3,'background:var(--lime)','{"simb":"lampada","cab":5}'),(4,'background:var(--sky)','{"simb":"cadeado","cab":-3}')):
    a=f'<div class="ic" style="{cor}">{n}</div>';t(a,f"<div class=\"px\" data-cabeca data-px='{q}'></div>"+a)
t('<div class="passo"><div class="n">1</div>','<div class="passo"><img class="pers" src="a/duda_curiosa.webp" width="560" height="516" loading="lazy" alt=""><div class="n">1</div>')
t('<div class="passo"><div class="n">2</div>','''<div class="passo"><div class="px" id="pixel-cores" data-px='{"exp":"feliz","cab":6}'></div><div class="n">2</div>''')
t('<div class="passo"><div class="n">3</div>','<div class="passo"><img class="pers t" src="a/tag_festa.webp" width="640" height="782" loading="lazy" alt=""><div class="n">3</div>')
t('data-ev="cta_missao" style="background:#fff">Quero testar com meu filho →</a>','data-ev="cta_missao" style="background:#fff">Quero testar com meu filho →</a>\n      <img class="pers braco" src="a/braco.webp" width="402" height="1085" loading="lazy" alt="">')
t('<h2 style="margin-top:10px">Feito para a criança jogar e para você acompanhar.</h2>\n    <div class="grade">','<h2 style="margin-top:10px">Feito para a criança jogar e para você acompanhar.</h2>\n    <div class="grade"><img class="pers" src="a/duda_feliz.webp" width="560" height="482" loading="lazy" alt="Duda contente">')
t('<a class="btn lime" id="wa"','<img class="pers" src="a/tag_espanto.webp" width="560" height="589" loading="lazy" alt="Tagarela surpreso">\n    <a class="btn lime" id="wa"')
t('<div class="qs">','''<div class="qs"><div class="px" data-px='{"exp":"duvida","cab":-6,"oe":22,"ce":128,"maoe":"aponta"}'></div>''')
t('<img src="a/duda_acena.webp" alt="Duda acenando">','''<div class="par"><div class="px" data-px='{"simb":"coracao","cab":-5,"oe":18,"ce":124,"maoe":"aberta"}'></div><img src="a/duda_acena.webp" loading="lazy" alt="Duda acenando ao lado do Pixel"></div>''')
js='''<script src="a/pixel.js?v=3"></script>
<script>
/* personagens: o Pixel do topo é vivo; os outros são poses paradas */
(function(){if(!window.Pixel)return;
var v=document.querySelector('.mundo');if(v&&!matchMedia('(prefers-reduced-motion: reduce)').matches){var c=matchMedia('(max-width:860px)').matches?'cel':'pc';v.poster='a/trilha_'+c+'_poster.jpg';v.src='a/trilha_'+c+'.mp4';var pl=v.play();pl&&pl.catch(function(){})}
document.querySelectorAll('[data-px]').forEach(function(e){var p=Pixel.criar(e,{solto:!e.hasAttribute('data-cabeca')&&e.id!=='pixel-cores',janela:e.hasAttribute('data-cabeca')?'60 90 880 657':undefined});p.pose(JSON.parse(e.dataset.px));e._px=p});
var h=document.getElementById('pixel-vivo'),p=Pixel.criar(h,{solto:true});h.firstElementChild.setAttribute('aria-label','Pixel, o robô do Iaih, acenando');p.vivo();setTimeout(p.acenar,700);h.addEventListener('click',p.acenar);
if(window.IntersectionObserver)new IntersectionObserver(function(l){l[0].isIntersecting?p.vivo():p.parar();if(v&&v.src){if(l[0].isIntersecting){var q=v.play();q&&q.catch(function(){})}else v.pause()}}).observe(h);
var k=document.getElementById('pixel-cores'),cs=['#FF8A3D','#69C2EE','#FF7AC8','#B8F23A','#FFD23F'],i=0;
if(k&&!matchMedia('(prefers-reduced-motion: reduce)').matches)setInterval(function(){if(!document.hidden)k.firstElementChild.style.setProperty('--px-destaque',cs[i=(i+1)%cs.length])},1600);
})();
</script>
'''
i=s.rindex('</html>');s=s[:i]+js+s[i:]
s=s.replace('whatsapp:""','whatsapp:"5521975079812"',1)
open(R+'site/index.html','w').write(s)
# pixel: no celular, sem cursor, o olhar passeia sozinho
j=open('/home/claude/pixel/pixel.js').read()
a="const mover = ev => {";assert j.count(a)==1
j=j.replace(a,"let toque = -9; const mover = ev => { toque = performance.now() / 1000;")
a="est.x += (alvoOlhar.x - est.x) * .09;";assert j.count(a)==1
j=j.replace(a,"if (t - toque > 4) { alvoOlhar.x = Math.sin(t * .55) * Math.sin(t * .23) * .9; alvoOlhar.y = Math.sin(t * .41) * .35; } "+a)
j=j.replace('Pixel vivo v0.2','Pixel vivo v0.3').replace("versao: '0.2'","versao: '0.3'")
open(R+'site/a/pixel.js','w').write(j)
