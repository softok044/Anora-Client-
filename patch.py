import re,zipfile,glob,zlib,struct,os,json
path="src/dev/anora/AnoraClient.java"
s=open(path).read()
def r(a,b):
 global s
 assert a in s, "NOT FOUND: "+a
 s=s.replace(a,b,1)
r('"TotemSwap"};','"TotemSwap","Health HUD","Индикация"};')
r('"Тотем/сфера: F"};','"Тотем/сфера: F","HP и голод","Скины предметов"};')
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
assert lm,"new M() not found"
oe=lm.group(1).strip()
if oe.startswith('if('):
 d=0
 for idx,ch in enumerate(oe):
  if ch=='(':d+=1
  elif ch==')':
   d-=1
   if d==0:oe=oe[idx+1:].strip();break
open_body=re.sub(r'\bmc\b','Minecraft.getInstance()',oe.replace('new M()','sc')).rstrip(';')
JARS=glob.glob("deps/**/*.jar",recursive=True)
def find_entry(entry):
 for jar in JARS:
  with zipfile.ZipFile(jar) as z:
   if entry in z.namelist():return z.read(entry)
 return None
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
 (0,0,0,0,0,0,0,0,0),(10,62,92,35,215,250,210,255,255),(40,12,80,160,70,250,235,190,255),
 (85,15,55,240,85,180,255,210,238),(70,10,15,230,45,55,255,185,175),(10,55,35,40,215,120,195,255,215),
 (95,55,10,245,195,40,255,248,185),(90,95,110,210,220,235,255,255,255),(10,10,16,38,40,52,120,128,152)]
VAR_PAL=[0,1,2,3,4,5,6,7,8,1,2,3,4,7,1,3,2,4]
VAR_SHP=[0,0,0,0,0,0,0,0,0,1,1,1,1,1,2,2,2,2]
CM={'h':(1,42,38,44),'m':(1,105,100,115),'g':(1,64,68,82),'o':(2,32,32,32),'b':(2,145,145,145),'e':(2,255,255,255)}
KATANA=["..............ee",".............obe","............obe.","...........obe..","..........obe...",".........obe....","........obe.....",".......obe......","......obe.......","...ggobe........","....ggg.........","...mhgg.........","..hm..g.........",".mh.............","hm..............","gg.............."]
THIN=["..............be",".............be.","............be..","...........be...","..........be....",".........be.....","........be......",".......be.......","...b..be........","...bbbe.........","....be..........","...h.bb.........","..h...bb........",".h..............","mm..............","m..............."]
def enc_shape(rows):
 assert len(rows)==16 and all(len(rw)==16 for rw in rows)
 base=[];al=[]
 for rw in rows:
  for ch in rw:
   if ch=='.':base.append(0);al.append(0)
   else:tg,r0,g0,b0=CM[ch];base.append((tg<<24)|(r0<<16)|(g0<<8)|b0);al.append(255)
 return base,al
