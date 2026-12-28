import re
s=open(path).read()
def one(a,b):
 global s
 n=s.count(a)
 assert n==1,"AIM2 found %d: %s"%(n,a[:60])
 s=s.replace(a,b)
s,n=re.subn(r'if\(tabMap\[tab\]\[k\]==13\|\|tabMap\[tab\]\[k\]==8\)hit\(.*?new D\(this\)\)\);','',s)
assert n==1,"AIM2 old hit: %d"%n
one('for(int i=0;i<count();i++){final int k=i;hit(cx(i),cy(i),cw(),ch(),',
    'for(int i=0;i<count();i++){final int k=i;if(tab!=3&&tabMap[tab][k]==8)hit(cx(i)+cw()-38,cy(i)+17,32,12,()->Minecraft.getInstance().gui.setScreen(new D(this)));if(tab!=3&&tabMap[tab][k]==13)hit(cx(i)+cw()-16,cy(i)+ch()-12,14,10,()->Minecraft.getInstance().gui.setScreen(new C(this)));hit(cx(i),cy(i),cw(),ch(),')
one('if(n==13||n==8){int gx','if(n==8){box(g,px+cw()-38,py+17,32,12,0xC0000000|(c&0xFFFFFF));g.text(font,"Клик",px+cw()-32,py+19,0xFFFFFFFF);}if(n==13){int gx')
one('g.text(font,dsc,px+8,py+18,0xFF8C98AD);','if(n!=8)g.text(font,dsc,px+8,py+18,0xFF8C98AD);')
open(path,'w').write(s)
print("AIM2_OK")
