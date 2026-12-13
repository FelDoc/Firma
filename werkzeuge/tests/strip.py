import sys
from PIL import Image
# phone screenshot -> columns side by side; python3 strip.py in.png colheight out.jpg
f,h,o=sys.argv[1],int(sys.argv[2]),sys.argv[3]; im=Image.open(f).convert('RGB'); W,H=im.size
cols=(H+h-1)//h; out=Image.new('RGB',(cols*(W+20),h),'white')
for i in range(cols):
    out.paste(im.crop((0,i*h,W,min(H,(i+1)*h))),(i*(W+20),0))
out.save(o,quality=80); print(cols)
