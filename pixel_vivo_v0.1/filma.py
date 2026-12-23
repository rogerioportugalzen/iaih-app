import sys,subprocess,os
from playwright.sync_api import sync_playwright
fmt=sys.argv[1];W,H=(1920,1080) if fmt=='16x9' else (1080,1920)
ts=[float(x) for x in sys.argv[2:]]
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--allow-file-access-from-files']);p=b.new_page(viewport={'width':W,'height':H});p.on('pageerror',lambda e:print('ERRO',e))
    p.goto('file:///home/claude/pixel/cena.html');p.wait_for_function('window.pronto');p.wait_for_timeout(300)
    if ts:
        for t in ts: p.evaluate('t=>desenha(t)',t);p.screenshot(path=f'q_{fmt}_{t}.jpg',type='jpeg',quality=88)
    else:
        n=int(p.evaluate('DUR')*30);tmp=f'tmp_{fmt}.mp4'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
        for i in range(n): p.evaluate('t=>desenha(t)',i/30);ff.stdin.write(p.screenshot(type='jpeg',quality=92))
        ff.stdin.close()
        if ff.wait()==0: os.rename(tmp,f'teste_{fmt}.mp4');print('ok',n)
