"""Foglio di controllo: python3 tools/sheet.py OUT.jpg img1 img2 ... (altezza 600 px ciascuna)"""
import sys
from PIL import Image
ims=[Image.open(f).convert("RGB") for f in sys.argv[2:]]
H=600; rs=[i.resize((i.width*H//i.height,H)) for i in ims]
W=sum(r.width for r in rs)+10*(len(rs)+1); c=Image.new("RGB",(W,H+20),(120,120,120)); x=10
for r in rs: c.paste(r,(x,10)); x+=r.width+10
c.save(sys.argv[1],quality=85)
