import re,json,wave,unicodedata
from pocketsphinx import Decoder
T=dict(a1="oi eu sou a duda detetive de informações meu lema é quem duvida investiga",
a2="e eu sou o tagarela um robô papagaio de inteligência artificial você pergunta eu respondo sempre eu nunca fico sem resposta",
a3="nunca mesmo hmm isso me deixou curiosa olha o que aconteceu ontem com a lia",
a5="fácil foi o engenheiro carlos mendes em mil novecentos e noventa e oito no ônibus espacial discovery a missão durou onze dias",
a6="a lia copiou tudo no trabalho da escola dois dias depois a professora devolveu com um bilhete de onde veio essa informação")
X={'hmm':'HH M','discovery':'D IY S K AH V EH R IY','informações':'IY N F OW R M AH S OY S','soyuz':'S OY UW S','muitos':'M UW IY N T UW S','texto':'T EH S T UW','textos':'T EH S T UW S','ia':'IY AA','iá':'IY AA','aí':'AA IY','e':'IY','o':'UW','a':'AH','é':'EH','mais':'M AY S','não':'N AW N','viu':'V IY UW','vou':'V OW','eu':'EH UW','leu':'L EH UW','foi':'F OY','escreveu':'IY S K R EH V EH UW','torneio':'T OW R N EY UW'}
def g2p(w):
    if w in X:return X[w].split()
    s=w;o=[];i=0;V='aeiouáéíóúâêôãõ'
    vm=dict(a='AH',e='EH',i='IY',o='OW',u='UW',á='AA',é='EH',í='IY',ó='AO',ú='UW',â='AH',ê='EY',ô='OW',ã='AH',õ='OW')
    while i<len(s):
        r=s[i:];c=s[i];n=s[i+1] if i+1<len(s) else '';end=lambda k:i+k>=len(s) or (s[i+k:]=='s')
        if r.startswith('ção') : o+=['S','AW','N'];i+=3
        elif r.startswith('ão'):o+=['AW','N'];i+=2
        elif r.startswith('ch'):o+=['SH'];i+=2
        elif r.startswith('lh'):o+=['L','Y'];i+=2
        elif r.startswith('nh'):o+=['N','Y'];i+=2
        elif r.startswith('rr'):o+=['HH'];i+=2
        elif r.startswith('ss'):o+=['S'];i+=2
        elif c=='q':o+=['K'];i+=2 if n=='u' and (s[i+2:i+3] in 'eéêi') else 1
        elif r.startswith(('gue','gui')):o+=['G'];i+=2
        elif r.startswith('ei'):o+=['EY'];i+=2
        elif r.startswith('ou'):o+=['OW'];i+=2
        elif r.startswith('ai'):o+=['AY'];i+=2
        elif c in V:
            if c=='e' and end(1):o+=['IY']
            elif c=='o' and end(1):o+=['UW']
            elif c=='a':o+=['AH' if end(1) or n in 'nm' else 'AA']
            elif c in 'eé' and n in 'nm':o+=['EY']
            else:o+=[vm[c]]
            i+=1
        else:
            if c=='c':o+=['S' if n in 'eéêií' else 'K']
            elif c=='ç':o+=['S']
            elif c=='g':o+=['ZH' if n in 'eéêi' else 'G']
            elif c=='j':o+=['ZH']
            elif c=='t':o+=['CH' if n=='i' or r in('te','tes') else 'T']
            elif c=='d':o+=['JH' if n=='i' or r in('de','des') else 'D']
            elif c=='r':o+=['HH' if i==0 else 'R']
            elif c=='s':o+=['Z' if 0<i<len(s)-1 and s[i-1] in V and n in V else 'S']
            elif c=='z':o+=['S' if i==len(s)-1 else 'Z']
            elif c=='l':o+=['L' if n and n in V else 'W']
            elif c=='m':o+=['M' if n else 'N']
            elif c=='h':pass
            elif c=='x':o+=['SH']
            else:o+=[dict(b='B',p='P',f='F',v='V',n='N',k='K').get(c,'')]
            i+=1
    return [p for p in o if p]
nm=lambda w:unicodedata.normalize('NFD',w).encode('ascii','ignore').decode()+('_' if w!=unicodedata.normalize('NFD',w).encode('ascii','ignore').decode() else '')
out={}
for v,t in T.items():
    ws=t.split();open('x.dict','w').write('\n'.join(sorted({nm(w)+' '+' '.join(g2p(w)) for w in ws}))+'\n')
    pcm=wave.open(v+'.wav').readframes(10**9)
    d=Decoder(lm=None,dict='x.dict',beam=1e-100,wbeam=1e-80,pbeam=1e-100,bestpath=False,loglevel='FATAL')
    d.set_align_text(' '.join(nm(w) for w in ws));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    seg=[(s.word,s.start_frame/100,s.end_frame/100) for s in d.seg()] if d.hyp() else None
    if not seg:print(v,'FALHOU');continue
    d.set_alignment();d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    L=[(w.name,p.name,p.start/100,p.duration/100) for w in d.get_alignment() for p in w]
    out[v]=dict(seg=seg,f=L);print(v,' '.join(f'{a}@{b:.2f}' for a,b,c in seg))
json.dump(out,open('fones_abertura.json','w'))
