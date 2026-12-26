import re,zipfile,glob,zlib,struct,os,json,subprocess
path="src/dev/anora/AnoraClient.java"
s=open(path).read()
def r(a,b):
 global s
 assert a in s, "NOT FOUND: "+a
 s=s.replace(a,b,1)
r('"TotemSwap"};','"TotemSwap","Health HUD","Индикация"};')
r('"Тотем/сфера: F"};','"Тотем/сфера: F","HP и голод","Мечи и тотемы"};')
r('{{0,1,2,3,9,10}','{{0,1,2,3,9,10,14}')
r('{4,5,6,7,11,12}','{4,5,6,7,11,12,15}')
m=re.search(r'static boolean\[\] active=\{[^}]+\}',s)
s=s[:m.end()-1]+',false,false'+s[m.end()-1:]
r('i<14','i<16')
r('j<14','j<16')
r('if(active[2]){','''if(active[14]){
 String h="HP "+(int)Math.ceil(mc.player.getHealth())+" / "+(int)mc.player.getMaxHealth()+"   Голод "+mc.player.getFoodData().getFoodLevel()+"   XP "+mc.player.experienceLevel;
 box(g,7,y,mc.font.width(h)+16,20,0xB00E121C);g.text(mc.font,h,15,y+6,second[theme]);y+=25;
 }
 if(active[2]){''')
lm=re.search(r'([^\n;{}]*new M\(\)[^\n;{}]*)',s)
assert lm, "new M() not found"
oe=lm.group(1).strip()
if oe.startswith('if('):
 d=0
 for idx,ch in enumerate(oe):
  if ch=='(':d+=1
  elif ch==')':
   d-=1
   if d==0:oe=oe[idx+1:].strip();break
open_body=re.sub(r'\bmc\b','Minecraft.getInstance()',oe.replace('new M()','sc')).rstrip(';')
print("OPEN_BODY:",open_body)
cp=os.pathsep.join(glob.glob("deps/**/*.jar",recursive=True))
for cls,need in [
 ("net.minecraft.client.Minecraft",["gameDirectory","options","getResourcePackRepository","reloadResourcePacks"]),
 ("net.minecraft.server.packs.repository.PackRepository",["reload","getSelectedIds","setSelected"]),
 ("net.minecraft.client.Options",["resourcePacks","save"]),
]:
 out=subprocess.check_output(["javap","-cp",cp,cls],text=True)
 miss=[n for n in need if n not in out]
 if miss:
  for ln in out.splitlines():
   if any(k in ln.lower() for k in ["pack","reload","gamedir","save","select"]):print(" ",ln.strip())
  raise SystemExit("API mismatch "+cls+": "+str(miss))
 print("JAVAP_OK",cls)
