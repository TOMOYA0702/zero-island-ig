# 使い方: put.py MMDD misaki_id anat_id
import sys, numpy as np
from PIL import Image
from collections import deque
k, mi, an = sys.argv[1:4]
import pathlib; D=str(pathlib.Path(__file__).resolve().parents[2]/'assets'/'ig')+'/'
im=Image.open(f'/tmp/cv/{mi}.png').convert('RGBA');a=np.array(im);h,w=a.shape[:2]
white=a[:,:,:3].min(axis=2)>232;seen=np.zeros((h,w),bool)
q=deque([(0,x) for x in range(0,w,20)]+[(y,0) for y in range(0,h,20)]+[(y,w-1) for y in range(0,h,20)]+[(h-1,x) for x in range(0,w,20)])
while q:
  y,x=q.popleft()
  if y<0 or x<0 or y>=h or x>=w or seen[y,x] or not white[y,x]: continue
  seen[y,x]=True;q.extend([(y+1,x),(y-1,x),(y,x+1),(y,x-1)])
a[seen,3]=0
Image.fromarray(a).resize((w*3//4,h*3//4)).save(D+f'{k}_m.png',optimize=True)
n=Image.open(f'/tmp/cv/{an}.png').convert('RGB');n.thumbnail((900,1200));n.save(D+f'{k}_n.png',optimize=True)
print(k,'ok')
