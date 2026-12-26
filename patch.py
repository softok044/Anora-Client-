import zipfile,glob,zlib,struct,os
def png_read(d):
 pos=8;idat=b'';plte=b'';trns=b''
 while pos<len(d):
  n=struct.unpack('>I',d[pos:pos+4])[0];t=d[pos+4:pos+8];c=d[pos+8:pos+8+n];pos+=12+n
  if t==b'IHDR':w,h,bd,ct,_,_,il=struct.unpack('>IIBBBBB',c)
  elif t==b'PLTE':plte=c
  elif t==b'tRNS':trns=c
  elif t==b'IDAT':idat+=c
 assert il==0 and bd<=8, "PNG format"
 ch={0:1,2:3,3:1,4:2,6:4}[ct]
 stride=(w*ch*bd+7)//8;bpp=max(1,ch*bd//8)
 raw=zlib.decompress(idat);prev=bytearray(stride);p=0;px=[]
 for y in range(h):
  f=raw[p];line=bytearray(raw[p+1:p+1+stride]);p+=1+stride
  for i in range(stride):
   a=line[i-bpp] if i>=bpp else 0
   b=prev[i]
   c=prev[i-bpp] if i>=bpp else 0
   q=a+b-c
   paeth=a if abs(q-a)<=abs(q-b) and abs(q-a)<=abs(q-c) else (b if abs(q-b)<=abs(q-c) else c)
   line[i]=(line[i]+[0,a,b,(a+b)//2,paeth][f])&255
  prev=line
  for x in range(w):
   if bd==8:v=list(line[x*ch:x*ch+ch])
   else:v=[(line[x*bd//8]>>(8-bd-(x*bd)%8))&((1<<bd)-1)]
   if ct==3:
    k=v[0];rgba=list(plte[k*3:k*3+3])+[trns[k] if k<len(trns) else 255]
   elif ct==6:rgba=v
   elif ct==2:rgba=v+[255]
   else:
    g=v[0]*255//((1<<bd)-1)
    al=v[1] if ct==4 else (0 if trns and v[0]==struct.unpack('>H',trns)[0] else 255)
    rgba=[g,g,g,al]
   px.append(rgba)
 return w,h,px
def png_write(path,w,h,px):
 def chunk(t,c):return struct.pack('>I',len(c))+t+c+struct.pack('>I',zlib.crc32(t+c))
 raw=b''.join(b'\x00'+bytes(v for q in px[y*w:(y+1)*w] for v in q) for y in range(h))
 data=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b'')
 open(path,'wb').write(data)
def recolor(name,tint):
 entry="assets/minecraft/textures/item/"+name+".png"
 for jar in glob.glob("deps/**/*.jar",recursive=True):
  with zipfile.ZipFile(jar) as z:
   if entry not in z.namelist():continue
   w,h,px=png_read(z.read(entry))
  for q in px:
   if q[3]==0:continue
   r0,g0,b0=q[:3]
   if r0>b0+15 and g0>=b0:continue
   f=(r0*3+g0*6+b0)/2550
   q[:3]=[min(255,int(t*(0.45+1.1*f))) for t in tint]
  os.makedirs("classes/assets/minecraft/textures/item",exist_ok=True)
  png_write("classes/"+entry,w,h,px)
  print("OK",name)
  return
 raise SystemExit("NOT FOUND "+entry)
recolor("diamond_sword",(235,90,180))
recolor("netherite_sword",(170,80,255))
