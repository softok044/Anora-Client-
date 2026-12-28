import re
s=open(path).read()
s,n=re.subn(r'save\(\);\}\);if\(tabMap\[tab\]\[k\]==13[^;]*;','save();});',s)
print("STRIP_GEAR_HIT",n)
a='else toggle(tabMap[tab][k]);save();});'
assert a in s,"ANCHOR NOT FOUND"
add='else if(tabMap[tab][k]==13)hit(cx(i)+cw()-16,cy(i)+ch()-12,14,10,()->Minecraft.getInstance().gui.setScreen(new C(this)));else if(tabMap[tab][k]==8)hit(cx(i)+cw()-38,cy(i)+ch()-16,34,14,()->Minecraft.getInstance().gui.setScreen(new D(this)));'
s=s.replace(a,a+add,1);print("HIT_ADDED")
s,n=re.subn(r'if\(n==13(?:%s)?\)\{int gx' % re.escape('||n==8'),'if(n==13){int gx',s)
print("GEAR_PATTERN",n)
c='g.fill(gx+3,gy+3,gx+7,gy+7,c);}}'
assert c in s,"RENDER_END NOT FOUND"
s=s.replace(c,'g.fill(gx+3,gy+3,gx+7,gy+7,c);}if(n==8){box(g,px+cw()-36,py+ch()-14,32,12,0xC0000000|rgb);g.text(font,"Клик",px+cw()-31,py+ch()-11,0xFFFFFFFF);}}',1)
print("RENDER_OK")
open(path,'w').write(s)
print("AIM2_OK")