def enc_item(name,kind):
 raw=find_entry("assets/minecraft/textures/item/"+name+".png")
 assert raw,"NOT FOUND "+name
 w,h,px=png_read(raw);assert w==16 and h==16,name+" size "+str((w,h))
 base=[];al=[];lums=[]
 for idx,(r0,g0,b0,a0) in enumerate(px):
  x,y=idx&15,idx>>4
  if a0<128:tg=0
  elif kind=="sword":tg=1 if (r0>b0+15 and g0>=b0) else 2
  elif kind=="totem":tg=3 if (g0>r0+20 and g0>b0+20) else 2
  elif kind=="apple":tg=1 if (y<4 and 6<=x<=10 and r0<165 and g0<120) else 2
  else:tg=2
  base.append((tg<<24)|(r0<<16)|(g0<<8)|b0);al.append(a0)
  if tg==2:lums.append((r0*299+g0*587+b0*114)//1000)
 return base,al,((min(lums),max(lums)) if lums else (0,255))
def render_var(base,al,mm,pv):
 p=PAL[pv];mn,mx=mm;out=[]
 for bv,a0 in zip(base,al):
  tg=bv>>24;r0=(bv>>16)&255;g0=(bv>>8)&255;b0=bv&255
  if tg==0:out.append([0,0,0,0])
  elif tg==1:out.append([r0,g0,b0,a0])
  elif tg==3:out.append([p[6],p[7],p[8],a0])
  else:
   t=max(0.0,min(1.0,((r0*299+g0*587+b0*114)//1000-mn)/max(1,mx-mn)))
   if t<0.5:k=t*2;rgb=[int(p[j]+(p[j+3]-p[j])*k) for j in range(3)]
   else:k=(t-0.5)*2;rgb=[int(p[j+3]+(p[j+6]-p[j+3])*k) for j in range(3)]
   out.append([min(255,max(0,c)) for c in rgb]+[a0])
 return out
vraw=find_entry("version.json");assert vraw,"version.json not found"
vj=json.loads(vraw.decode("utf-8"));pvj=vj.get("pack_version",{})
if isinstance(pvj,dict) and "resource_major" in pvj:
 mcmeta=json.dumps({"pack":{"description":"Anora Skins","min_format":[pvj["resource_major"],0],"max_format":[pvj["resource_major"],pvj.get("resource_minor",0)]}})
else:
 mcmeta=json.dumps({"pack":{"description":"Anora Skins","pack_format":pvj.get("resource",46)}})
os.makedirs("classes/assets/anora/skins",exist_ok=True)
open("classes/assets/anora/skins/pack.mcmeta","w").write(mcmeta)
kat_b,kat_a=enc_shape(KATANA);thin_b,thin_a=enc_shape(THIN)
ITEMS=[("Незер. меч","netherite_sword","sword",[]),("Алм. меч","diamond_sword","sword",[]),("Тотем","totem_of_undying","totem",[]),("Гэпл","golden_apple","apple",[]),("Чарка","enchanted_golden_apple","apple",[]),("Морковка","golden_carrot","all",[]),("Лук","bow","all",["bow_pulling_0","bow_pulling_1","bow_pulling_2"]),("Арбалет","crossbow_standby","all",["crossbow_pulling_0","crossbow_pulling_1","crossbow_pulling_2","crossbow_arrow","crossbow_firework"]),("Перка","ender_pearl","all",[])]
skin_px=[];skin_mm=[];skin_tex=[];skin_ext=[];ega_custom=False
for label,name,kind,exts in ITEMS:
 tex_name=name;src_name=name
 if name=="enchanted_golden_apple" and not find_entry("assets/minecraft/textures/item/enchanted_golden_apple.png"):
  ega_custom=True;tex_name="anora_ega";src_name="golden_apple"
  iraw=find_entry("assets/minecraft/items/enchanted_golden_apple.json")
  if iraw:
   ij=iraw.decode("utf-8");print("EGA_ITEM_SRC:",ij[:180])
   for old in ("minecraft:item/golden_apple","minecraft:item/enchanted_golden_apple","item/golden_apple"):
    ij=ij.replace(old,"minecraft:item/anora_ega")
   if "anora_ega" not in ij:ij='{"model":{"type":"minecraft:model","model":"minecraft:item/anora_ega"}}'
  else:ij='{"model":{"type":"minecraft:model","model":"minecraft:item/anora_ega"}}'
  open("classes/assets/anora/skins/anora_ega_item.json","w").write(ij)
  open("classes/assets/anora/skins/anora_ega_model.json","w").write('{"parent":"minecraft:item/generated","textures":{"layer0":"minecraft:item/anora_ega"}}')
 b0,a0,mm0=enc_item(src_name,kind);skin_px.append(b0);skin_mm.append(mm0);skin_tex.append(tex_name)
 cnt=18 if kind=="sword" else 9
 for v in range(1,cnt):
  sh=VAR_SHP[v];pvv=VAR_PAL[v]
  bb,aa,mm=(b0,a0,mm0) if sh==0 else ((kat_b,kat_a,(32,255)) if sh==1 else (thin_b,thin_a,(32,255)))
  png_write(f"classes/assets/anora/skins/{tex_name}_{v}.png",16,16,render_var(bb,aa,mm,pvv))
 fe=[]
 for ex in exts:
  if find_entry("assets/minecraft/textures/item/"+ex+".png"):
   eb,ea,emm=enc_item(ex,kind)
   for v in range(1,9):png_write(f"classes/assets/anora/skins/{ex}_{v}.png",16,16,render_var(eb,ea,emm,v))
   fe.append(ex)
  else:print("EXT_MISSING:",ex)
 skin_ext.append(fe);print("SKIN_OK:",tex_name,"ext=",fe)
skin_px+=[kat_b,thin_b];skin_mm+=[(32,255),(32,255)]
print("EGA_CUSTOM:",ega_custom)
jpal="{"+",".join("{"+",".join(map(str,p))+"}" for p in PAL)+"}"
jmm="{"+",".join(f"{{{a},{b}}}" for a,b in skin_mm)+"}"
jpx="{"+",".join("{"+",".join(hex(v) for v in a)+"}" for a in skin_px)+"}"
jtex="{"+",".join('"'+t+'"' for t in skin_tex)+"}"
jext="{"+",".join("{"+",".join('"'+e+'"' for e in ex)+"}" for ex in skin_ext)+"}"
jlab="{"+",".join('"'+l+'"' for l,_,_,_ in ITEMS)+"}"
jmax="{"+",".join("18" if k=="sword" else "9" for _,_,k,_ in ITEMS)+"}"

menu='''int w(){return Math.min(440,width-16);}
 int ht(){return Math.min(270,height-16);}
 int x(){return (width-w())/2;}
 int y(){return (height-ht())/2;}
 int side(){return Math.min(112,Math.max(88,w()/3));}
 int contentX(){return x()+side()+14;}
 int contentW(){return w()-side()-24;}
 int cw(){return (contentW()-10)/2;}
 int ch(){return 34;}
 int cx(int i){return contentX()+(i%2)*(cw()+10);}
 int cy(int i){return y()+56+(i/2)*40;}
 int count(){return tab==3?6:tabMap[tab].length;}

 void hit(int bx,int by,int bw,int bh,Runnable r){
  addWidget(Button.builder(Component.literal("Anora"),b->r.run())
   .bounds(bx,by,bw,bh).build());
 }

 @Override protected void init(){
  for(int i=0;i<4;i++){
   final int k=i;
   hit(x()+8,y()+62+i*30,side()-16,25,()->{
    tab=k;
    rebuildWidgets();
   });
  }

  for(int i=0;i<count();i++){
   final int k=i;
   hit(cx(i),cy(i),cw(),ch(),()->{
    if(tab==3)theme=k;
    else if(tabMap[tab][k]==15)show(new S(this));
    else toggle(tabMap[tab][k]);
    save();
   });
  }

  hit(x()+w()-28,y()+8,20,20,()->onClose());
 }

 @Override public void extractRenderState(
  GuiGraphicsExtractor g,int mx,int my,float d
 ){
  int ax=x(),ay=y();
  int c=colors[theme],rgb=c&0xFFFFFF;

  // Фон и внешняя рамка
  box(g,ax-2,ay-2,w()+4,ht()+4,0x70FFFFFF);
  box(g,ax,ay,w(),ht(),0xF0101422);
  box(g,ax+4,ay+4,w()-8,ht()-8,0xF0161D2D);

  // Верхняя линия
  g.fill(ax+12,ay+1,ax+w()-12,ay+2,c);

  // Левая панель
  box(g,ax+7,ay+7,side()-12,ht()-14,0x302C3550);

  g.text(font,"ANORA",ax+17,ay+17,c);
  g.text(font,"CLIENT",ax+17,ay+31,0xFF8993B0);
  g.text(font,"0.7.1",ax+17,ay+43,0xFF8993B0);

  // Профиль игрока
  var pl=Minecraft.getInstance().player;
  String nick=pl==null?"Player":pl.getName().getString();
  if(nick.length()>12)nick=nick.substring(0,11)+"..";

  box(g,ax+12,ay+48,side()-22,23,0x302C3550);
  box(g,ax+17,ay+55,8,8,c);
  g.text(font,nick,ax+31,ay+56,0xFFFFFFFF);

  // Навигация
  String[] nav={"HUD","Визуал","Бой","Стиль"};

  for(int i=0;i<4;i++){
   int ty=ay+80+i*31;

   if(tab==i){
    box(g,ax+11,ty,side()-20,25,0x60000000|rgb);
    g.fill(ax+11,ty+5,ax+13,ty+20,c);
   }

   g.text(font,nav[i],ax+19,ty+9,
    tab==i?0xFFFFFFFF:0xFFA2A8C4);
  }

  // Заголовок
  String heading=tab==0?"Элементы HUD":
   tab==1?"Визуальные функции":
   tab==2?"Боевые функции":"Оформление";

  g.text(font,heading,contentX(),ay+15,0xFFF2F3FF);
  g.text(font,"ANORA CLIENT  /  SETTINGS",
   contentX(),ay+30,0xFF8993B0);

  g.fill(contentX(),ay+43,ax+w()-12,ay+44,0x30FFFFFF);

  // Закрытие
  box(g,ax+w()-28,ay+8,20,20,0x30FFFFFF);
  g.text(font,"X",ax+w()-21,ay+14,0xFFFFFFFF);

  // Карточки функций
  for(int i=0;i<count();i++){
   int px=cx(i),py=cy(i);
   int n=tab==3?i:tabMap[tab][i];

   boolean on=tab==3?theme==i:active[n];
   boolean hov=mx>=px&&mx<px+cw()&&my>=py&&my<py+ch();

   int bg=on?0xF02A344A:
    (hov?0xF0253044:0xF01B2333);

   box(g,px-1,py-1,cw()+2,ch()+2,
    on?(0x80000000|rgb):0x302C3550);

   box(g,px,py,cw(),ch(),bg);

   if(on){
    box(g,px,py,3,ch(),c);
   }

   String title=tab==3?themes[i]:names[n];

   String dsc=n==13?desc[n]+" ["+swapKeyName+"]":
    (tab==3?(on?"Выбрана":"Выбрать"):desc[n]);

   g.text(font,title,px+8,py+7,0xFFF2F3FF);
   g.text(font,dsc,px+8,py+18,0xFF8C98AD);

   if(tab==3){
    box(g,px+cw()-22,py+10,12,12,colors[i]);
   }
   else if(n==15){
    box(g,px+cw()-38,py+8,32,14,
     0xC0000000|rgb);
    g.text(font,"ОТКР",px+cw()-34,py+11,0xFFFFFFFF);
   }
   else{
    box(g,px+cw()-30,py+4,24,12,
     on?c:0xFF34415E);

    box(g,px+cw()-(on?16:28),py+6,8,8,
     0xFFFFFFFF);
   }
  }

  // Нижняя панель
  g.text(font,"ANORA  •  VERSION 0.7.1",
   contentX(),ay+ht()-16,0xFF737F9D);

  String status="CONFIGURATION";
  g.text(font,status,ax+16,ay+ht()-17,0xFF8993B0);
 }
 '''
skins_java=r'''static void show(Screen sc){__OPEN_BODY__;}
 static final boolean EGA_CUSTOM=__EGA__;
 static final String[] SKIN_TEX=__TEX__;
 static final String[][] SKIN_EXT=__EXT__;
 static final String[] SKIN_LABELS=__LAB__;
 static final int[] SKIN_MAX=__MAX__;
 static final String[] SKIN_NAMES={"Обычный","Неон","Фиолет","Розовый","Красный","Изумруд","Золотой","Белый","Чёрный","Кат. неон","Кат. фиол","Кат. роз","Кат. красн","Кат. бел","Тонк. неон","Тонк. роз","Тонк. фиол","Тонк. красн"};
 static final int[] VAR_PAL={0,1,2,3,4,5,6,7,8,1,2,3,4,7,1,3,2,4};
 static final int[] VAR_SHP={0,0,0,0,0,0,0,0,0,1,1,1,1,1,2,2,2,2};
 static final int[][] SKIN_PAL=__PAL__;
 static final int[][] SKIN_MM=__MM__;
 static final int[][] SKIN_PX=__PX__;
 static int skinCat=0,skinPage=0;
 static int[] skinSel={0,0,0,0,0,0,0,0,0};
 static boolean skinsLoaded=false;
 static String skinStatus="Клик по скину | Мечи: 2 стр.";
 static void loadSkins(){
  skinsLoaded=true;
  try{
   var f=new java.io.File(Minecraft.getInstance().gameDirectory,"config/anora_skins.txt");
   if(!f.exists())return;
   String[] p=java.nio.file.Files.readString(f.toPath()).trim().split(",");
   for(int i=0;i<9&&i<p.length;i++)skinSel[i]=Math.max(0,Math.min(SKIN_MAX[i]-1,Integer.parseInt(p[i].trim())));
  }catch(Exception ignored){}
 }
 static void saveSkins(){
  try{
   var f=new java.io.File(Minecraft.getInstance().gameDirectory,"config/anora_skins.txt");
   var sb=new StringBuilder();for(int i=0;i<9;i++){if(i>0)sb.append(',');sb.append(skinSel[i]);}
   f.getParentFile().mkdirs();java.nio.file.Files.writeString(f.toPath(),sb.toString());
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
   for(int i=0;i<9;i++){
    int v=skinSel[i];var dst=new java.io.File(tex,SKIN_TEX[i]+".png");
    if(v==0){java.nio.file.Files.deleteIfExists(dst.toPath());for(String ex:SKIN_EXT[i])java.nio.file.Files.deleteIfExists(new java.io.File(tex,ex+".png").toPath());}
    else{any=true;resCopy("/assets/anora/skins/"+SKIN_TEX[i]+"_"+v+".png",dst);for(String ex:SKIN_EXT[i])resCopy("/assets/anora/skins/"+ex+"_"+v+".png",new java.io.File(tex,ex+".png"));}
    if(EGA_CUSTOM&&i==4){
     var ei=new java.io.File(pack,"assets/minecraft/items/enchanted_golden_apple.json");
     var em=new java.io.File(pack,"assets/minecraft/models/item/anora_ega.json");
     if(v==0){java.nio.file.Files.deleteIfExists(ei.toPath());java.nio.file.Files.deleteIfExists(em.toPath());}
     else{ei.getParentFile().mkdirs();em.getParentFile().mkdirs();resCopy("/assets/anora/skins/anora_ega_item.json",ei);resCopy("/assets/anora/skins/anora_ega_model.json",em);}
    }
   }
   var repo=mc.getResourcePackRepository();repo.reload();
   var sel=new java.util.ArrayList<String>(repo.getSelectedIds());sel.remove("file/AnoraSkins");
   if(any){
    if(!repo.getAvailableIds().contains("file/AnoraSkins")){skinStatus="Ошибка: пак не найден";return;}
    sel.add("file/AnoraSkins");if(!mc.options.resourcePacks.contains("file/AnoraSkins"))mc.options.resourcePacks.add("file/AnoraSkins");
   }else mc.options.resourcePacks.remove("file/AnoraSkins");
   repo.setSelected(sel);mc.options.save();mc.reloadResourcePacks();
   skinStatus=skinSel[skinCat]==0?"Сброшено: обычный":"Применено: "+SKIN_NAMES[skinSel[skinCat]];
  }catch(Exception ex){ex.printStackTrace();skinStatus="Ошибка: "+ex.getClass().getSimpleName();}
 }
 static int skinCol(int si,int v,int px){
  int tag=(px>>>24)&255;if(tag==0)return 0;if(v==0||tag==1)return 0xFF000000|(px&0xFFFFFF);
  int[] p=SKIN_PAL[v];if(tag==3)return 0xFF000000|(p[6]<<16)|(p[7]<<8)|p[8];
  int rr=(px>>16)&255,gg=(px>>8)&255,bb=px&255,lum=(rr*299+gg*587+bb*114)/1000;
  int mn=SKIN_MM[si][0],mx=SKIN_MM[si][1];float t=(float)(lum-mn)/Math.max(1,mx-mn);if(t<0)t=0;if(t>1)t=1;
  int cr,cg,cb;if(t<0.5f){float k=t*2f;cr=(int)(p[0]+(p[3]-p[0])*k);cg=(int)(p[1]+(p[4]-p[1])*k);cb=(int)(p[2]+(p[5]-p[2])*k);}
  else{float k=(t-0.5f)*2f;cr=(int)(p[3]+(p[6]-p[3])*k);cg=(int)(p[4]+(p[7]-p[4])*k);cb=(int)(p[5]+(p[8]-p[5])*k);}
  return 0xFF000000|(Math.min(255,Math.max(0,cr))<<16)|(Math.min(255,Math.max(0,cg))<<8)|Math.min(255,Math.max(0,cb));
 }
 static void skinDraw(GuiGraphicsExtractor g,int item,int v,int ox,int oy,int sc){
  int sh=VAR_SHP[v],si=sh==0?item:(sh==1?9:10),pv=VAR_PAL[v];int[] arr=SKIN_PX[si];
  for(int i=0;i<256;i++){int col=skinCol(si,pv,arr[i]);if(col==0)continue;int px=ox+(i&15)*sc,py=oy+(i>>4)*sc;g.fill(px,py,px+sc,py+sc,col);}
 }
 static final class S extends Screen{
  final Screen parent;S(Screen p){super(Component.literal("Anora Skins"));parent=p;if(!skinsLoaded)loadSkins();if(skinPage*9>=SKIN_MAX[skinCat])skinPage=0;}
  int w(){return Math.min(420,width-16);}int ht(){return Math.min(240,height-12);}
  int x(){return (width-w())/2;}int y(){return (height-ht())/2;}
  int rh(){return (ht()-54)/9;}int pw(){return (w()-208)/3;}int ph(){return (ht()-60)/3;}
  int cx(int i){return x()+190+(i%3)*(pw()+5);}int cy(int i){return y()+26+(i/3)*(ph()+5);}
  void hit(int bx,int by,int bw,int bh,Runnable r){addWidget(Button.builder(Component.literal("Anora"),b->r.run()).bounds(bx,by,bw,bh).build());}
  @Override protected void init(){
   int ax=x(),ay=y(),aw=w(),ah=ht(),rr=rh(),gw=pw(),gh=ph();
   for(int i=0;i<9;i++){final int k=i;hit(ax+8,ay+27+i*rr,92,rr-1,()->{skinCat=k;skinPage=0;});}
   for(int i=0;i<9;i++){final int k=i;hit(cx(i),cy(i),gw,gh,()->{int idx=skinPage*9+k;if(idx<SKIN_MAX[skinCat]){skinSel[skinCat]=idx;applySkins();}});}
   hit(ax+aw-26,ay+5,19,16,()->onClose());hit(ax+6,ay+ah-21,48,16,()->onClose());hit(ax+58,ay+ah-21,44,16,()->{skinSel[skinCat]=0;applySkins();});
   hit(ax+aw-70,ay+ah-21,18,16,()->{if(SKIN_MAX[skinCat]>9&&skinPage>0)skinPage--;});
   hit(ax+aw-24,ay+ah-21,18,16,()->{if(SKIN_MAX[skinCat]>9&&(skinPage+1)*9<SKIN_MAX[skinCat])skinPage++;});
  }
  @Override public void onClose(){show(parent);}
  @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
   int ax=x(),ay=y(),aw=w(),ah=ht(),rr=rh(),gw=pw(),gh=ph(),c=colors[theme],rgb=c&0xFFFFFF;
   box(g,ax-1,ay-1,aw+2,ah+2,0x80C8E6FF);box(g,ax,ay,aw,ah,0xEB151D2B);g.fill(ax+8,ay+1,ax+aw-8,ay+2,0x90FFFFFF);
   box(g,ax+10,ay+10,6,6,c);g.text(font,"Индикация предметов",ax+21,ay+9,0xFFF2F3FF);
   String cnt="Вариантов: "+SKIN_MAX[skinCat];g.text(font,cnt,ax+aw-32-font.width(cnt),ay+9,0xFF8C98AD);
   box(g,ax+aw-26,ay+5,19,16,0x30FFFFFF);g.text(font,"X",ax+aw-19,ay+9,0xFFFFFFFF);
   g.fill(ax+6,ay+23,ax+aw-6,ay+24,0x30FFFFFF);box(g,ax+6,ay+26,96,ah-50,0x1EFFFFFF);
   for(int i=0;i<9;i++){
    int ry=ay+27+i*rr;boolean on=skinCat==i,hov=mx>=ax+8&&mx<ax+100&&my>=ry&&my<ry+rr-1;
    if(on){box(g,ax+8,ry,92,rr-1,0x55000000|rgb);g.fill(ax+8,ry+3,ax+10,ry+rr-4,c);}else if(hov)box(g,ax+8,ry,92,rr-1,0x22FFFFFF);
    skinDraw(g,i,skinSel[i],ax+11,ry+(rr-17)/2,1);g.text(font,SKIN_LABELS[i],ax+29,ry+(rr-9)/2,on?0xFFFFFFFF:0xFFA9B4C8);
    if(skinSel[i]>0)box(g,ax+94,ry+(rr-5)/2,4,4,c);
   }
   box(g,ax+106,ay+26,78,ah-50,0x22FFFFFF);g.text(font,"Выбрано",ax+145-font.width("Выбрано")/2,ay+33,0xFF8C98AD);
   int bsc=ah<220?3:4;skinDraw(g,skinCat,skinSel[skinCat],ax+145-8*bsc,ay+48,bsc);
   String sn=SKIN_NAMES[skinSel[skinCat]];g.text(font,sn,ax+145-font.width(sn)/2,ay+48+16*bsc+8,0xFFFFFFFF);
   String il=SKIN_LABELS[skinCat];g.text(font,il,ax+145-font.width(il)/2,ay+48+16*bsc+20,0xFF8C98AD);
   String st=skinSel[skinCat]>0?"Применено":"Стандарт";g.text(font,st,ax+145-font.width(st)/2,ay+48+16*bsc+34,skinSel[skinCat]>0?c:0xFF6F7B90);
   if(SKIN_MAX[skinCat]>9)g.text(font,"< Формы >",ax+145-font.width("< Формы >")/2,ay+ah-38,0xFF7F8BA0);
   for(int i=0;i<9;i++){
     int idx=skinPage*9+i;if(idx>=SKIN_MAX[skinCat])continue;
    int px=cx(i),py=cy(i);boolean on=skinSel[skinCat]==idx,hov=mx>=px&&mx<px+gw&&my>=py&&my<py+gh;
    box(g,px-1,py-1,gw+2,gh+2,on?(0xFF000000|rgb):(hov?0x80FFFFFF:0x30FFFFFF));box(g,px,py,gw,gh,on?0xF02C3A55:(hov?0xF0263248:0xF01D273A));
    g.text(font,""+idx,px+3,py+3,on?c:0xFF7F8BA0);int isc=gh<50?1:2;skinDraw(g,skinCat,idx,px+gw/2-8*isc,py+(gh<50?11:12),isc);
    String nm=SKIN_NAMES[idx];g.text(font,nm,px+gw/2-font.width(nm)/2,py+gh-11,on?0xFFFFFFFF:0xFFC4CEE0);
   }
   box(g,ax+6,ay+ah-21,48,16,0x30FFFFFF);g.text(font,"Назад",ax+30-font.width("Назад")/2,ay+ah-17,0xFFFFFFFF);
   box(g,ax+58,ay+ah-21,44,16,0x30FFFFFF);g.text(font,"Сброс",ax+80-font.width("Сброс")/2,ay+ah-17,0xFFFFFFFF);
   g.text(font,skinStatus,ax+108,ay+ah-17,skinStatus.startsWith("Ошибка")?0xFFFF7070:0xFF8C98AD);
   if(SKIN_MAX[skinCat]>9){
    box(g,ax+aw-70,ay+ah-21,18,16,skinPage>0?0x45FFFFFF:0x20FFFFFF);g.text(font,"<",ax+aw-63,ay+ah-17,skinPage>0?0xFFFFFFFF:0xFF6F7B90);
    String pg=(skinPage+1)+"/"+(SKIN_MAX[skinCat]+8)/9;g.text(font,pg,ax+aw-38-font.width(pg)/2,ay+ah-17,0xFFC4CEE0);
    boolean np=(skinPage+1)*9<SKIN_MAX[skinCat];box(g,ax+aw-24,ay+ah-21,18,16,np?0x45FFFFFF:0x20FFFFFF);g.text(font,">",ax+aw-17,ay+ah-17,np?0xFFFFFFFF:0xFF6F7B90);
   }
  }
 }
}
'''
for k,v in {"__OPEN_BODY__":open_body,"__EGA__":("true" if ega_custom else "false"),"__TEX__":jtex,"__EXT__":jext,"__LAB__":jlab,"__MAX__":jmax,"__PAL__":jpal,"__MM__":jmm,"__PX__":jpx}.items():
 skins_java=skins_java.replace(k,v)
a=s.index('int w(){return Math.min(')
b=s.index('@Override public boolean mouseClicked(MouseButtonEvent e,boolean d){',a)
s=s[:a]+menu+s[b:]
assert 'static final class C extends Screen' in s,"class C not found"
s=s[:s.index('static final class C extends Screen')]+skins_java
open(path,'w').write(s)
meta="classes/fabric.mod.json"
t=open(meta).read().replace('"0.6.7"','"0.7.0"')
open(meta,'w').write(t)
exec(open("swords.py").read())
exec(open("totemswap.py").read())
exec(open("tswap.py").read())
exec(open("gearfix.py").read())
exec(open("fps.py").read())
exec(open("aim.py").read())
exec(open("aimcfg.py").read())
exec(open("aim2.py").read())
