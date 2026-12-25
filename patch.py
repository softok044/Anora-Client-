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
m=re.search(r'static boolean\[\] active=\{[^}]+\}',s)
s=s[:m.end()-1]+',false'+s[m.end()-1:]
r('i<14','i<15')
r('j<14','j<15')
r('if(active[2]){','''if(active[14]){
 String h="HP "+(int)Math.ceil(mc.player.getHealth())+" / "+(int)mc.player.getMaxHealth()+"   Голод "+mc.player.getFoodLevel()+"   XP "+mc.player.getXpLevel();
 box(g,7,y,mc.font.width(h)+16,20,0xC0101320);g.text(mc.font,h,15,y+6,second[theme]);y+=25;
 }
 if(active[2]){''')
if 'static final class C extends Screen' in s:
 s=s[:s.index('static final class C extends Screen')]+'}\n'
open(path,'w').write(s)
