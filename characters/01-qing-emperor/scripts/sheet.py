import sys
from PIL import Image
d,o,h=sys.argv[1],sys.argv[2],int(sys.argv[3]); I=[Image.open(f'{d}/{v}.png').convert('RGB') for v in sys.argv[4:]]; I=[i.resize((i.width*h//i.height,h),Image.LANCZOS) for i in I]
s=Image.new('RGB',(sum(i.width for i in I),h)); x=0
for i in I: s.paste(i,(x,0)); x+=i.width
s.save(o)