def png_read(d):
 pos=8;idat=b'';plte=b'';trns=b''
 while pos<len(d):
  n=struct.unpack('>I',d[pos:pos+4])[0];t=d[pos+4:pos+8];c=d[pos+8:pos+8+n];pos+=12+n
  if t==b'IHDR':w,h,bd,ct,_,_,il=struct.unpack('>IIBBBBB',c)
  elif t==b'PLTE':plte=c
  elif t==b'tRNS':trns=c
  elif t==b'IDAT':idat+=c
 ch={0:1,2:3,3:1,4:2,6:4}[ct];stride=(w*ch*bd+7)//8;bpp=max(1,ch*bd//8)
 raw=zlib.decompress(idat);prev=bytearray(stride);p=0;px=[]
 for _ in range(h):
  f=raw[p];line=bytearray(raw[p+1:p+1+stride]);p+=1+stride
  for i in range(stride):
   a=line[i-bpp] if i>=bpp else 0;b=prev[i];c=prev[i-bpp] if i>=bpp else 0;q=a+b-c
   pa=a if abs(q-a)<=abs(q-b) and abs(q-a)<=abs(q-c) else (b if abs(q-b)<=abs(q-c) else c)
   line[i]=(line[i]+[0,a,b,(a+b)//2,pa][f])&255
  prev=line
  for x in range(w):
   v=list(line[x*ch:x*ch+ch]) if bd==8 else [(line[x*bd//8]>>(8-bd-(x*bd)%8))&((1<<bd)-1)]
   if ct==3:k=v[0];rgba=list(plte[k*3:k*3+3])+[trns[k] if k<len(trns) else 255]
   elif ct==6:rgba=v
   elif ct==2:rgba=v+[255]
   else:
    gv=v[0]*255//((1<<bd)-1)
    al=v[1] if ct==4 else (0 if trns and v[0]==struct.unpack('>H',trns)[0] else 255)
    rgba=[gv,gv,gv,al]
   px.append(rgba)
 return w,h,px
def png_write(fp,w,h,px):
 def ck(t,c):return struct.pack('>I',len(c))+t+c+struct.pack('>I',zlib.crc32(t+c)&0xFFFFFFFF)
 raw=b''.join(b'\x00'+bytes(v for q in px[y*w:(y+1)*w] for v in q) for y in range(h))
 open(fp,'wb').write(b'\x89PNG\r\n\x1a\n'+ck(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+ck(b'IDAT',zlib.compress(raw))+ck(b'IEND',b''))
PAL=[
 (0,0,0,0,0,0,0,0,0),
 (10,62,92,35,215,250,210,255,255),
 (40,12,80,160,70,250,235,190,255),
 (85,15,55,240,85,180,255,210,238),
 (70,10,15,230,45,55,255,185,175),
 (10,55,35,40,215,120,195,255,215),
 (95,55,10,245,195,40,255,248,185),
 (90,95,110,210,220,235,255,255,255),
 (10,10,16,38,40,52,120,128,152),
]
mcmeta=None
for jar in glob.glob("deps/**/*.jar",recursive=True):
 with zipfile.ZipFile(jar) as z:
  if "version.json" in z.namelist():
   vj=json.loads(z.read("version.json").decode("utf-8"));pv=vj.get("pack_version",{})
   print("PACK_VER:",vj.get("id"),pv)
   if isinstance(pv,dict) and "resource_major" in pv:
    mcmeta=json.dumps({"pack":{"description":"Anora Skins","min_format":[pv["resource_major"],0],"max_format":[pv["resource_major"],pv.get("resource_minor",0)]}})
   elif isinstance(pv,dict) and "resource" in pv:
    mcmeta=json.dumps({"pack":{"description":"Anora Skins","pack_format":pv["resource"]}})
   break
assert mcmeta,"version.json not found"
os.makedirs("classes/assets/anora/skins",exist_ok=True)
open("classes/assets/anora/skins/pack.mcmeta","w").write(mcmeta)
ITEMS=[("netherite_sword","sword"),("diamond_sword","sword"),("totem_of_undying","totem")]
skin_px=[];skin_mm=[]
for name,kind in ITEMS:
 entry="assets/minecraft/textures/item/"+name+".png";found=None
 for jar in glob.glob("deps/**/*.jar",recursive=True):
  with zipfile.ZipFile(jar) as z:
   if entry in z.namelist():found=png_read(z.read(entry));break
 assert found,"NOT FOUND "+entry
 w,h,px=found;assert w==16 and h==16
 base=[];alphas=[];lums=[]
 for r0,g0,b0,a0 in px:
  if a0<128:tg=0
  elif kind=="sword":tg=1 if (r0>b0+15 and g0>=b0) else 2
  else:tg=3 if (g0>r0+20 and g0>b0+20) else 2
  base.append((tg<<24)|(r0<<16)|(g0<<8)|b0);alphas.append(a0)
  if tg==2:lums.append((r0*299+g0*587+b0*114)//1000)
 mn,mx=min(lums),max(lums);skin_px.append(base);skin_mm.append((mn,mx))
 for v in range(1,9):
  p=PAL[v];out=[]
  for bval,a0 in zip(base,alphas):
   tg=bval>>24;r0=(bval>>16)&255;g0=(bval>>8)&255;b0=bval&255
   if tg==0:out.append([0,0,0,0])
   elif tg==1:out.append([r0,g0,b0,a0])
   elif tg==3:out.append([p[6],p[7],p[8],a0])
   else:
    t=max(0.0,min(1.0,((r0*299+g0*587+b0*114)//1000-mn)/max(1,mx-mn)))
    if t<0.5:k=t*2;rgb=[int(p[j]+(p[j+3]-p[j])*k) for j in range(3)]
    else:k=(t-0.5)*2;rgb=[int(p[j+3]+(p[j+6]-p[j+3])*k) for j in range(3)]
    out.append([min(255,max(0,c)) for c in rgb]+[a0])
  png_write(f"classes/assets/anora/skins/{name}_{v}.png",16,16,out)
 print("SKIN_OK",name)
def jarr(a):return "{"+",".join(hex(v) for v in a)+"}"
jpal="{"+",".join("{"+",".join(map(str,p))+"}" for p in PAL)+"}"
jmm="{"+",".join(f"{{{a},{b}}}" for a,b in skin_mm)+"}"
jpx="{"+",".join(jarr(a) for a in skin_px)+"}"
menu='''int w(){return Math.min(400,width-16);}
 int ht(){return Math.min(230,height-16);}
 int x(){return (width-w())/2;}
 int y(){return (height-ht())/2;}
 int cw(){return (w()-124)/2;}
 int ch(){return 30;}
 int cx(int i){return x()+110+(i%2)*(cw()+8);}
 int cy(int i){return y()+40+(i/2)*36;}
 int count(){return tab==3?6:tabMap[tab].length;}
 void hit(int bx,int by,int bw,int bh,Runnable r){addWidget(Button.builder(Component.literal("Anora"),b->r.run()).bounds(bx,by,bw,bh).build());}
 @Override protected void init(){
  for(int i=0;i<4;i++){final int k=i;hit(x()+8,y()+62+i*26,88,22,()->{tab=k;rebuildWidgets();});}
  for(int i=0;i<count();i++){final int k=i;hit(cx(i),cy(i),cw(),ch(),()->{if(tab==3)theme=k;else if(tabMap[tab][k]==15)show(new S(this));else toggle(tabMap[tab][k]);save();});}
  hit(x()+w()-28,y()+8,20,20,()->onClose());
 }
 @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
  int ax=x(),ay=y(),c=colors[theme],rgb=c&0xFFFFFF;
  box(g,ax-1,ay-1,w()+2,ht()+2,0x80C8E6FF);box(g,ax,ay,w(),ht(),0xE6182232);g.fill(ax+8,ay+1,ax+w()-8,ay+2,0x90FFFFFF);box(g,ax+4,ay+4,96,ht()-8,0x22FFFFFF);
  g.text(font,"ANORA",ax+14,ay+12,c);g.text(font,"0.6.9",ax+68,ay+12,0xFF8C98AD);
  box(g,ax+8,ay+28,88,26,0x25FFFFFF);box(g,ax+13,ay+33,16,16,0xFF000000|rgb);
  var pl=Minecraft.getInstance().player;String nick=pl==null?"Player":pl.getName().getString();if(nick.length()>9)nick=nick.substring(0,8)+"..";g.text(font,nick,ax+34,ay+37,0xFFFFFFFF);
  for(int i=0;i<4;i++){int ty=ay+62+i*26;if(tab==i){box(g,ax+8,ty,88,22,0x50000000|rgb);g.fill(ax+8,ty+5,ax+10,ty+17,c);}g.text(font,tabs[i],ax+18,ty+7,tab==i?0xFFFFFFFF:0xFFA9B4C8);g.text(font,""+(i==3?6:tabMap[i].length),ax+84,ty+7,0xFF7F8BA0);}
  g.text(font,"Главное  >  "+tabs[tab],ax+112,ay+14,0xFFF2F3FF);g.fill(ax+110,ay+32,ax+w()-10,ay+33,0x30FFFFFF);
  box(g,ax+w()-28,ay+8,20,20,0x30FFFFFF);g.text(font,"X",ax+w()-21,ay+14,0xFFFFFFFF);
  for(int i=0;i<count();i++){
   int px=cx(i),py=cy(i),n=tab==3?i:tabMap[tab][i];boolean on=tab==3?theme==i:active[n];boolean hov=mx>=px&&mx<px+cw()&&my>=py&&my<py+ch();
   int bc=n==15?(hov?(0xFF000000|rgb):(0x80000000|rgb)):(on?(0xC0000000|rgb):0x30FFFFFF);
   int fc=n==15?(hov?0xF02C3A55:0xF01F2B40):(on?0xF02C3A55:(hov?0xF0263248:0xF01D273A));
   box(g,px-1,py-1,cw()+2,ch()+2,bc);box(g,px,py,cw(),ch(),fc);
   g.text(font,tab==3?themes[i]:names[n],px+8,py+6,0xFFF2F3FF);g.text(font,tab==3?(on?"Выбрана":"Выбрать"):desc[n],px+8,py+18,0xFF8C98AD);
   if(tab==3)box(g,px+cw()-22,py+9,12,12,colors[i]);
   else if(n==15){box(g,px+cw()-38,py+8,32,14,0xC0000000|rgb);g.text(font,"Клик",px+cw()-32,py+11,0xFFFFFFFF);}
   else{box(g,px+cw()-30,py+4,24,12,on?c:0xFF34415E);box(g,px+cw()-(on?16:28),py+6,8,8,0xFFFFFFFF);}
  }
  g.text(font,"Нажми на карточку: вкл / выкл",ax+112,ay+ht()-14,0xFF6F7B90);
 }
 '''
skins_java=r'''static void show(Screen sc){__OPEN_BODY__;}
 static final String[] SKIN_ITEMS={"netherite_sword","diamond_sword","totem_of_undying"};
 static final String[] SKIN_LABELS={"Незер. меч","Алм. меч","Тотем"};
 static final String[] SKIN_NAMES={"Обычный","Неон","Фиолет","Розовый","Красный","Изумруд","Золотой","Белый","Чёрный"};
 static final int[][] SKIN_PAL=__PAL__;
 static final int[][] SKIN_MM=__MM__;
 static final int[][] SKIN_PX=__PX__;
 static int skinCat=0;
 static int[] skinSel={0,0,0};
 static boolean skinsLoaded=false;
 static String skinStatus="Клик по варианту применяет скин";
 static void loadSkins(){
  skinsLoaded=true;
  try{
   var f=new java.io.File(Minecraft.getInstance().gameDirectory,"config/anora_skins.txt");
   if(!f.exists())return;
   String[] p=java.nio.file.Files.readString(f.toPath()).trim().split(",");
   for(int i=0;i<3&&i<p.length;i++)skinSel[i]=Math.max(0,Math.min(8,Integer.parseInt(p[i].trim())));
  }catch(Exception ignored){}
 }
 static void saveSkins(){
  try{
   var f=new java.io.File(Minecraft.getInstance().gameDirectory,"config/anora_skins.txt");
   f.getParentFile().mkdirs();java.nio.file.Files.writeString(f.toPath(),skinSel[0]+","+skinSel[1]+","+skinSel[2]);
  }catch(Exception ignored){}
 }
 static void resCopy(String res,java.io.File dst)throws java.io.IOException{
  try(var in=AnoraClient.class.getResourceAsStream(res)){
   if(in==null)throw new java.io.IOException("No "+res);
   java.nio.file.Files.copy(in,dst.toPath(),java.nio.file.StandardCopyOption.REPLACE_EXISTING);
  }
 }
 static void applySkins(){
  saveSkins();
  try{
   var mc=Minecraft.getInstance();
   var pack=new java.io.File(mc.gameDirectory,"resourcepacks/AnoraSkins");
   var tex=new java.io.File(pack,"assets/minecraft/textures/item");tex.mkdirs();
   resCopy("/assets/anora/skins/pack.mcmeta",new java.io.File(pack,"pack.mcmeta"));
   boolean any=false;
   for(int i=0;i<3;i++){
    var dst=new java.io.File(tex,SKIN_ITEMS[i]+".png");
    if(skinSel[i]==0)java.nio.file.Files.deleteIfExists(dst.toPath());
    else{any=true;resCopy("/assets/anora/skins/"+SKIN_ITEMS[i]+"_"+skinSel[i]+".png",dst);}
   }
   var repo=mc.getResourcePackRepository();repo.reload();
   var sel=new java.util.ArrayList<String>(repo.getSelectedIds());sel.remove("file/AnoraSkins");
   if(any){
    if(!repo.getAvailableIds().contains("file/AnoraSkins")){skinStatus="Ошибка: пак не найден";return;}
    sel.add("file/AnoraSkins");
    if(!mc.options.resourcePacks.contains("file/AnoraSkins"))mc.options.resourcePacks.add("file/AnoraSkins");
   }else mc.options.resourcePacks.remove("file/AnoraSkins");
   repo.setSelected(sel);mc.options.save();mc.reloadResourcePacks();
   skinStatus=skinSel[skinCat]==0?"Сброшено: обычный":"Применено: "+SKIN_NAMES[skinSel[skinCat]];
  }catch(Exception ex){ex.printStackTrace();skinStatus="Ошибка: "+ex.getClass().getSimpleName();}
 }
 static int skinCol(int item,int v,int px){
  int tag=(px>>>24)&255;if(tag==0)return 0;if(v==0||tag==1)return 0xFF000000|(px&0xFFFFFF);
  int[] p=SKIN_PAL[v];if(tag==3)return 0xFF000000|(p[6]<<16)|(p[7]<<8)|p[8];
  int rr=(px>>16)&255,gg=(px>>8)&255,bb=px&255,lum=(rr*299+gg*587+bb*114)/1000;
  int mn=SKIN_MM[item][0],mx=SKIN_MM[item][1];float t=(float)(lum-mn)/Math.max(1,mx-mn);if(t<0)t=0;if(t>1)t=1;
  int cr,cg,cb;if(t<0.5f){float k=t*2f;cr=(int)(p[0]+(p[3]-p[0])*k);cg=(int)(p[1]+(p[4]-p[1])*k);cb=(int)(p[2]+(p[5]-p[2])*k);}
  else{float k=(t-0.5f)*2f;cr=(int)(p[3]+(p[6]-p[3])*k);cg=(int)(p[4]+(p[7]-p[4])*k);cb=(int)(p[5]+(p[8]-p[5])*k);}
  return 0xFF000000|(Math.min(255,Math.max(0,cr))<<16)|(Math.min(255,Math.max(0,cg))<<8)|Math.min(255,Math.max(0,cb));
 }
 static void skinDraw(GuiGraphicsExtractor g,int item,int v,int ox,int oy,int sc){
  int[] arr=SKIN_PX[item];for(int i=0;i<256;i++){int col=skinCol(item,v,arr[i]);if(col==0)continue;int px=ox+(i&15)*sc,py=oy+(i>>4)*sc;g.fill(px,py,px+sc,py+sc,col);}
 }
 static final class S extends Screen{
  final Screen parent;S(Screen p){super(Component.literal("Anora Skins"));parent=p;if(!skinsLoaded)loadSkins();}
  int w(){return Math.min(420,width-16);}int ht(){return Math.min(240,height-12);}
  int x(){return (width-w())/2;}int y(){return (height-ht())/2;}
  int cw(){return (w()-144)/3;}int ch(){return (ht()-98)/3;}
  int cx(int i){return x()+122+(i%3)*(cw()+6);}int cy(int i){return y()+54+(i/3)*(ch()+6);}
  int tw(){return Math.min(82,(w()-48)/3);}
  void hit(int bx,int by,int bw,int bh,Runnable r){addWidget(Button.builder(Component.literal("Anora"),b->r.run()).bounds(bx,by,bw,bh).build());}
  @Override protected void init(){
   int ax=x(),ay=y(),t=tw();
   for(int i=0;i<3;i++){final int k=i;hit(ax+10+i*(t+6),ay+28,t,19,()->{skinCat=k;});}
   for(int i=0;i<9;i++){final int k=i;hit(cx(i),cy(i),cw(),ch(),()->{skinSel[skinCat]=k;applySkins();});}
   hit(ax+w()-28,ay+6,20,18,()->onClose());hit(ax+10,ay+ht()-24,58,18,()->onClose());hit(ax+74,ay+ht()-24,58,18,()->{skinSel[skinCat]=0;applySkins();});
  }
  @Override public void onClose(){show(parent);}
  @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
   int ax=x(),ay=y(),c=colors[theme],rgb=c&0xFFFFFF,t=tw(),pw=cw(),ph=ch();
   box(g,ax-1,ay-1,w()+2,ht()+2,0x80C8E6FF);box(g,ax,ay,w(),ht(),0xEB151D2B);g.fill(ax+8,ay+1,ax+w()-8,ay+2,0x90FFFFFF);
   box(g,ax+12,ay+12,6,6,c);g.text(font,"Индикация предметов",ax+23,ay+11,0xFFF2F3FF);
   box(g,ax+w()-28,ay+6,20,18,0x30FFFFFF);g.text(font,"X",ax+w()-21,ay+11,0xFFFFFFFF);
   for(int i=0;i<3;i++){int tx=ax+10+i*(t+6);boolean on=skinCat==i;box(g,tx-1,ay+27,t+2,21,on?(0xFF000000|rgb):0x30FFFFFF);box(g,tx,ay+28,t,19,on?0xF02C3A55:0xF01D273A);g.text(font,SKIN_LABELS[i],tx+t/2-font.width(SKIN_LABELS[i])/2,ay+34,on?0xFFFFFFFF:0xFFA9B4C8);}
   g.fill(ax+10,ay+50,ax+w()-10,ay+51,0x30FFFFFF);
   box(g,ax+10,ay+54,104,ht()-86,0x22FFFFFF);g.text(font,"Выбрано",ax+62-font.width("Выбрано")/2,ay+61,0xFF8C98AD);
   int bsc=ht()<220?3:4;skinDraw(g,skinCat,skinSel[skinCat],ax+62-8*bsc,ay+75,bsc);
   String sn=SKIN_NAMES[skinSel[skinCat]];g.text(font,sn,ax+62-font.width(sn)/2,ay+75+16*bsc+6,0xFFFFFFFF);
   String il=SKIN_LABELS[skinCat];g.text(font,il,ax+62-font.width(il)/2,ay+75+16*bsc+18,0xFF8C98AD);
   String st=skinSel[skinCat]>0?"Применено":"Стандарт";g.text(font,st,ax+62-font.width(st)/2,ay+75+16*bsc+31,skinSel[skinCat]>0?c:0xFF6F7B90);
   for(int i=0;i<9;i++){
    int px=cx(i),py=cy(i);boolean on=skinSel[skinCat]==i,hov=mx>=px&&mx<px+pw&&my>=py&&my<py+ph;
    box(g,px-1,py-1,pw+2,ph+2,on?(0xFF000000|rgb):(hov?0x80FFFFFF:0x30FFFFFF));box(g,px,py,pw,ph,on?0xF02C3A55:(hov?0xF0263248:0xF01D273A));
    g.text(font,""+i,px+4,py+4,on?c:0xFF7F8BA0);int isc=ph<40?1:2;skinDraw(g,skinCat,i,px+pw/2-8*isc,py+(ph<40?6:2),isc);
    String nm=SKIN_NAMES[i];g.text(font,nm,px+pw/2-font.width(nm)/2,py+ph-11,on?0xFFFFFFFF:0xFFC4CEE0);
   }
   box(g,ax+10,ay+ht()-24,58,18,0x30FFFFFF);g.text(font,"Назад",ax+39-font.width("Назад")/2,ay+ht()-19,0xFFFFFFFF);
   box(g,ax+74,ay+ht()-24,58,18,0x30FFFFFF);g.text(font,"Сброс",ax+103-font.width("Сброс")/2,ay+ht()-19,0xFFFFFFFF);
   g.text(font,skinStatus,ax+140,ay+ht()-19,skinStatus.startsWith("Ошибка")?0xFFFF7070:0xFF8C98AD);
  }
 }
}
'''
skins_java=skins_java.replace("__OPEN_BODY__",open_body).replace("__PAL__",jpal).replace("__MM__",jmm).replace("__PX__",jpx)
a=s.index('int w(){return Math.min(')
b=s.index('@Override public boolean mouseClicked(MouseButtonEvent e,boolean d){',a)
s=s[:a]+menu+s[b:]
assert 'static final class C extends Screen' in s, "class C not found"
s=s[:s.index('static final class C extends Screen')]+skins_java
open(path,'w').write(s)
meta="classes/fabric.mod.json"
t=open(meta).read().replace('"0.6.7"','"0.6.9"')
open(meta,'w').write(t)
