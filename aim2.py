import re
s=open(path).read()
lines=s.split("\n")

# 1. переменные (если ещё не добавлены)
if "aimRadius" not in s:
    r3('static double tilt=1,fov=1,gamma=0.5;','static double tilt=1,fov=1,gamma=0.5;\n static double aimRadius=4.5,aimFov=40.0;\n static float aimSpeed=0.12f;')
if "p.setProperty(\"aimRadius\"" not in s:
    r3('p.setProperty("swapkey",swapKeyName);','p.setProperty("swapkey",swapKeyName);p.setProperty("aimRadius",""+aimRadius);p.setProperty("aimFov",""+aimFov);p.setProperty("aimSpeed",""+aimSpeed);')
if "p.getProperty(\"aimRadius\")" not in s:
    r3('swapKeyName=p.getProperty("swapkey","F");swapKeyCode=keyOf(swapKeyName);','swapKeyName=p.getProperty("swapkey","F");swapKeyCode=keyOf(swapKeyName);try{aimRadius=Double.parseDouble(p.getProperty("aimRadius","4.5"));aimFov=Double.parseDouble(p.getProperty("aimFov","40"));aimSpeed=Float.parseFloat(p.getProperty("aimSpeed","0.12"));}catch(Exception e){}')
if "closest=aimRadius" not in s:
    s=s.replace('closest=4.5,fovThreshold=40.0','closest=aimRadius,fovThreshold=aimFov')
if "dyaw*aimSpeed" not in s:
    s=s.replace('dyaw*0.12f);mc.player.setXRot(mc.player.getXRot()+dp*0.12f);','dyaw*aimSpeed);mc.player.setXRot(mc.player.getXRot()+dp*aimSpeed);')

# 2. строка цикла — переписываем целиком (без else)
hit=[i for i,l in enumerate(lines) if "for(int i=0;i<count();i++)" in l]
assert len(hit)==1, "loop not found %s"%hit
new='for(int i=0;i<count();i++){final int k=i;hit(cx(i),cy(i),cw(),ch(),()->{if(tab==3)theme=k;else if(tabMap[tab][k]==15)show(new S(this));else toggle(tabMap[tab][k]);save();});if(tabMap[tab][k]==13)hit(cx(i)+cw()-16,cy(i)+ch()-12,14,10,()->Minecraft.getInstance().gui.setScreen(new C(this)));if(tabMap[tab][k]==8)hit(cx(i)+6,cy(i)+ch()-13,cw()-12,11,()->Minecraft.getInstance().gui.setScreen(new A(this)));}'
print("OLD-LOOP:",lines[hit[0]][:180])
lines[hit[0]]=new
print("NEW-LOOP:",new[:180])
s="\n".join(lines)

# 3. draw-секция: заменяем строки с gear/8 на чистую Java
sl=s.split("\n")
dlines=[i for i,l in enumerate(sl) if "if(n==13)" in l or "if(n==8)" in l]
print("draw lines:",len(dlines))
for i in dlines:
    print("BEFORE-DRAW:",sl[i][:180])
    sl[i]='if(n==13){int gx=px+cw()-14,gy=py+ch()-12;box(g,gx,gy,10,10,0x40FFFFFF);g.fill(gx+4,gy,gx+6,gy+2,c);g.fill(gx+4,gy+8,gx+6,gy+10,c);g.fill(gx,gy+4,gx+2,gy+6,c);g.fill(gx+8,gy+4,gx+10,gy+6,c);g.fill(gx+3,gy+3,gx+7,gy+7,c);}if(n==8){box(g,px+6,py+ch()-12,cw()-12,10,0x40FFFFFF);g.text(font,"Клик",px+(cw()-font.width("Клик"))/2,py+ch()-10,c);}'
print("AFTER-DRAW:",sl[dlines[0]][:180] if dlines else "NONE")
s="\n".join(sl)

# 4. desc прячем у карточки 8
old="g.text(font,dsc,px+8,py+18,0xFF8C98AD);"
if old in s: s=s.replace(old,"if(n!=8)g.text(font,dsc,px+8,py+18,0xFF8C98AD);")
print("desc hide count:",s.count("if(n!=8)"))

