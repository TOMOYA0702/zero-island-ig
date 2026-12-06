import sys, subprocess, urllib.parse, base64
HDR=base64.b64decode('AAIAAU0AJDcxOGJlODEzLWI1MjAtNDY1YS1hYmM5LWM4MzlkMTlhNjM1YQAA')[:7]
for line in sys.stdin:
    p=[x.strip() for x in line.split('|')]
    if len(p)<8: continue
    mid,h,w,uu,cs,ex,os_,tk=p
    tok=base64.b64encode(HDR+uu[:32].encode()).decode()+tk
    u=f"https://media.canva.com/v2/image-resize/format:PNG/height:{h}/quality:100/uri:ifs%3A%2F%2FM%2F{uu}/watermark:F/width:{w}?"+urllib.parse.urlencode({'csig':'A'*20+cs,'exp':ex,'osig':'A'*20+os_,'signer':'media-rpc','token':tok,'x-canva-quality':'screen_2x'})
    r=subprocess.run(['curl','-s','-o',f'/tmp/cv/{mid}.png','-w','%{http_code}',u],capture_output=True,text=True)
    print(mid,r.stdout)
