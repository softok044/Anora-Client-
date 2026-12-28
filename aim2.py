s=open(path).read()
def r(a,b):
 global s
 assert a in s,"NOT FOUND: "+a[:70]
 s=s.replace(a,b,1)
r('if(tabMap[tab][k]==8)hit(cx(i)+cw()-16,cy(i)+ch()-12,14,10,()->Minecraft.getInstance().gui.setScreen(new A(this)));',
  'if(tabMap[tab][k]==8)hit(cx(i)+cw()-42,cy(i)+ch()-13,36,11,()->Minecraft.getInstance().gui.setScreen(new A(this)));')
r('if(n==8){int gx=px+cw()-14,gy=py+ch()-12;box(g,gx,gy,10,10,0x40FFFFFF);g.fill(gx+4,gy+1,gx+6,gy+9,c);g.fill(gx+1,gy+4,gx+9,gy+6,c);g.fill(gx+3,gy+3,gx+7,gy+7,0xFFFFFFFF);}',
  'if(n==8){box(g,px+cw()-41,py+ch()-12,34,10,0x40FFFFFF);g.text(font,"Клик",px+cw()-37,py+ch()-10,c);}')
open(path,'w').write(s)
print("AIM2_OK")
