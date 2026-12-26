import re
path="src/dev/anora/AnoraClient.java"
s=open(path).read()
def r(a,b):
 global s
 assert a in s, "NOT FOUND: "+a
 s=s.replace(a,b,1)
r('"TotemSwap"};','"TotemSwap","Health HUD"};')
r('"Тотем/сфера: F"};','"Тотем/сфера: F","HP и голод"};')
r('{{0,1,2,3,9,10}','{{0,1,2,3,9,10,14}')
m=re.search(r'static boolean\[\] active=\{[^}]+\}',s)
s=s[:m.end()-1]+',false'+s[m.end()-1:]
r('i<14','i<15')
r('j<14','j<15')
r('if(active[2]){','''if(active[14]){
 String h="HP "+(int)Math.ceil(mc.player.getHealth())+" / "+(int)mc.player.getMaxHealth()+"   Голод "+mc.player.getFoodData().getFoodLevel()+"   XP "+mc.player.experienceLevel;
 box(g,7,y,mc.font.width(h)+16,20,0xB00E121C);g.text(mc.font,h,15,y+6,second[theme]);y+=25;
 }
 if(active[2]){''')
menu='''int w(){return Math.min(400,width-16);}
 int ht(){return Math.min(230,height-16);}
 int x(){return (width-w())/2;}
 int y(){return (height-ht())/2;}
 int cw(){return (w()-124)/2;}
 int ch(){return 30;}
 int cx(int i){return x()+110+(i%2)*(cw()+8);}
 int cy(int i){return y()+40+(i/2)*36;}
 int count(){return tab==3?6:tabMap[tab].length;}
 void hit(int bx,int by,int bw,int bh,Runnable r){
  addWidget(Button.builder(Component.literal("Anora"),b->r.run()).bounds(bx,by,bw,bh).build());
 }
 @Override protected void init(){
  for(int i=0;i<4;i++){final int k=i;hit(x()+8,y()+62+i*26,88,22,()->{tab=k;rebuildWidgets();});}
  for(int i=0;i<count();i++){
   final int k=i;
   hit(cx(i),cy(i),cw(),ch(),()->{if(tab==3)theme=k;else toggle(tabMap[tab][k]);save();});
  }
  hit(x()+w()-28,y()+8,20,20,()->onClose());
 }
 @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
  int ax=x(),ay=y(),c=colors[theme],rgb=c&0xFFFFFF;
  box(g,ax-1,ay-1,w()+2,ht()+2,0x80C8E6FF);
  box(g,ax,ay,w(),ht(),0xE6182232);
  g.fill(ax+8,ay+1,ax+w()-8,ay+2,0x90FFFFFF);
  box(g,ax+4,ay+4,96,ht()-8,0x22FFFFFF);
  g.text(font,"ANORA",ax+14,ay+12,c);
  g.text(font,"0.6.8",ax+68,ay+12,0xFF8C98AD);
  box(g,ax+8,ay+28,88,26,0x25FFFFFF);
  box(g,ax+13,ay+33,16,16,0xFF000000|rgb);
  var pl=Minecraft.getInstance().player;
  String nick=pl==null?"Player":pl.getName().getString();
  if(nick.length()>9)nick=nick.substring(0,8)+"..";
  g.text(font,nick,ax+34,ay+37,0xFFFFFFFF);
  for(int i=0;i<4;i++){
   int ty=ay+62+i*26;
   if(tab==i){box(g,ax+8,ty,88,22,0x50000000|rgb);g.fill(ax+8,ty+5,ax+10,ty+17,c);}
   g.text(font,tabs[i],ax+18,ty+7,tab==i?0xFFFFFFFF:0xFFA9B4C8);
   g.text(font,""+(i==3?6:tabMap[i].length),ax+84,ty+7,0xFF7F8BA0);
  }
  g.text(font,"Главное  >  "+tabs[tab],ax+112,ay+14,0xFFF2F3FF);
  g.fill(ax+110,ay+32,ax+w()-10,ay+33,0x30FFFFFF);
  box(g,ax+w()-28,ay+8,20,20,0x30FFFFFF);g.text(font,"X",ax+w()-21,ay+14,0xFFFFFFFF);
  for(int i=0;i<count();i++){
   int px=cx(i),py=cy(i),n=tab==3?i:tabMap[tab][i];
   boolean on=tab==3?theme==i:active[n];
   boolean hov=mx>=px&&mx<px+cw()&&my>=py&&my<py+ch();
   box(g,px-1,py-1,cw()+2,ch()+2,on?(0xC0000000|rgb):0x30FFFFFF);
   box(g,px,py,cw(),ch(),on?0xF02C3A55:(hov?0xF0263248:0xF01D273A));
   g.text(font,tab==3?themes[i]:names[n],px+8,py+6,0xFFF2F3FF);
   g.text(font,tab==3?(on?"Выбрана":"Выбрать"):desc[n],px+8,py+18,0xFF8C98AD);
   if(tab==3)box(g,px+cw()-22,py+9,12,12,colors[i]);
   else{
    box(g,px+cw()-30,py+4,24,12,on?c:0xFF34415E);
    box(g,px+cw()-(on?16:28),py+6,8,8,0xFFFFFFFF);
   }
  }
  g.text(font,"Нажми на карточку: вкл / выкл",ax+112,ay+ht()-14,0xFF6F7B90);
 }
 '''
a=s.index('int w(){return Math.min(')
b=s.index('@Override public boolean mouseClicked(MouseButtonEvent e,boolean d){',a)
s=s[:a]+menu+s[b:]
if 'static final class C extends Screen' in s:
 s=s[:s.index('static final class C extends Screen')]+'}\n'
open(path,'w').write(s)
meta="classes/fabric.mod.json"
t=open(meta).read().replace('"0.6.7"','"0.6.8"')
open(meta,'w').write(t)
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
