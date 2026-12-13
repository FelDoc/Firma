import sys
from PIL import Image
# python3 split.py file.png chunkheight -> file.N.png
f=sys.argv[1]; h=int(sys.argv[2]); im=Image.open(f); W,H=im.size
n=0
for y in range(0,H,h):
    c=im.crop((0,y,W,min(H,y+h)))
    if W<500: # phone: put strips side by side later
        pass
    c.save(f.replace('.png',f'.{n}.jpg'),quality=80); n+=1
print(n)
