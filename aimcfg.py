s=open(path).read()
def r4(a,b):
 global s
 assert a in s,"AIMCFG NOT FOUND: "+a[:70]
 s=s.replace(a,b,1)
r4('static String swapKeyName="F";static int swapKeyCode=70;static boolean swapPrev=false;',
   'static String swapKeyName="F";static int swapKeyCode=70;static boolean swapPrev=false;\n static double aimReach=4.5,aimFov=40.0,aimSpeed=0.12;static boolean aimPlayers=false;')
r4('p.setProperty("swapkey",swapKeyName);','p.setProperty("swapkey",swapKeyName);p.setProperty("aimreach",""+aimReach);p.setProperty("aimfov",""+aimFov);p.setProperty("aimspeed",""+aimSpeed);p.setProperty("aimplayers",""+aimPlayers);')
r4('swapKeyName=p.getProperty("swapkey","F");swapKeyCode=keyOf(swapKeyName);','swapKeyName=p.getProperty("swapkey","F");swapKeyCode=keyOf(swapKeyName);aimReach=Double.parseDouble(p.getProperty("aimreach","4.5"));aimFov=Double.parseDouble(p.getProperty("aimfov","40"));aimSpeed=Double.parseDouble(p.getProperty("aimspeed","0.12"));aimPlayers=Boolean.parseBoolean(p.getProperty("aimplayers","false"));')
r4('double closest=4.5,fovThreshold=40.0;','double closest=aimReach,fovThreshold=aimFov;')
r4('if(!e.isAlive()||e.isInvisible())continue;','if(!e.isAlive()||e.isInvisible())continue;\n    if(aimPlayers&&!(e instanceof net.minecraft.world.entity.player.Player))continue;')
r4('mc.player.setYRot(mc.player.getYRot()+dyaw*0.12f);mc.player.setXRot(mc.player.getXRot()+dp*0.12f);',
   'mc.player.setYRot(mc.player.getYRot()+dyaw*(float)aimSpeed);mc.player.setXRot(mc.player.getXRot()+dp*(float)aimSpeed);')
r4('if(tabMap[tab][k]==13)hit(cx(i)+cw()-16,cy(i)+ch()-12,14,10,()->Minecraft.getInstance().gui.setScreen(new C(this)));',
   'if(tabMap[tab][k]==13||tabMap[tab][k]==8)hit(cx(i)+cw()-16,cy(i)+ch()-12,14,10,()->Minecraft.getInstance().gui.setScreen(tabMap[tab][k]==13?new C(this):new D(this)));')
r4('String dsc=n==13?desc[n]+" ["+swapKeyName+"]":(tab==3?(on?"Выбрана":"Выбрать"):desc[n]);',
   'String dsc=n==13?desc[n]+" ["+swapKeyName+"]":(n==8?desc[n]+" "+aimReach+"м "+(int)aimFov+"° "+(int)(aimSpeed*100)+"%"+(aimPlayers?" игр":""):(tab==3?(on?"Выбрана":"Выбрать"):desc[n]));')
r4('if(n==13){int gx=px+cw()-14,gy=py+ch()-12;','if(n==13||n==8){int gx=px+cw()-14,gy=py+ch()-12;')
d=r'''static final class D extends Screen{
 final Screen parent;
 static final double[] REACH={3.0,4.5,6.0,8.0};
 static final double[] FOV={30,45,60,90};
 static final double[] SPEED={0.05,0.12,0.25,0.50};
 static int ri=1,fi=1,si=1;
 D(Screen p){super(Component.literal("Aim Assist"));parent=p;
  ri=idx(REACH,aimReach,1);fi=idx(FOV,aimFov,1);si=idx(SPEED,aimSpeed,1);}
 static int idx(double[] a,double v,int def){for(int i=0;i<a.length;i++)if(Math.abs(a[i]-v)<0.001)return i;return def;}
 int w(){return Math.min(300,width-16);}
 int ht(){return 168;}
 int x(){return (width-w())/2;}
 int y(){return (height-ht())/2;}
 void hit(int bx,int by,int bw,int bh,Runnable r){addWidget(Button.builder(Component.literal("Anora"),b->r.run()).bounds(bx,by,bw,bh).build());}
 static void cycle(int row){
  if(row==0){ri=(ri+1)%REACH.length;aimReach=REACH[ri];}
  else if(row==1){fi=(fi+1)%FOV.length;aimFov=FOV[fi];}
  else if(row==2){si=(si+1)%SPEED.length;aimSpeed=SPEED[si];}
  else aimPlayers=!aimPlayers;
  save();
 }
 @Override protected void init(){
  int ax=x(),ay=y(),aw=w();
  for(int i=0;i<4;i++){final int k=i;hit(ax+10,ay+44+k*30,aw-20,24,()->cycle(k));}
  hit(ax+aw-70,ay+ht()-24,60,18,()->onClose());
 }
 @Override public void onClose(){Minecraft.getInstance().gui.setScreen(parent);}
 @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
  int ax=x(),ay=y(),aw=w(),ah=ht(),c=colors[theme];
  box(g,ax-1,ay-1,aw+2,ah+2,0x80C8E6FF);box(g,ax,ay,aw,ah,0xEB151D2B);g.fill(ax+8,ay+1,ax+aw-8,ay+2,0x90FFFFFF);
  g.text(font,"Aim Assist",ax+12,ay+10,0xFFF2F3FF);g.text(font,"кликни строку, чтобы сменить",ax+12,ay+26,0xFF8C98AD);
  String[] lab={"Дистанция:","Поле зрения:","Скорость наводки:","Только игроки:"};
  String[] val={REACH[ri]+" м",(int)FOV[fi]+"°",(int)(SPEED[si]*100)+"%",aimPlayers?"Да":"Нет"};
  for(int i=0;i<4;i++){
   int ry=ay+44+i*30;boolean hov=mx>=ax+10&&mx<ax+aw-10&&my>=ry&&my<ry+24;
   box(g,ax+10,ry,aw-20,24,hov?0x30FFFFFF:0x1EFFFFFF);g.fill(ax+10,ry,ax+12,ry+24,c);
   g.text(font,lab[i],ax+18,ry+8,0xFFA9B4C8);
   g.text(font,val[i],ax+aw-18-font.width(val[i]),ry+8,0xFFFFFFFF);
  }
  box(g,ax+aw-70,ay+ah-24,60,18,0x30FFFFFF);g.text(font,"Назад",ax+aw-40-font.width("Назад")/2,ay+ah-19,0xFFFFFFFF);
 }
}
'''
ci=s.index('static final class C extends Screen')
s=s[:ci]+d+s[ci:]
open(path,'w').write(s)
print("AIMCFG_OK")
