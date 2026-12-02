"""Style-matched character design pack.

Follows the presentation discipline of the previous film repo
(mithu-pratham-ghonta-2d): dark header band + Bengali title, cream page,
palette chips with hex codes, height comparison in cm, face-detail inset,
notes bullets, footer 'code-built SVG, no generative or photo assets'.
Figures come from the current approved-direction rig
(scripts/rebuild_shape_profiles.py): geometric heads, separated limbs,
static outlines (no boil), one visible arm in side view.
"""
import sys,math
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from io import BytesIO
import cairosvg

sys.path.insert(0,'scripts')
import rebuild_shape_profiles as rig
import editorial_family_cast as art

OUT=Path('approvals/character_designs/style_matched');OUT.mkdir(parents=True,exist_ok=True)
FONT='assets/fonts/NotoSansBengali.ttf'
INK='#332f30';BAND='#2b1f22';CREAM='#f4efe6';CREAM2='#fbf7ee'
RED='#8e3b2f';GREY='#7d7568';META='#d9cfc4'
A=rig.make_assets()
ROLES={'mitu':('মিঠু','মেয়ে','১৫২ সেমি'),'amena':('আমেনা','মা','১৪৯ সেমি'),
       'anwar':('আনোয়ার','বাবা · দোকানি','১৬৬ সেমি'),'karim':('করিম','জামাই','১৬৮ সেমি')}

_bn_digits={'0':'০','1':'১','2':'২','3':'৩','4':'৪','5':'৫','6':'৬','7':'৭','8':'৮','9':'৯'}
def bn(s):return ''.join(_bn_digits.get(c,c) for c in str(s))
def B(sz,bold=False):
 f=ImageFont.truetype(FONT,sz)
 if bold:
  try:f.set_variation_by_name('Bold')
  except Exception:
   try:f.set_variation_by_axes([100,700])
   except Exception:pass
 return f
def L(sz):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',sz)

def wrap(d,txt,font,maxw):
 lines=[];cur=''
 for w in txt.split():
  t=(cur+' '+w).strip()
  if d.textlength(t,font=font)<=maxw:cur=t
  else:lines.append(cur);cur=w
 if cur:lines.append(cur)
 return lines

def chrome(d,title,meta,foot):
 d.rectangle((0,0,1920,64),fill=BAND)
 d.text((40,16),title,font=B(28,True),fill='#f4efe6')
 w=d.textlength(meta,font=L(15));d.text((1880-w,22),meta,font=L(15),fill=META)
 d.line((0,1044,1920,1044),fill=BAND,width=2)
 d.text((40,1052),foot,font=B(14),fill=GREY)

def dashed(d,x0,x1,y,col,dash=12,gap=9,w=2):
 x=x0
 while x<x1:
  d.line((x,y,min(x+dash,x1),y),fill=col,width=w);x+=dash+gap

def sprite_fig(img,n,v,s,fx,ground):
 sp=rig.sprite(A,n,v).resize((int(440*s),int(640*s)),Image.Resampling.LANCZOS)
 pos=(int(fx-220*s),int(ground-564*s))
 img.paste(sp,pos,sp)
 return pos,s

def cup_icon(d,x,y,s):
 d.rounded_rectangle((x-20*s,y-34*s,x+20*s,y+8*s),6*s,fill='#e6ad67',outline=INK,width=max(2,int(2.4*s)))
 d.ellipse((x-20*s,y-38*s,x+20*s,y-24*s),fill='#f2cf9a',outline=INK,width=max(2,int(2.2*s)))
 d.ellipse((x-14*s,y-36*s,x+14*s,y-26*s),fill='#8a5a3c')
 d.arc((x+14*s,y-30*s,x+42*s,y+2*s),270,90,fill=INK,width=max(2,int(2.4*s)))
 d.line([(x-6*s,y-24*s),(x-2*s,y-16*s),(x-5*s,y-8*s),(x-1*s,y-2*s)],fill='#8a5a3c',width=max(2,int(1.6*s)))

def render_face(n,view='front',h=300):
 if view=='front':frag=art.head(n,'neutral');vb='38 0 132 148'
 else:frag=rig.shape_head(n,'profile');vb='45 0 115 132'
 doc=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{int(1.6*h)}" height="{int(1.8*h)}">{art.svg_defs() if hasattr(art,"svg_defs") else ""}{frag}</svg>'
 im=Image.open(BytesIO(cairosvg.svg2png(bytestring=doc.encode()))).convert('RGBA')
 r=h/im.height
 return im.resize((int(im.width*r),h),Image.Resampling.LANCZOS)

