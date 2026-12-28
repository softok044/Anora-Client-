import re
s=open(path).read()
m=re.search(r'if\(tabMap\[tab\]\[k\]==8\).*?;',s)
if not m:
    for i,l in enumerate(s.split("\n")):
        if "==8" in l: print("L",i,l)
    raise SystemExit(1)
print("HIT-BEFORE:",m.group(0)[:150])
s=s[:m.start()]+'if(tabMap[tab][k]==8)hit(cx(i)+6,cy(i)+ch()-13,cw()-12,11,()->Minecraft.getInstance().gui.setScreen(new A(this)));'+s[m.end():]
m2=re.search(r'if\(n==8\)\s*\{[^{}]*\}',s)
if m2:
    print("DRAW-BEFORE:",m2.group(0)[:150])
    s=s[:m2.start()]+'if(n==8){box(g,px+6,py+ch()-12,cw()-12,10,0x40FFFFFF);g.text(font,"Клик",px+(cw()-font.width("Клик"))/2,py+ch()-10,c);}'+s[m2.end():]
else:
    for i,l in enumerate(s.split("\n")):
        if "n==8" in l: print("L",i,l)
m3=re.search(r'g\.text\(font,dsc,px\+8,py\+18,0xFF8C98AD\);',s)
if m3:
    s=s[:m3.start()]+'if(n!=8)g.text(font,dsc,px+8,py+18,0xFF8C98AD);'+s[m3.end():]
open(path,'w').write(s)
print("AIM3_OK")
