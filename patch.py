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
r('int ht(){return Math.min(190,height-16);}','int ht(){return Math.min(232,height-16);}')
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
if 'static final class C extends Screen' in s:
 s=s[:s.index('static final class C extends Screen')]+'}\n'
open(path,'w').write(s)