# ---------------- CS01 cast lineup ----------------
def cs01():
 im=Image.new('RGB',(1920,1080),CREAM);d=ImageDraw.Draw(im)
 chrome(d,'চরিত্র পরিচিতি ও উচ্চতা তুলনা','Cast line-up · height comparison · key prop','মা আরেকটি চেয়ার — Character design pack · CS01 · code-built SVG, no generative or photo assets')
 base=880;ppc=4.0
 for cm in range(100,190,10):
  y=int(base-cm*ppc);dashed(d,150,1800,y,'#c9bfae')
  d.text((60,y-9),bn(cm)+' সেমি',font=B(15),fill=GREY)
 d.line((150,base,1800,base),fill=INK,width=3)
 x0s=[250,700,1150,1600]
 for n,x0 in zip(('mitu','amena','anwar','karim'),x0s):
  name,role,cmx=ROLES[n]
  cm={'mitu':152,'amena':149,'anwar':166,'karim':168}[n]
  s=cm*ppc/452.0
  sprite_fig(im,n,'profile',s,x0-80,base)
  sprite_fig(im,n,'back',s*.62,x0+115,base)
  d.text((x0-150,base+16),name,font=B(26,True),fill=INK)
  d.text((x0-150,base+52),role,font=B(16),fill=GREY)
  d.text((x0-150,base+78),bn(cm)+' সেমি',font=B(14),fill=GREY)
  dashed(d,x0-128,x0+235,base-int(452*s),'#b3a692',dash=8,gap=7,w=2)
 # key prop chip
 cup_icon(d,1810,880,1.15)
 d.text((1740,930),'ফাটা চায়ের কাপ',font=B(14),fill=INK)
 d.text((1740,954),'৯ সেমি · মূল প্রপ',font=B(12),fill=GREY)
 im.save(OUT/'CS01-cast-lineup.png')

# ---------------- CS02..05 turnarounds ----------------
NOTES={
 'mitu':['ডিম্বাকৃতি মাথা, বাঁকা চোখ + পাতা; পাশ-ভিউতেও একই জ্যামিতিক গড়ন',
         'কানে ছোট দুল, হাতে সোনালি বালা — খসড়া অ্যাক্সেসারি, চূড়ান্ত নয়',
         'মূল প্রপ: ফাটা চায়ের কাপ — ফাটল সব দৃশ্যে এক পাশে থাকবে',
         'পাশ-ভিউতে একটাই হাত দৃশ্যমান; পেছন-ভিউতে হাত শরীরের পাশে বাইরে'],
 'amena':['গোলোয়ার মাথা, শাড়ির আঁচল মাথায় — খসড়া, দৃশ্যভেদে নিয়ন্ত্রণ হবে',
          'নাকের নোলক, কানের দুল, হাতে বালা; খালি পায়ে পায়ের গয়না',
          'বয়স অনুযায়ী চোখের পাশে হালকা ভাঁজ-রেখা; ছেলেদের নেই',
          'ফোনে বাংলা বলা দৃশ্যে মুখ খোলা ভ্যারিয়েন্ট ব্যবহার হয়'],
 'anwar':['চওড়া সমতল মাথা, গোঁফ; দোকানি — দুপুর/সন্ধ্যায় দোকানের পোশাক',
          'ধূসর প্যান্ট, পায়ে স্যান্ডেল; পেছন-ভিউতে কাঁধ চওড়া দেখায়',
          'চকলেট রাখার পকেট সামনে-ভিউ রিগে যুক্ত হবে',
          'পাশ-ভিউতে একটাই হাত দৃশ্যমান; কোনো ফুটান্তে লাইন নেই'],
 'karim':['লম্বাটে মাথা, চশমা — কালি রেখা কান পর্যন্ত; ব্যক্তিত্ব: সংরক্ষিত',
          'ধূসর প্যান্ট; জামাই — রান্নাঘরের দৃশ্যে টেবিলের ওপাশে থাকে',
          'ভুরুর রেখা কম; পাশ-ভিউতে চশমার বৃত্ত পুরোটা দেখা যায়',
          'সব রেখা স্থির — no boil; আউটলাইন #332f30'],
}
PALETTE_EXTRA={'mitu':[('বালা · দুল','#c9a65d'),('পায়ের রং','#e5ddd5')],
 'amena':[('গয়না','#c9a65d'),('পায়ের গয়না','#c9a65d')],
 'anwar':[('প্যান্ট','#56636e'),('জুতা','#645349')],
 'karim':[('প্যান্ট','#747c79'),('চশমা','#332f30')]}