# 5. чистим старые классы-экраны A и D (оставляем C и S)
def cut_class(ss,nm):
    marker=re.compile(r'(?:static )?(?:final )?class '+nm+r' extends Screen')
    m=marker.search(ss)
    while m:
        start=m.start(); bi=ss.index('{',m.end())
        d=0
        for j in range(bi,len(ss)):
            if ss[j]=='{': d+=1
            elif ss[j]=='}':
                d-=1
                if d==0:
                    ss=ss[:start]+ss[j+1:]
                    break
        else: raise SystemExit("brace fail class "+nm)
        m=marker.search(ss)
    return ss
s=cut_class(s,'A')
s=cut_class(s,'D')
print("removed old classes OK")

# 6. новая экран-полка AimAssist
aim_scr='''static final class A extends Screen{
 final Screen parent;
 A(Screen p){super(Component.literal("Aim Assist"));parent=p;}
 int w(){return Math.min(300,width-16);}
 int ht(){return 150;}
 int x(){return (width-w())/2;}
 int y(){return (height-ht())/2;}
 void hit(int bx,int by,int bw,int bh,Runnable r){addWidget(Button.builder(Component.literal("Anora"),b->r.run()).bounds(bx,by,bw,bh).build());}
 static final double[] RADV={3.5,4.5,6.0,8.0};
 static final double[] FOVV={25,35,40,50,60};
 static final float[] SPDV={0.08f,0.12f,0.18f,0.25f};
 static void cycle(int row){
  if(row==0){int i=0;for(int k=0;k<RADV.length;k++)if(Math.abs(aimRadius-RADV[k])<0.001)i=k;aimRadius=RADV[(i+1)%RADV.length];}
  else if(row==1){int i=0;for(int k=0;k<FOVV.length;k++)if(Math.abs(aimFov-FOVV[k])<0.5)i=k;aimFov=FOVV[(i+1)%FOVV.length];}
  else{int i=0;for(int k=0;k<SPDV.length;k++)if(Math.abs(aimSpeed-SPDV[k])<0.005)i=k;aimSpeed=SPDV[(i+1)%SPDV.length];}
  save();
 }
 @Override protected void init(){
  int ax=x(),ay=y(),aw=w();
  for(int i=0;i<3;i++){final int k=i;hit(ax+10,ay+40+k*30,aw-20,24,()->cycle(k));}
  hit(ax+aw-70,ay+ht()-24,60,18,()->onClose());
 }
 @Override public void onClose(){Minecraft.getInstance().gui.setScreen(parent);}
 @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
  int ax=x(),ay=y(),aw=w(),ah=ht(),c=colors[theme];
  box(g,ax-1,ay-1,aw+2,ah+2,0x80C8E6FF);box(g,ax,ay,aw,ah,0xEB151D2B);g.fill(ax+8,ay+1,ax+aw-8,ay+2,0x90FFFFFF);
  g.text(font,"Aim Assist",ax+12,ay+10,0xFFF2F3FF);g.text(font,"кликни строку, чтобы сменить",ax+12,ay+24,0xFF8C98AD);
  String[] lab={"Дальность:","Угол:","Сглаживание:"};
  String[] val={String.format("%.1f",aimRadius),String.format("%.0f°",aimFov),String.format("%.2f",aimSpeed)};
  for(int i=0;i<3;i++){
   int ry=ay+40+i*30;boolean hov=mx>=ax+10&&mx<ax+aw-10&&my>=ry&&my<ry+24;
   box(g,ax+10,ry,aw-20,24,hov?0x30FFFFFF:0x1EFFFFFF);g.fill(ax+10,ry,ax+12,ry+24,c);
   g.text(font,lab[i],ax+18,ry+8,0xFFA9B4C8);
   g.text(font,val[i],ax+aw-18-font.width(val[i]),ry+8,0xFFFFFFFF);
  }
  box(g,ax+aw-70,ay+ah-24,60,18,0x30FFFFFF);g.text(font,"Назад",ax+aw-40-font.width("Назад")/2,ay+ah-19,0xFFFFFFFF);
 }
}'''
s=s.rstrip()
assert s.endswith('}')
s=s[:-1]+aim_scr+'\n}\n'
open(path,'w').write(s)
print("AIM3_OK")
