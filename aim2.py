import re
s=open(path).read()
m=re.search(r'if\(tabMap\[tab\]\[k\]==8\)hit\([^;]+;',s)
assert m,"8-hit not found"
s=s[:m.start()]+'if(tabMap[tab][k]==8)hit(cx(i)+6,cy(i)+ch()-13,cw()-12,11,()->Minecraft.getInstance().gui.setScreen(new A(this)));'+s[m.end():]
m2=re.search(r'if\(n==8\)\{.*?\}',s)
assert m2,"8-draw not found"
s=s[:m2.start()]+'if(n==8){box(g,px+6,py+ch()-12,cw()-12,10,0x40FFFFFF);g.text(font,"Клик",px+(cw()-font.width("Клик"))/2,py+ch()-10,c);}'+s[m2.end():]
r='g.text(font,dsc,px+8,py+18,0xFF8C98AD);'
assert r in s,"desc not found"
s=s.replace(r,'if(n!=8)g.text(font,dsc,px+8,py+18,0xFF8C98AD);')
open(path,'w').write(s)
print("AIM3_OK")
