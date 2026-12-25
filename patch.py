import re
path="src/dev/anora/AnoraClient.java"
s=open(path).read()
def r(a,b):
 global s
 assert a in s, "NOT FOUND: "+a
 s=s.replace(a,b,1)
r('hit(cx(i),cy(i),cw()-24,ch(),()->{toggle(13);save();});','hit(cx(i),cy(i),cw(),ch(),()->{if(tab==3)theme=k;else toggle(tabMap[tab][k]);save();});')
r('hit(cx(i)+cw()-24,cy(i),24,ch(),()->{Minecraft.getInstance().setScreen(new C(this));});','')
r('if(tab==2&&n==13){','if(false){')
r('"TotemSwap"};','"TotemSwap","Health HUD"};')
r('"Тотем/сфера: F"};','"Тотем/сфера: F","HP и голод"};')
r('{{0,1,2,3,9,10}','{{0,1,2,3,9,10,14}')
r('int w(){return Math.min(360,width-16);}','int w(){return Math.min(384,width-16);}')
r('int ht(){return Math.min(190,height-16);}','int ht(){return Math.min(252,height-16);}')
r('int ch(){return (ht()-44)/3;}','int ch(){return (ht()-44)/4;}')
m=re.search(r'static boolean\[\] active=\{[^}]+\}',s)
s=s[:m.end()-1]+',false'+s[m.end()-1:]
r('i<14','i<15')
r('j<14','j<15')
r('if(active[2]){','''if(active[14]){
 int food=20,xp=0;
 try{
  for(var mm:mc.player.getClass().getMethods()){
   if(mm.getParameterCount()!=0||(mm.getReturnType()!=int.class&&mm.getReturnType()!=Integer.class))continue;
   String n=mm.getName().toLowerCase();
   try{
    if(n.contains("foodlevel")||n.contains("hungerlevel")||n.equals("hunger")||n.equals("gethunger"))food=((Number)mm.invoke(mc.player)).intValue();
    else if(n.contains("xplevel")||n.contains("experiencelevel")||n.equals("getlevel")||n.equals("level"))xp=((Number)mm.invoke(mc.player)).intValue();
   }catch(Exception ignored){}
  }
  try{
   Object hm=mc.player.getClass().getMethod("getHungerManager").invoke(mc.player);
   for(var mm:hm.getClass().getMethods()){
    if(mm.getParameterCount()==0&&(mm.getReturnType()==int.class||mm.getReturnType()==Integer.class)&&(mm.getName().toLowerCase().contains("foodlevel")||mm.getName().toLowerCase().contains("hunger"))){try{food=((Number)mm.invoke(hm)).intValue();}catch(Exception ignored){}}
   }
  }catch(Exception ignored){}
 }catch(Exception ignored){}
 String h="HP "+(int)Math.ceil(mc.player.getHealth())+" / "+(int)mc.player.getMaxHealth()+"   Голод "+food+"   XP "+xp;
 box(g,7,y,mc.font.width(h)+16,20,0xC0101320);g.text(mc.font,h,15,y+6,second[theme]);y+=25;
 }
 if(active[2]){''')
r('box(g,ax-1,ay-1,w()+2,ht()+2,0x60FFFFFF);box(g,ax,ay,w(),ht(),0xD0141824);','box(g,ax-2,ay-2,w()+4,ht()+4,0x40000000|(c&0x00FFFFFF));box(g,ax,ay,w(),ht(),0xC10F141F);g.fill(ax+10,ay+3,w()-20,2,c);g.fill(ax+10,ay+ht()-4,w()-20,1,0x60000000|(c&0x00FFFFFF));')
r('box(g,ax+4,ay+4,82,ht()-8,0x20FFFFFF);','box(g,ax+4,ay+4,82,ht()-8,0x14FFFFFF);g.fill(ax+85,ay+10,1,ht()-20,0x50000000|(c&0x00FFFFFF));')
r('g.text(font,"ANORA",ax+14,ay+14,c);','g.text(font,"ANORA",ax+14,ay+14,0xFFFFFFFF);g.text(font,"0.6.8",ax+14,ay+27,c);')
r('g.text(font,tab==0?"Элементы HUD":(tab==1?"Визуал":(tab==2?"Боевые функции":"Цветовая тема")),ax+94,ay+12,0xFFF2F3FF);','g.text(font,tab==0?"Элементы HUD":(tab==1?"Визуал":(tab==2?"Боевые функции":"Цветовая тема")),ax+94,ay+12,0xFFF2F3FF);g.text(font,"Выбери вкладку слева",ax+94,ay+24,0xFF828B9E);')
r('box(g,ax+w()-28,ay+6,22,20,0x30FFFFFF);g.text(font,"X",ax+w()-20,ay+12,0xFFFFFFFF);','box(g,ax+w()-28,ay+6,22,20,(mx>=ax+w()-28&&mx<ax+w()&&my>=ay+6&&my<ay+26)?0x60FF5555:0x30FFFFFF);g.text(font,"X",ax+w()-20,ay+12,0xFFFFFFFF);')
r('box(g,px,py,cw(),ch(),on?0xF0262B40:0xF01D2130);','box(g,px,py,cw(),ch(),on?0xE8303A5E:0xB01A2133);g.fill(px+6,py+2,cw()-12,1,0x40FFFFFF);')
r('box(g,7,y,mc.font.width(l)+16,21,0xC0101320);','box(g,7,y,mc.font.width(l)+16,21,0xB00E121C);g.fill(7,y,mc.font.width(l)+16,1,0x50FFFFFF);')
r('box(g,7,y,mc.font.width(t)+16,20,0xC0101320);','box(g,7,y,mc.font.width(t)+16,20,0xB00E121C);g.fill(7,y,mc.font.width(t)+16,1,0x50FFFFFF);')
r('box(g,7,y,mc.font.width(h)+16,20,0xC0101320);','box(g,7,y,mc.font.width(h)+16,20,0xB00E121C);g.fill(7,y,mc.font.width(h)+16,1,0x50FFFFFF);')
if 'static final class C extends Screen' in s:
 s=s[:s.index('static final class C extends Screen')]+'}\n'
open(path,'w').write(s)