def cs_turn(n,idx):
 im=Image.new('RGB',(1920,1080),CREAM);d=ImageDraw.Draw(im)
 name,role,_=ROLES[n]
 ROLE_EN={'mitu':'daughter','amena':'mother','anwar':'father · shopkeeper','karim':'son-in-law'}[n]
 chrome(d,f'{name} — টার্নঅ্যারাউন্ড',f'{art.cast[n]["name"].title()} · {ROLE_EN} · big-head small-body · no boil',
        f'মা আরেকটি চেয়ার — Character design pack · CS{idx:02d} · code-built SVG, no generative or photo assets')
 base=930
 pos,s=sprite_fig(im,n,'profile',1.30,340,base)
 sprite_fig(im,n,'back',1.02,660,base)
 for lx,cap in ((340,'পাশ · Side'),(660,'পেছন · Back')):
  tw=d.textlength(cap.split(' ·')[0],font=B(20,True))
  d.text((lx-tw/2,base+22),cap.split(' ·')[0],font=B(20,True),fill=INK)
  lw=d.textlength(cap.split('· ')[1],font=L(13));d.text((lx-lw/2,base+54),cap.split('· ')[1],font=L(13),fill=GREY)
 d.text((120,180),'মাথা-উচ্চতা '+bn('২.২')+' · স্টাইলাইজড বড়-মাথা নির্দেশনা',font=B(15),fill=GREY)
 # face detail panel
 d.rounded_rectangle((950,100,1880,430),16,fill=CREAM2,outline='#ded3c0',width=2)
 d.text((980,122),'মুখের কাঠামো · face detail',font=B(20,True),fill=INK)
 ff=render_face(n,'front',230);sf=render_face(n,'profile',230)
 im.paste(ff,(1060,150),ff);im.paste(sf,(1460,150),sf)
 fw=ff.width;pw=sf.width
 d.text((1060+fw/2-26,388),'সামনে',font=B(16),fill=GREY)
 d.text((1460+pw/2-140,388),'পাশ — জ্যামিতিক গড়ন বজায়',font=B(16),fill=GREY)
 # palette panel
 d.rounded_rectangle((950,470,1880,720),16,fill=CREAM2,outline='#ded3c0',width=2)
 d.text((980,490),'রং · palette (outline #332f30, স্থির রেখা)',font=B(18,True),fill=INK)
 pal=[('ত্বক',art.cast[n]['skin']),('চুল',art.cast[n]['hair']),('পোশাক',art.cast[n]['clothes'])]+PALETTE_EXTRA[n]
 for i,(lab,hexv) in enumerate(pal):
  cx=990+(i%3)*300;cy=540+(i//3)*92
  d.rounded_rectangle((cx,cy,cx+84,cy+68),10,fill=hexv,outline=INK,width=2)
  d.text((cx+100,cy+8),lab,font=B(16),fill=INK)
  d.text((cx+100,cy+36),hexv,font=L(12),fill=GREY)
 # notes panel
 d.rounded_rectangle((950,750,1880,1015),16,fill=CREAM2,outline='#ded3c0',width=2)
 d.text((980,768),'নোট · notes',font=B(18,True),fill=RED)
 for i,line in enumerate(NOTES[n]):
  for j,l2 in enumerate(wrap(d,line,B(15),840)):
   d.text((1000+(0 if j==0 else 26),806+i*44+j*24),('• ' if j==0 else '')+l2,font=B(15),fill=INK)
  i+=0
 im.save(OUT/f'CS{idx:02d}-{n}-turnaround.png')

if __name__=='__main__':
 cs01()
 for k,(n) in enumerate(('mitu','amena','anwar','karim'),2):cs_turn(n,k)
 print('saved',sorted(p.name for p in OUT.glob('*.png')))
