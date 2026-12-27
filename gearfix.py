s=open(path).read()
def r(a,b):
 global s
 assert a in s,"GEAR NOT FOUND: "+a[:60]
 s=s.replace(a,b,1)
r('if(tabMap[tab][k]==13)hit(cx(i)+cw()-26,cy(i)+3,22,12,()->Minecraft.getInstance().gui.setScreen(new C(this)));',
  'if(tabMap[tab][k]==13)hit(cx(i)+cw()-16,cy(i)+ch()-12,14,10,()->Minecraft.getInstance().gui.setScreen(new C(this)));')
r('if(n==13){int gx=px+cw()-24,gy=py+4;',
  'if(n==13){int gx=px+cw()-14,gy=py+ch()-12;')
open(path,'w').write(s)
print("GEAR_OK")
