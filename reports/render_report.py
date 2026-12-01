"""Render the local Markdown report and make a labeled screenshot overview."""
from pathlib import Path
from shutil import copyfile
from markdown_it import MarkdownIt
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
copyfile(ROOT / 'screenshots' / 'lab02_main.png', ROOT / 'screenshots' / 'lab02_avatar_moi.png')
source = (ROOT / 'BAO_CAO_9_LAB.md').read_text(encoding='utf-8')
body = MarkdownIt().render(source)
html = '''<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Báo cáo 9 lab Flutter</title><style>
*{box-sizing:border-box}body{margin:0;background:#eef2f6;color:#172331;font:16px/1.7 Arial,sans-serif}
main{max-width:1080px;margin:32px auto;padding:40px 56px;background:white;border-radius:16px}
h1{font-size:32px;line-height:1.25}h2{clear:both;margin-top:48px;padding-top:24px;border-top:2px solid #dce5ef;color:#164e83}
p{margin:16px 0}p:has(>img){display:inline-block;vertical-align:top;width:min(100%,290px);margin:16px 18px 16px 0}
img{display:block;width:100%;height:auto;border:1px solid #dce5ef;border-radius:8px}
pre{overflow:auto;padding:16px;background:#f2f5f8;border-radius:8px}code{font-size:14px}a{color:#1559a1}
@media(max-width:700px){main{padding:24px;margin:0;border-radius:0}h1{font-size:26px}}
@media print{body{background:white}main{padding:0;margin:0;max-width:none}h2{break-after:avoid}p:has(>img){break-inside:avoid;width:30%}}
</style></head><body><main>'''+body+'</main></body></html>'
(ROOT / 'BAO_CAO_9_LAB.html').write_text(html, encoding='utf-8')

names = ['I Am Rich','MiCard','Dice App','Magic 8 Ball','Xylophone','Quizzler','Destini','BMI Calculator','Clima']
font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 21)
title_font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 30)
overview = Image.new('RGB', (750, 1650), '#edf2f7')
draw = ImageDraw.Draw(overview)
draw.text((24, 18), 'GIAO DIỆN 9 LAB FLUTTER', font=title_font, fill='#172331')
for i, name in enumerate(names):
    x = 20+(i%3)*245
    y = 76+(i//3)*520
    draw.text((x, y), f'{i+1}. {name}', font=font, fill='#164e83')
    shot = Image.open(ROOT / 'screenshots' / f'lab{i+1:02d}_main.png').convert('RGB')
    shot = shot.resize((220, 477), Image.Resampling.LANCZOS)
    overview.paste(shot, (x, y+30))
overview.save(ROOT / 'screenshots' / 'tong_quan_9_lab.jpg', quality=92)
print('Rendered HTML report and 9-lab overview.')
