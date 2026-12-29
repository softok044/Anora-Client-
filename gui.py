NEW_M = r'''static final class M extends Screen {
  M(){super(Component.literal("Anora"));}
  int frames=0,fpsNow=0;
  long mark=System.nanoTime();
  int w(){return Math.min(440,width-16);}
  int ht(){return Math.min(240,height-16);}
  int x(){return (width-w())/2;}
  int y(){return (height-ht())/2;}
  int cw(){return (w()-124)/2;}
  int ch(){return Math.max(26,Math.min(34,(ht()-62)/4-4));}
  int cx(int i){return x()+110+(i%2)*(cw()+6);}
  int cy(int i){return y()+44+(i/2)*(ch()+4);}
  int tabY(int i){return y()+(i<3?46+i*22:128);}
  int count(){return tab==3?6:tabMap[tab].length;}
  String cut(String s,int max){
   if(font.width(s)<=max)return s;
   while(s.length()>1&&font.width(s+"..")>max)s=s.substring(0,s.length()-1);
   return s+"..";
  }
  void hit(int bx,int by,int bw,int bh,Runnable r){addWidget(Button.builder(Component.literal("Anora"),b->r.run()).bounds(bx,by,bw,bh).build());}
  @Override protected void init(){
   for(int i=0;i<4;i++){
    final int k=i;
    hit(x()+6,tabY(i),92,20,()->{tab=k;rebuildWidgets();});
   }
   for(int i=0;i<count();i++){
    final int k=i;
    if(tab!=3&&tabMap[tab][k]==8)hit(cx(i)+cw()-52,cy(i),20,ch(),()->Minecraft.getInstance().gui.setScreen(new D(this)));
    if(tab!=3&&tabMap[tab][k]==13)hit(cx(i)+cw()-52,cy(i),20,ch(),()->Minecraft.getInstance().gui.setScreen(new C(this)));
    hit(cx(i),cy(i),cw(),ch(),()->{
     if(tab==3)theme=k;
     else if(tabMap[tab][k]==15)show(new S(this));
     else toggle(tabMap[tab][k]);
     save();
    });
   }
   hit(x()+w()-28,y()+8,20,20,()->onClose());
  }
  @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
   frames++;
   long now=System.nanoTime();
   if(now-mark>=1000000000L){fpsNow=frames;frames=0;mark=now;}
   int ax=x(),ay=y(),c=colors[theme],rgb=c&0xFFFFFF;
   box(g,ax,ay,w(),ht(),0xC4161C2A);
   g.fill(ax+4,ay,ax+w()-4,ay+1,0xC0000000|rgb);
   g.fill(ax+4,ay+ht()-1,ax+w()-4,ay+ht(),0x50FFFFFF);
   g.fill(ax,ay+4,ax+1,ay+ht()-4,0x50FFFFFF);
   g.fill(ax+w()-1,ay+4,ax+w(),ay+ht()-4,0x50FFFFFF);
   g.fill(ax+103,ay+6,ax+104,ay+ht()-6,0x30FFFFFF);
   box(g,ax+8,ay+8,20,20,0xFF000000|rgb);
   g.text(font,"A",ax+15,ay+14,0xFFFFFFFF);
   g.text(font,"ANORA",ax+34,ay+9,0xFFFFFFFF);
   g.text(font,"0.8",ax+34,ay+20,0xFF8C98AD);
   g.text(font,"ФУНКЦИИ",ax+10,ay+35,0xFF6F7B90);
   g.text(font,"КЛИЕНТ",ax+10,ay+117,0xFF6F7B90);
   for(int i=0;i<4;i++){
    int ty=tabY(i);
    if(tab==i){
     box(g,ax+6,ty,92,20,0x30FFFFFF);
     g.fill(ax+6,ty+4,ax+8,ty+16,0xFFFFFFFF);
    }
    g.text(font,tabs[i],ax+16,ty+6,tab==i?0xFFFFFFFF:0xFFA9B4C8);
    if(i<3){
     int num=0;
     for(int n:tabMap[i])if(n!=15&&active[n])num++;
     if(num>0){
      box(g,ax+80,ty+4,14,12,0x80000000|rgb);
      g.text(font,""+num,ax+84,ty+6,0xFFFFFFFF);
     }
    }
   }
   var pl=Minecraft.getInstance().player;
   String nick=pl==null?"Player":pl.getName().getString();
   g.text(font,cut(nick,86),ax+10,ay+ht()-16,0xFFF2F3FF);
   g.text(font,tabs[tab],ax+110,ay+10,0xFFFFFFFF);
   String sub=tab==0?"Экран и интерфейс":(tab==1?"Картинка и графика":(tab==2?"Бой и помощь":"Цвет клиента"));
   g.text(font,sub,ax+110,ay+26,0xFF8C98AD);
   String info=themes[theme];
   if(tab!=3){
    int en=0,all=0;
    for(int n:tabMap[tab])if(n!=15){all++;if(active[n])en++;}
    info=en+" из "+all+" включено";
   }
   g.text(font,info,ax+w()-10-font.width(info),ay+31,0xFF8C98AD);
   box(g,ax+w()-84,ay+8,50,20,0x28FFFFFF);
   g.text(font,"FPS "+fpsNow,ax+w()-79,ay+14,c);
   box(g,ax+w()-28,ay+8,20,20,0x30FFFFFF);
   g.text(font,"X",ax+w()-21,ay+14,0xFFFFFFFF);
   for(int i=0;i<count();i++){
    int px=cx(i),py=cy(i),n=tab==3?i:tabMap[tab][i];
    boolean on=tab==3?theme==i:active[n];
    boolean hov=mx>=px&&mx<px+cw()&&my>=py&&my<py+ch();
    box(g,px,py,cw(),ch(),hov?0x48FFFFFF:0x24FFFFFF);
    if(on)g.fill(px,py+5,px+2,py+ch()-5,0xFF000000|rgb);
    String title=tab==3?themes[i]:names[n];
    String dsc=tab==3?(on?"Выбрана":"Выбрать"):(n==13?"Клавиша: "+swapKeyName:desc[n]);
    boolean cfg=tab!=3&&(n==8||n==13);
    int room=cw()-(cfg?62:42);
    g.text(font,cut(title,room),px+8,py+5,0xFFFFFFFF);
    g.text(font,cut(dsc,room),px+8,py+ch()-12,0xFF9AA5BA);
    int mid=py+ch()/2;
    if(tab==3)box(g,px+cw()-24,mid-7,14,14,colors[i]);
    else if(n==15)g.text(font,">",px+cw()-18,mid-4,0xFFFFFFFF);
    else{
     if(cfg)g.text(font,">",px+cw()-45,mid-4,0xFFFFFFFF);
     box(g,px+cw()-30,mid-6,24,12,on?(0xFF000000|rgb):0xFF2A3042);
     box(g,px+cw()-(on?16:28),mid-4,8,8,on?0xFFFFFFFF:0xFF8C98AD);
    }
   }
  }
  @Override public boolean mouseClicked(MouseButtonEvent e,boolean d){
   if(super.mouseClicked(e,d))return true;
   if(e.x()<x()||e.x()>x()+w()||e.y()<y()||e.y()>y()+ht()){onClose();return true;}
   return false;
  }
  @Override public boolean isPauseScreen(){return false;}
  @Override public void onClose(){save();super.onClose();}
 }'''

s=open(path).read()
i=s.index("static final class M ")
j=s.index("{",i)
depth=0
while True:
    if s[j]=="{":
        depth+=1
    elif s[j]=="}":
        depth-=1
        if depth==0:
            break
    j+=1
s=s[:i]+NEW_M+s[j+1:]
open(path,"w").write(s)
print("GUI_OK")
