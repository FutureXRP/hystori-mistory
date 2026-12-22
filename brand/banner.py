import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import os
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","fonts")+os.sep
BOLD=FD+"playfair-display-latin-700-normal.woff"; ITAL=FD+"playfair-display-latin-400-italic.woff"
MONO=FD+"DejaVuSansMono.ttf"
CREAM=(232,221,196); RED=(196,58,46); DIM=(126,146,170); RING=(84,104,128)
SS=2
def tracked(d,text,font,track):
    return sum(d.textlength(c,font=font) for c in text)+track*(len(text)-1)
def draw_tracked(d,x,y,text,font,track,fill):
    for c in text:
        d.text((x,y),c,font=font,fill=fill,anchor="ls"); x+=d.textlength(c,font=font)+track
def make(W,H,boxw,out,q=None):
    w,h=W*SS,H*SS
    # background: radial navy gradient
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    r=np.sqrt(((xx-w/2)/(w*0.62))**2+((yy-h/2)/(h*0.85))**2).clip(0,1)
    c0=np.array([19,31,46],np.float32); c1=np.array([6,9,15],np.float32)
    bg=(c0[None,None]*(1-r[...,None]**1.4)+c1[None,None]*r[...,None]**1.4)
    bg+=np.random.default_rng(7).normal(0,1.6,(h,w,1))
    im=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert("RGBA")
    ov=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(ov)
    s=boxw/1546*SS; cx,cy=w/2,h/2
    # chart grid
    g=int(92*s)
    for x in np.arange(cx%g,w,g): d.line([(x,0),(x,h)],fill=(*RING,26),width=max(1,SS//2))
    for y in np.arange(cy%g,h,g): d.line([(0,y),(w,y)],fill=(*RING,26),width=max(1,SS//2))
    # rings echoing the logo, off both ends
    for ox in (-1,1):
        for rad,a in ((560,70),(700,38)):
            R=rad*s; x0=cx+ox*boxw*SS*0.62
            d.ellipse([x0-R,cy-R,x0+R,cy+R],outline=(*RING,a),width=max(2,int(2*s)))
    im=Image.alpha_composite(im,ov); d=ImageDraw.Draw(im)
    f=lambda p,z: ImageFont.truetype(p,max(4,int(round(z*s))))
    # top label
    fm=f(MONO,23); t="UNSOLVED  ·  CASE FILES"; tw=tracked(d,t,fm,7*s)
    draw_tracked(d,cx-tw/2,cy-150*s,t,fm,7*s,DIM)
    # wordmark: HYSTORI x MISTORY
    fb=f(BOLD,124); tr=7*s; a,b="HYSTORI","MISTORY"
    wa,wb=tracked(d,a,fb,tr),tracked(d,b,fb,tr); gap=150*s
    x=cx-(wa+gap+wb)/2; base=cy+22*s
    draw_tracked(d,x,base,a,fb,tr,CREAM); draw_tracked(d,x+wa+gap,base,b,fb,tr,CREAM)
    mx,my,k,t2=x+wa+gap/2,base-44*s,30*s,int(15*s)
    d.line([(mx-k,my-k),(mx+k,my+k)],fill=RED,width=t2); d.line([(mx-k,my+k),(mx+k,my-k)],fill=RED,width=t2)
    # rule + tagline
    d.line([(cx-70*s,cy+68*s),(cx+70*s,cy+68*s)],fill=RED,width=max(2,int(3*s)))
    fi=f(ITAL,42); t="History’s unsolved cases, one story at a time."
    d.text((cx,cy+128*s),t,font=fi,fill=CREAM,anchor="ms")
    fm2=f(MONO,21); t="NEW MYSTERIES EVERY WEEKDAY"; tw=tracked(d,t,fm2,8*s)
    draw_tracked(d,cx-tw/2,cy+188*s,t,fm2,8*s,DIM)
    im=im.convert("RGB").resize((W,H),Image.LANCZOS)
    im.save(out,quality=93) if out.endswith(".jpg") else im.save(out)
make(2560,1440,1460,"hystori-mistory-banner-youtube.jpg")
make(1500,500,1080,"hystori-mistory-banner-x.png")
make(1640,624,1020,"hystori-mistory-banner-facebook.png")
