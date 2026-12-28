s=open(path).read()
lines=s.split("\n")
hi=[i for i,l in enumerate(lines) if "==13)|tabMap[tab][k]==8?hit(" in l]
assert len(hi)==1, "hit line not found: %s" % hi
i=hi[0]
print("BEFORE-HIT:",lines[i][:160])
lines[i]='for(int i=0;i<count();i++){final int k=i;hit(cx(i),cy(i),cw(),ch(),()->{if(tab==3)theme=k;else if(tabMap[tab][k]==15)show(new S(this));else toggle(tabMap[tab][k]);save();});if(tabMap[tab][k]==13)hit(cx(i)+cw()-16,cy(i)+ch()-12,14,10,()->Minecraft.getInstance().gui.setScreen(new C(this)));if(tabMap[tab][k]==8)hit(cx(i)+6,cy(i)+ch()-13,cw()-12,11,()->Minecraft.getInstance().gui.setScreen(new D(this)));}'
print("AFTER-HIT:",lines[i][:160])
di=[i for i,l in enumerate(lines) if "if(n==13)|n==8?{" in l]
assert len(di)==1, "draw line not found: %s" % di
i=di[0]
print("BEFORE-DRAW:",lines[i][:160])
lines[i]='else{box(g,px+cw()-30,py+4,24,12,on?c:0xFF34415E);box(g,px+cw()-(on?16:28),py+6,8,8,0xFFFFFFFF);}if(n==13){int gx=px+cw()-14,gy=py+ch()-12;box(g,gx,gy,10,10,0x40FFFFFF);g.fill(gx+4,gy,gx+6,gy+2,c);g.fill(gx+4,gy+8,gx+6,gy+10,c);g.fill(gx,gy+4,gx+2,gy+6,c);g.fill(gx+8,gy+4,gx+10,gy+6,c);g.fill(gx+3,gy+3,gx+7,gy+7,c);}if(n==8){box(g,px+6,py+ch()-12,cw()-12,10,0x40FFFFFF);g.text(font,"Клик",px+(cw()-font.width("Клик"))/2,py+ch()-10,c);}'
print("AFTER-DRAW:",lines[i][:160])
s="\n".join(lines)
old="g.text(font,dsc,px+8,py+18,0xFF8C98AD);"
assert old in s, "desc text not found"
s=s.replace(old,"if(n!=8)g.text(font,dsc,px+8,py+18,0xFF8C98AD);")
open(path,'w').write(s)
print("AIM3_OK")    
