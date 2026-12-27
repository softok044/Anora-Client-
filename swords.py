s=open(path).read()
T=["..........AAAAAA",".........ABBBBA.","........ABCCDK..",".......ABCCDK...","......ABCCDK....",".....ABCCDK.....","....ABCCDK......","..J.ABCDK.......","..GHBCDK........","..GHCDK.........","..JGWHHHGJ......","...TJGGJJ.......","..TK............","PPT.............","PHP.............","PPP............."]
assert len(T)==16 and all(len(q)==16 for q in T)
COLS=[
 "e8a015 ffe070 1a1a22 3c3438 0a0a10 c8860c f5c84a 6b3d08 fff6d0 101014 8a5208",
 "6ee612 96ff3c ff9ae0 f055c8 d040a8 55d010 90f040 3fa808 c0ff80 ff6ad5 48c00a",
 "e8a31c ffe9a0 0c2468 2a5cb0 06102e b89058 ecd6a8 5e4326 fff8e0 0e1c55 6e5030",
 "e01414 ff6a5a 16242a 4a444c 0c0e12 a01010 e03030 520606 ffb0b0 181418 7a0a0a"]
custom=[]
for k,line in enumerate(COLS):
 pal=dict(zip("ABCDKGHJWTP",line.split()))
 px=[[0,0,0,0] if ch=="." else list(bytes.fromhex(pal[ch]))+[255] for row in T for ch in row]
 for name in ("netherite_sword","diamond_sword"):
  png_write("classes/assets/anora/skins/%s_%d.png"%(name,18+k),16,16,px)
 custom.append("{"+",".join("0x%02x%02x%02x%02x"%(q[3],q[0],q[1],q[2]) for q in px)+"}")
r('static final String[] SKIN_NAMES=','static final int[][] CUSTOM_PX={'+",".join(custom)+'};\n static final String[] SKIN_NAMES=')
r('"Тонк. красн"};','"Тонк. красн","Оникс","Летний","Сапфир","Рубин"};')
r('1,3,2,4};','1,3,2,4,0,0,0,0};')
r('1,1,1,1,1,2,2,2,2};','1,1,1,1,1,2,2,2,2,3,4,5,6};')
r('SKIN_MAX={18,18,','SKIN_MAX={22,22,')
r('int sh=VAR_SHP[v],si=','if(VAR_SHP[v]>=3){int[] cp=CUSTOM_PX[VAR_SHP[v]-3];for(int i=0;i<256;i++){if(cp[i]==0)continue;int px=ox+(i&15)*sc,py=oy+(i>>4)*sc;g.fill(px,py,px+sc,py+sc,cp[i]);}return;}\n  int sh=VAR_SHP[v],si=')
r('"0.7.0"','"0.7.1"')
open(path,'w').write(s)
t=open(meta).read().replace('"0.7.0"','"0.7.1"')
open(meta,'w').write(t)
print("SWORDS_OK")
