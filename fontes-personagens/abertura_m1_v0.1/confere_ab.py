import cv2,numpy as np,json,sys,subprocess
import cenas_abertura as c
for v in c.C:
    k=cv2.VideoCapture(f'out/{v}.mp4');fr=[]
    while 1:
        ok,f=k.read()
        if not ok:break
        fr.append(cv2.resize(f,(270,480)))
    t0,fim=c.tempos(v);d=[np.abs(a.astype(int)-b).mean() for a,b in zip(fr,fr[1:])]
    ini=int((t0 if not c.C[v]['pan'] else .8)*25);z=np.array(d[ini:]);pk=np.argsort(z)[-3:]
    par=max((sum(1 for _ in g) for q,g in __import__('itertools').groupby(z<.02) if q),default=0)
    # bico: abertura da boca x volume do som
    a=c.TR[v][0][:,0];e=c.TR[v][1];n=min(len(a),len(e));cor=np.corrcoef(a[:n],e[:n])[0,1]
    # último quadro: olhos e boca
    s=fim-t0-.04;boca=c.at(c.TR[v][0],s,np.array((0,1,0)))[0]
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'out/{v}.mp4']))
    print(f"{v:4} {len(fr)}q {dur:.2f}s salto máx {z.max():.2f} em {[(round((ini+i+1)/25,2)) for i in pk]} mediana {np.median(z):.2f} parado {par}q boca/som {cor:.2f} fim: boca {boca:.2f} expr {c.C[v]['ex'][-1][1]} piscando {max(0,c.blk(s,c.C[v]['B'])):.1f}")
    cv2.imwrite(f'g_{v}.png',np.hstack([cv2.resize(fr[int(i)],(180,320)) for i in np.linspace(0,len(fr)-1,14)]))
