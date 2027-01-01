s=open(path,encoding="utf-8").read()
def _end(t,i):
    i=t.index("{",i); d=0
    while True:
        c=t[i]
        if c in "\"'":
            i+=1
            while t[i]!=c:
                i+=2 if t[i]=="\\" else 1
        elif c=="{": d+=1
        elif c=="}":
            d-=1
            if d==0: return i+1
        i+=1
new=r'''M(){super(Component.literal("Anora"));}
  int frames=0,fpsNow=0;
  long mark=System.nanoTime();
  String query="";
  final float[] knob=new float[32];
  boolean first=true;
  int w(){return Math.min(450,width-12);}
  int ht(){return Math.min(240,height-34);}
  int x(){return (width-w())/2;}
  int y(){return (height-ht())/2+11;}
  int cw(){return (w()-124)/2;}
  int ch(){return Math.max(24,Math.min(34,(ht()-48)/5-4));}
  int cx(int i){return x()+110+(i%2)*(cw()+6);}
  int cy(int i){return y()+40+(i/2)*(ch()+4);}
  int tabY(int i){return y()+(i<3?62+i*21:140);}
  java.util.List<Integer> items(){
   var l=new java.util.ArrayList<Integer>();
   if(!query.isEmpty()){
    var q=query.toLowerCase();
    for(int i=0;i<names.length&&l.size()<10;i++)if(names[i].toLowerCase().contains(q)||desc[i].toLowerCase().contains(q))l.add(i);
   }else if(tab<3)for(int i:tabMap[tab])l.add(i);
   return l;
  }
  boolean themePage(){return tab==3&&query.isEmpty();}
  int count(){return themePage()?6:items().size();}
  String cut(String s,int max){
   if(font.width(s)<=max)return s;
   while(s.length()>1&&font.width(s+"..")>max)s=s.substring(0,s.length()-1);
   return s+"..";
  }
  void hit(int bx,int by,int bw,int bh,Runnable r){addWidget(Button.builder(Component.literal("Anora"),b->r.run()).bounds(bx,by,bw,bh).build());}
  void act(int k,boolean gear){
   if(themePage()){if(k<6){theme=k;save();}return;}
   var l=items();
   if(k>=l.size())return;
   int n=l.get(k);
   if(gear&&n==8)Minecraft.getInstance().gui.setScreen(new D(this));
   else if(gear&&n==13)Minecraft.getInstance().gui.setScreen(new C(this));
   else if(n==15)show(new S(this));
   else if(n==17)Minecraft.getInstance().gui.setScreen(new CloudScreen(this));
   else if(n==18)Minecraft.getInstance().gui.setScreen(new AnimScreen(this));
   else toggle(n);
   save();
  }
  @Override protected void init(){
   for(int i=0;i<4;i++){
    final int k=i;
    hit(x()+6,tabY(i),92,19,()->{tab=k;query="";rebuildWidgets();});
   }
   for(int i=0;i<10;i++){
    final int k=i;
    hit(cx(i)+cw()-48,cy(i),18,ch(),()->act(k,true));
    hit(cx(i),cy(i),cw(),ch(),()->act(k,false));
   }
   hit(x()+w()-26,y()+9,18,18,()->onClose());
   var box=new net.minecraft.client.gui.components.EditBox(font,x()+w()-138,y()+14,100,12,Component.literal("Поиск"));
   box.setBordered(false);
   box.setMaxLength(20);
   box.setValue(query);
   box.setResponder(v->query=v);
   addRenderableWidget(box);
  }
  void icon(GuiGraphicsExtractor g,int i,int px,int py,int c){
   if(i==0){g.fill(px,py,px+8,py+2,c);g.fill(px,py+3,px+5,py+5,c);g.fill(px,py+6,px+7,py+8,c);}
   else if(i==1){g.fill(px+2,py+1,px+6,py+2,c);g.fill(px,py+3,px+2,py+5,c);g.fill(px+6,py+3,px+8,py+5,c);g.fill(px+3,py+3,px+5,py+5,c);g.fill(px+2,py+6,px+6,py+7,c);}
   else if(i==2){for(int q=0;q<6;q++)g.fill(px+7-q,py+q,px+9-q,py+q+1,c);g.fill(px,py+5,px+4,py+6,c);g.fill(px,py+7,px+2,py+9,c);}
   else{g.fill(px+2,py,px+6,py+8,c);g.fill(px,py+2,px+8,py+6,c);}
  }
  @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
   Minecraft mc=Minecraft.getInstance();
   int c=colors[theme],rgb=c&0xFFFFFF,X=x(),Y=y(),W=w(),H=ht();
   int ping=0;
   try{ping=mc.getConnection().getPlayerInfo(mc.player.getUUID()).getLatency();}catch(Exception e){}
   String time=LocalTime.now().format(DateTimeFormatter.ofPattern("HH:mm"));
   String bar="ANORA    "+mc.getFps()+" fps    "+ping+" ms    "+time;
   int bw=font.width(bar)+24,bx=width/2-bw/2;
   box(g,bx,Y-22,bw,18,0xE0101218);
   g.text(font,bar,bx+12,Y-17,0xFFE8EAF2);
   g.text(font,"ANORA",bx+12,Y-17,c);
   box(g,X-1,Y-1,W+2,H+2,0x50FFFFFF);
   box(g,X,Y,W,H,0xE612151D);
   box(g,X+4,Y+4,96,H-8,0x18FFFFFF);
   for(int q=0;q<8;q++)g.fill(X+16-q,Y+11+q,X+17+q,Y+12+q,c);
   g.text(font,"Anora",X+30,Y+12,0xFFFFFFFF);
   box(g,X+8,Y+25,88,23,0x20FFFFFF);
   box(g,X+12,Y+29,15,15,0xFF000000|rgb);
   String nick=mc.getUser().getName();
   g.text(font,nick.isEmpty()?"?":nick.substring(0,1).toUpperCase(),X+17,Y+33,0xFF101218);
   g.text(font,cut(nick,60),X+31,Y+29,0xFFFFFFFF);
   g.text(font,mc.hasSingleplayerServer()?"Одиночная":"Сервер",X+31,Y+38,0xFF8D93A8);
   g.text(font,"Главное",X+10,Y+52,0xFF6F7589);
   g.text(font,"Прочее",X+10,Y+130,0xFF6F7589);
   for(int i=0;i<4;i++){
    int ty=tabY(i);
    boolean on=tab==i&&query.isEmpty();
    boolean hov=mx>=X+6&&mx<X+98&&my>=ty&&my<ty+19;
    if(on){box(g,X+8,ty,88,19,0x40000000|rgb);g.fill(X+6,ty+4,X+8,ty+15,c);}
    else if(hov)box(g,X+8,ty,88,19,0x18FFFFFF);
    icon(g,i,X+14,ty+5,on?c:0xFFA9AFC4);
    g.text(font,tabs[i],X+28,ty+6,on?0xFFFFFFFF:0xFFA9AFC4);
    g.text(font,""+(i<3?tabMap[i].length:6),X+84,ty+6,0xFF6F7589);
   }
   g.text(font,"v0.9",X+10,Y+H-16,0xFF6F7589);
   g.text(font,query.isEmpty()?tabs[tab]:"Поиск",X+110,Y+14,0xFFFFFFFF);
   box(g,X+W-144,Y+9,112,18,0x28FFFFFF);
   if(query.isEmpty())g.text(font,"Поиск...",X+W-138,Y+14,0xFF6F7589);
   g.text(font,"×",X+W-20,Y+14,0xFFFFFFFF);
   g.fill(X+108,Y+33,X+W-8,Y+34,0x20FFFFFF);
   var l=items();
   int total=count(),h=ch();
   for(int i=0;i<total;i++){
    int px=cx(i),py=cy(i),cwd=cw();
    boolean hov=mx>=px&&mx<px+cwd&&my>=py&&my<py+h;
    if(themePage()){
     boolean on=theme==i;
     if(on)box(g,px-1,py-1,cwd+2,h+2,0xFF000000|(colors[i]&0xFFFFFF));
     box(g,px,py,cwd,h,hov?0xFF2A2F3D:0xFF1D212C);
     box(g,px+8,py+h/2-6,12,12,colors[i]);
     g.text(font,themes[i],px+28,py+h/2-4,0xFFFFFFFF);
     continue;
    }
    int n=l.get(i);
    boolean opens=n==15||n==17||n==18;
    boolean on=!opens&&active[n];
    if(on)box(g,px-1,py-1,cwd+2,h+2,0x90000000|rgb);
    box(g,px,py,cwd,h,hov?0xFF2A2F3D:0xFF1D212C);
    int space=cwd-((n==8||n==13)?56:38);
    if(h>=28){
     g.text(font,cut(names[n],space),px+8,py+h/2-9,0xFFFFFFFF);
     g.text(font,cut(desc[n],space),px+8,py+h/2+2,0xFF8D93A8);
    }else g.text(font,cut(names[n],space),px+8,py+h/2-4,0xFFFFFFFF);
    if(opens)g.text(font,">",px+cwd-16,py+h/2-4,c);
    else{
     float goal=on?1f:0f;
     if(first)knob[n]=goal;
     knob[n]+=(goal-knob[n])*0.25f;
     box(g,px+cwd-28,py+h/2-6,22,12,on?(0xFF000000|rgb):0xFF3A4052);
     box(g,px+cwd-26+(int)(knob[n]*10),py+h/2-4,8,8,0xFFFFFFFF);
     if(n==8||n==13)g.text(font,"⚙",px+cwd-43,py+h/2-4,0xFFA9AFC4);
    }
   }
   if(total==0)g.text(font,"Ничего не найдено",X+110,Y+46,0xFF8D93A8);
   first=false;
   super.extractRenderState(g,mx,my,d);
  }'''
m=s.index("static final class M extends Screen")
a=s.index("M(){super(",m)
b=s.index("@Override public void extractRenderState",a)
s=s[:a]+new+s[_end(s,b):]
open(path,"w",encoding="utf-8").write(s)
print("GUI3_OK")
