import re
s=open(path).read()
for ln in s.split("\n"):
 if ('tabMap[tab][k]==8' in ln or 'n==8' in ln) and len(ln)<700: print("CUR>"+ln.strip()[:220])
def sub(pat,rep,tag,flags=0):
 global s
 s2,n=re.subn(pat,rep,s,flags=flags);print(tag,n);assert n>=1,tag;s=s2
s,n=re.subn(r'if\(tabMap\[tab\]\[k\]==13[^;]*;\s*','',s);print("OLDHIT",n)
sub(r'else toggle\(tabMap\[tab\]\[k\]\);save\(\);}\);',
    'else toggle(tabMap[tab][k]);save();});if(tabMap[tab][k]==13||tabMap[tab][k]==8)hit(cx(i)+cw()-38,cy(i)+ch()-16,34,14,()->Minecraft.getInstance().gui.setScreen(tabMap[tab][k]==13?new C(this):new D(this)));',
    "HIT")
sub(r'if\(n==13(?:\|\|n==8)?\)\{int gx=.*?c\);\}\}',
    'if(n==13){int gx=px+cw()-14,gy=py+ch()-12;box(g,gx,gy,10,10,0x40FFFFFF);g.fill(gx+4,gy,gx+6,gy+2,c);g.fill(gx+4,gy+8,gx+6,gy+10,c);g.fill(gx,gy+4,gx+2,gy+6,c);g.fill(gx+8,gy+4,gx+10,gy+6,c);g.fill(gx+3,gy+3,gx+7,gy+7,c);}if(n==8){box(g,px+cw()-36,py+ch()-14,32,12,0xC0000000|rgb);g.text(font,"Клик",px+cw()-31,py+ch()-11,0xFFFFFFFF);}}',
    "RENDER",re.S)
open(path,'w').write(s)
print("AIM2_OK")
