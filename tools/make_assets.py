#!/usr/bin/env python3
"""Generate logo.svg, print.png and demo.gif with PIL (offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
A="#f472b6"; BG=(10,12,20); CARD=(22,26,40); TXT=(240,242,248); MUT=(160,168,190)
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
ACC=rgb(A)
def font(s,b=False):
 for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
  if os.path.exists(p): return ImageFont.truetype(p,s)
 return ImageFont.load_default()
def scene(t=0.0):
 im=Image.new("RGB",(1200,675),BG); d=ImageDraw.Draw(im,"RGBA")
 for x in range(0,1200,60): d.line([(x,0),(x,675)],fill=(255,255,255,10))
 for y in range(0,675,60): d.line([(0,y),(1200,y)],fill=(255,255,255,10))
 d.rounded_rectangle([48,44,1152,631],28,fill=CARD,outline=ACC+(120,),width=2)
 d.text((84,76),"ARA 2078",font=font(30,True),fill=ACC)
 d.text((84,118),"Fusion Energy Futures Notebook",font=font(42,True),fill=TXT)
 d.text((84,176),"127.0.0.1:20780  ·  EN / PT / ES  ·  local-first",font=font(24),fill=MUT)
 kind="tokamak"
 if kind=="lattice":
  for r in range(6):
   for c in range(10):
    x,y=140+c*96,300+r*48; on=((r*10+c)+int(t*10))%7<3
    if c<9: d.line([(x,y),(x+96,y)],fill=ACC+(70,),width=2)
    if r<5: d.line([(x,y),(x,y+48)],fill=ACC+(50,),width=2)
    d.ellipse([x-13,y-13,x+13,y+13],fill=ACC if on else (60,66,88),outline=TXT if on else MUT,width=2)
 elif kind=="tokamak":
  cx,cy=600,450
  for i,rad in enumerate([170,132,94,56]):
   d.ellipse([cx-rad*1.7,cy-rad,cx+rad*1.7,cy+rad],outline=ACC+(230-i*40,),width=10-i*2)
  a=t*6.283; x=cx+math.cos(a)*289; y=cy+math.sin(a)*170
  d.ellipse([x-18,y-18,x+18,y+18],fill=TXT,outline=ACC,width=4)
  d.ellipse([cx-34,cy-34,cx+34,cy+34],fill=ACC)
 else:
  x=600; d.line([(x,250),(x,610)],fill=ACC,width=10)
  for i in range(9): d.line([(x-70,280+i*40),(x+70,280+i*40)],fill=ACC+(80,),width=2)
  y=590-t*300; d.rounded_rectangle([x-72,y-34,x+72,y+34],16,fill=CARD,outline=TXT,width=3)
  d.ellipse([x-16,y-16,x+16,y+16],fill=ACC)
  d.ellipse([x-90,208,x+90,262],outline=ACC,width=5)
  d.text((x+110,225),"GEO 35,786 km",font=font(24,True),fill=TXT)
  d.text((x+110,575),"Earth",font=font(24,True),fill=MUT)
 return im
def main():
 os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
 scene(0.35).save(os.path.join(ROOT,"assets","print.png"))
 frames=[scene(i/14) for i in range(15)]
 frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=110,loop=0)
 logo=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240"><rect width="240" height="240" rx="42" fill="#0a0c14"/><circle cx="120" cy="120" r="78" fill="none" stroke="#f472b6" stroke-width="10"/><circle cx="120" cy="120" r="30" fill="#f472b6"/><text x="120" y="222" text-anchor="middle" font-family="sans-serif" font-size="24" fill="#f0f2f8">ARA 2078</text></svg>\n'''
 open(os.path.join(ROOT,"assets","logo.svg"),"w").write(logo)
if __name__=="__main__": main()
