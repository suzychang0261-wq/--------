import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src='/home/user/--------/뽀샤/10_릴스_계절체중/이미지_v1/'
out='/home/user/--------/뽀샤/10_릴스_계절체중/캐러셀_v1/'
import os; os.makedirs(out,exist_ok=True)
W,H=1080,1350
FONT='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
BROWN=(84,62,48); CREAM=(250,244,234)
def f(s): return ImageFont.truetype(FONT,s)
def load(n): return Image.open(src+n).convert('RGB').resize((W,H),Image.LANCZOS)
def ctext(d,y,t,size,fill=BROWN,stroke=4,sc=(255,255,255)):
    ft=f(size); w=d.textlength(t,font=ft)
    d.text(((W-w)/2,y),t,font=ft,fill=fill,stroke_width=stroke,stroke_fill=sc)
files=['01_1월_832a8c19.png','02_4월_11c2cf24.png','03_7월_ac17e5bc.png','04_10월_167ee857.png','05_12월_36b0715c.png','06_체중계_228f7552.png']
lines=[(['1월, 올해의 나는 다르다'],'Jan: New year, new me'),
       (['4월, 벚꽃 피고 뱃살 지고'],'Apr: Blossoms up, belly down'),
       (['7월, 인생 리즈 갱신'],'Jul: Peak me'),
       (['10월, 천고마비 나만 빼고'],'Oct: Fall feast? Not me'),
       (['12월, 지퍼가 먼저 포기함'],'Dec: The zipper quit first'),
       (['1월 1일, 결국 작년의 나'],'Jan 1: Same old me')]
imgs=[load(x) for x in files]
for i,(im,(ko,en)) in enumerate(zip(imgs,lines)):
    y=440 if i<5 else 60
    k=ko[0]; fk=f(46); fe=f(28)
    tmp=ImageDraw.Draw(im); bw=max(tmp.textlength(k,font=fk),tmp.textlength(en,font=fe))+70
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
    od.rounded_rectangle(((W-bw)/2,y-18,(W+bw)/2,y+108),radius=28,fill=(250,244,234,200))
    c=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(c)
    ctext(d,y,k,46,stroke=0); ctext(d,y+60,en,28,stroke=0,fill=(120,95,78))
    c.save(out+f'{i+2:02d}.jpg',quality=93)
# cover
cov=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(cov)
ctext(d,70,'뽀샤의 1년',84,stroke=0)
ctext(d,175,'거울은 다 알고 있다',56,stroke=0)
ctext(d,250,'A year in the mirror',36,stroke=0,fill=(140,115,95))
pw,ph,gap=330,880,15; x0=(W-3*pw-2*gap)//2; top=340
for k,(idx,lab) in enumerate([(0,'1월'),(2,'7월'),(4,'12월')]):
    im=imgs[idx]; cx=W//2; crop=im.crop((cx-240,1350-int(480*ph/pw),cx+240,1350))
    cov.paste(crop.resize((pw,ph),Image.LANCZOS),(x0+k*(pw+gap),top))
    ft=f(44); w=d.textlength(lab,font=ft)
    d.text((x0+k*(pw+gap)+(pw-w)/2,top+ph-72),lab,font=ft,fill=(255,255,255),stroke_width=4,stroke_fill=BROWN)
cov.save(out+'01.jpg',quality=93)
# last
bg=imgs[0].filter(ImageFilter.GaussianBlur(14))
bg=Image.blend(bg,Image.new('RGB',(W,H),CREAM),0.45); d=ImageDraw.Draw(bg)
ctext(d,520,'지금 우리 뽀샤들은',70); ctext(d,610,'몇 월 체형이야?',70)
ctext(d,725,'Poshas, which month',40,stroke=3); ctext(d,775,'are you in right now?',40,stroke=3)
ctext(d,880,'댓글로 알려줘 / Tell us in the comments',34,stroke=3,fill=(140,115,95))
bg.save(out+'08.jpg',quality=93)
# overview
th=[Image.open(out+f'{i:02d}.jpg').resize((270,338)) for i in range(1,9)]
ov=Image.new('RGB',(270*4+50,338*2+30),'white')
for i,t in enumerate(th): ov.paste(t,(10+(i%4)*(270+10),10+(i//4)*(338+10)))
ov.save(out+'캐러셀_8장_한눈에.jpg',quality=90)
print('ok')
