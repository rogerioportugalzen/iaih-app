import sys,subprocess,os,json
from playwright.sync_api import sync_playwright
PG=sys.argv.pop(1);fmt=sys.argv[1];W,H=(1920,1080) if fmt=='16x9' else (1080,1920);foto=sys.argv[2:]
D=json.load(open('v1/tempos.json')) if os.path.exists('v1/tempos.json') else {'T':None,'vol':None}
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--allow-file-access-from-files']);p=b.new_page(viewport={'width':W,'height':H});p.on('pageerror',lambda e:print('ERRO',e))
    p.goto('file:///home/claude/pixel/v1/'+PG+'.html');dur=(p.evaluate('document.fonts.load("90px Chewy").then(()=>1)'),p.wait_for_load_state('networkidle'),p.evaluate('D=>inicia'+('(D)' if PG!='loop' else '(D.T,D.vol)'),D))[2];print('duracao',round(dur,1))
    if foto:
        T=p.evaluate('M.T')
        for i,f in enumerate(foto):
            k,u=f.split(':');t=float(u) if k=='t' else T[k][0]+(T[k][1]-T[k][0])*float(u);p.evaluate('t=>desenha(t)',t);p.screenshot(path=f'v1/b/{fmt}_{i:02d}.jpg',type='jpeg',quality=85)
    else:
        tmp=f'v1/tmp_{PG}_{fmt}.mp4';au=['-i',('v1/mix.wav' if PG=='app' else 'v1/voz.wav')] if PG!='loop' else []
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-']+au+['-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p']+(['-c:a','aac','-b:a','192k','-af','apad','-shortest'] if au else [])+['-movflags','+faststart',tmp],stdin=subprocess.PIPE)
        for i in range(round(dur*30)): p.evaluate('t=>desenha(t)',i/30);ff.stdin.write(p.screenshot(type='jpeg',quality=93))
        ff.stdin.close()
        if ff.wait()==0: os.rename(tmp,f'v1/{PG}_{fmt}.mp4');print('ok')
