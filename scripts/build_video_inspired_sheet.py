"""Assemble a self-contained review from independently generated character concepts.
Source PNGs are separate image generations, not animation rigs. Amena: crop the
central figure because the image model unexpectedly returned three figures.
"""
from pathlib import Path
from PIL import Image
import base64, io
p=Path('approvals/character_designs')
# Bounds selected to preserve full figures; central Amena is one of three generated.
items=[('Mitu','মিতু','চিন্তাশীল মেয়ে', (480,0,940,768)),('Amena','আমেনা','স্নেহময়ী মা', (525,0,890,768)),('Anwar','আনোয়ার','মিতুর বাবা · স্মৃতির দৃশ্য', (465,0,940,768)),('Karim','করিম','স্টেশনারি দোকানদার', (400,0,955,768))]
cards=[]
for key,bn,desc,box in items:
    im=Image.open(p/f'video_inspired_{key.lower()}.png').convert('RGB').crop(box)
    buf=io.BytesIO(); im.save(buf,format='JPEG',quality=88,optimize=True)
    url='data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()
    cards.append(f'''<article><div class="art"><img src="{url}" alt="{bn}—সম্পূর্ণ চরিত্রের স্ট্যাটিক ডিজাইন"></div><div class="caption"><span>{key.upper()}</span><h2>{bn}</h2><p>{desc}</p></div></article>''')
html='''<!doctype html><html lang="bn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ভিডিও-অনুপ্রাণিত চরিত্র ডিজাইন</title><style>
*{box-sizing:border-box}body{margin:0;background:#f1ebdf;color:#293733;font-family:system-ui,Arial,sans-serif}.wrap{max-width:1380px;margin:auto;padding:42px 36px 56px}.eyebrow{font-size:12px;font-weight:700;letter-spacing:.17em;color:#a05237}.top{display:flex;align-items:end;justify-content:space-between;gap:24px}h1{font-size:clamp(30px,4vw,52px);margin:12px 0}header p{color:#61716a;line-height:1.7;max-width:900px;margin:0 0 26px}.badge{background:#dfe9df;border-radius:30px;padding:10px 16px;white-space:nowrap;color:#4a6457;font-size:13px}.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}article{background:#fffaf0;border:1px solid #e2d8c6;border-radius:18px;overflow:hidden}.art{height:480px;background:#f8f1dc;display:flex;align-items:center;justify-content:center;overflow:hidden}.art img{height:100%;width:100%;object-fit:contain}.caption{padding:18px 20px 22px}.caption span{font-size:11px;letter-spacing:.14em;color:#a85b3e;font-weight:bold}h2{margin:5px 0;font-size:25px}article p{margin:0;color:#738078;font-size:14px}.note{margin-top:22px;border-left:4px solid #a65a40;background:#faf5eb;padding:17px 20px;color:#5a665f;line-height:1.7}.note strong{color:#384b42}@media(max-width:950px){.grid{grid-template-columns:repeat(2,1fr)}.art{height:420px}}@media(max-width:520px){.wrap{padding:25px 16px}.top{display:block}.badge{display:inline-block;margin-bottom:16px}.grid{grid-template-columns:1fr}.art{height:460px}}
</style></head><body><main class="wrap"><header><div class="eyebrow">MAA · CHARACTER DESIGN STUDY</div><div class="top"><h1>নতুন চরিত্রের খসড়া</h1><span class="badge">অনুমোদন বাকি · Static concept</span></div><p>আপনার দেওয়া ভিডিওর শুরুর অংশে দেখা গাঢ় আউটলাইন, সরল মুখ এবং স্পষ্ট ভ্রু ও অভিব্যক্তি থেকে অনুপ্রাণিত চারটি নতুন চরিত্র-ধারণা। চরিত্রগুলো আলাদা করে তৈরি; কোনো দৃশ্য বা চরিত্র হুবহু অনুলিপি নয়।</p></header><section class="grid">'''+''.join(cards)+'''</section><aside class="note"><strong>পর্যালোচনার জন্য:</strong> এগুলো AI-নির্মিত স্থির কনসেপ্ট, অ্যানিমেশন রিগ নয়। অভিব্যক্তি, অন্যান্য চরিত্র, পোশাকের ধারাবাহিকতা এবং সব ভিউ এখনও সম্পূর্ণ নয়। আনোয়ারকে বর্তমান সময়ের জীবিত চরিত্র হিসেবে দেখানো হবে না; তিনি স্মৃতির দৃশ্যে থাকবেন। চূড়ান্ত নকশা আপনার অনুমোদনের পর তৈরি হবে।</aside></main></body></html>'''
Path('approvals/video_inspired_cast_review.html').write_text(html,encoding='utf-8')
print('wrote review:',len(html),'bytes')
