import subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R="/home/user/business-grower/nord-roof/"; F="/usr/share/fonts/opentype/inter/"
f=lambda n,s: ImageFont.truetype(F+n,s)
W,H=1080,1920; RED=(237,28,36); FPS=30
logo=Image.open(R+"logo.png").convert("RGBA")
def lg(w): return logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS)
# clean photo regions of real job photos (no text)
shots=[("ads/reclama-ad6-hale-4x5.jpg",(300,440,1028,1350),"Acoperiș din tablă la o hală"),
       ("ads/reclama-ad3-infiltratii-9x16.jpg",(110,642,972,1720),"Lucrare la îmbinarea acoperișului"),
       ("ads/reclama-ad2-jgheaburi-9x16.jpg",(62,660,1022,1860),"Jgheab, burlan și sofit"),
       ("ads/reclama-ad1-iarna-9x16.jpg",(150,642,1000,1704),"Streașină din lemn la o casă")]
SEG=4.5; END=3.5
out=sys.argv[1]
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-shortest","-c:v","libx264","-pix_fmt","yuv420p","-preset","medium","-crf","20",
  "-c:a","aac","-b:a","96k","-r",str(FPS),"-movflags","+faststart",out],stdin=subprocess.PIPE)
TOP,BOT=300,230
for i,(src,box,cap) in enumerate(shots,1):
    ph=Image.open(R+src).convert("RGB").crop(box)
    pw=W; phh=int(ph.height*W/ph.width)
    base=ph.resize((pw,phh),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))
    bg=ph.resize((int(ph.width*H/ph.height)+1,H)); bx=(bg.width-W)//2
    bg=bg.crop((bx,0,bx+W,H)).filter(ImageFilter.GaussianBlur(45)); bg=Image.eval(bg,lambda v:int(v*0.55))
    n=int(SEG*FPS)
    for k in range(n):
        z=1+0.06*k/n
        zw,zh=int(pw*z),int(phh*z); zi=base.resize((zw,zh),Image.BILINEAR)
        avail=H-TOP-BOT; cx,cy=(zw-W)//2,max(0,(zh-avail)//2)
        crop=zi.crop((cx,cy,cx+W,cy+min(zh,avail)))
        fr=bg.copy(); fr.paste(crop,(0,TOP+(avail-crop.height)//2))
        d=ImageDraw.Draw(fr)
        d.rectangle((0,0,W,TOP),fill=RED)
        d.text((66,70),f"{i} / {len(shots)}",font=f("Inter-Bold.otf",40),fill=(255,220,215))
        d.text((66,128),cap,font=f("InterDisplay-Bold.otf",64),fill="white")
        d.rectangle((0,H-BOT,W,H),fill=RED)
        l=lg(520); fr.paste(l,((W-520)//2,H-BOT+(BOT-l.height)//2),l)
        p.stdin.write(fr.tobytes())
end=Image.new("RGB",(W,H),RED); d=ImageDraw.Draw(end)
l=lg(640); end.paste(l,((W-640)//2,560),l)
d.text((W//2,860),"Cereți o ofertă gratuită",font=f("InterDisplay-Bold.otf",84),fill="white",anchor="mm")
d.text((W//2,980),"Scrieți-ne un mesaj pe pagină",font=f("Inter-SemiBold.otf",52),fill=(255,225,200),anchor="mm")
d.text((W//2,1080),"București și Ilfov",font=f("Inter-Medium.otf",44),fill=(255,225,200),anchor="mm")
for k in range(int(END*FPS)): p.stdin.write(end.tobytes())
p.stdin.close(); p.wait()
