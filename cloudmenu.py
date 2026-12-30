import os,re
s=open(path).read()
sky_file=os.path.join(os.path.dirname(meta) or ".","assets","minecraft","shaders","core","sky.fsh")
f=open(sky_file).read()

def one(text,a,b):
    n=text.count(a)
    assert n==1,"CLOUD found %d: %s"%(n,a[:60])
    return text.replace(a,b)

JAVA=r'''static int cloudSky=-1;
 static boolean cloudOk=true;
 static void cloudSet(int v){
  try{
   Object o=Minecraft.getInstance().options;
   Object opt=o.getClass().getMethod("menuBackgroundBlurriness").invoke(o);
   opt.getClass().getMethod("set",Object.class).invoke(opt,Integer.valueOf(v));
   cloudOk=true;
  }catch(Exception e){cloudOk=false;}
 }
 static void cloudTick(Minecraft mc){
  if(cloudSky>=0)return;
  try{cloudSky=Integer.parseInt(Files.readString(file.resolveSibling("cloud.txt")).trim());}catch(Exception e){cloudSky=0;}
  if(cloudSky>0)cloudSet(cloudSky);
 }
 static void cloudPick(int v){
  cloudSky=v;
  cloudSet(v==0?5:v);
  try{Files.createDirectories(file.getParent());Files.writeString(file.resolveSibling("cloud.txt"),""+v);}catch(Exception e){}
 }
 static final class CloudScreen extends Screen {
  final Screen parent;
  CloudScreen(Screen p){super(Component.literal("Anora"));parent=p;}
  int cardX(int i){return width/2-154+i*104;}
  int cardY(){return height/2-45;}
  @Override protected void init(){
   for(int i=0;i<3;i++){
    final int k=i;
    addWidget(Button.builder(Component.literal("Anora"),b->cloudPick(k)).bounds(cardX(i),cardY(),100,90).build());
   }
   addWidget(Button.builder(Component.literal("Anora"),b->onClose()).bounds(width/2-50,cardY()+100,100,20).build());
  }
  @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
   int c=colors[theme],py=cardY();
   box(g,width/2-164,py-32,328,162,0xD0161C2A);
   g.text(font,"Cloud: выбери небо",width/2-154,py-20,0xFFFFFFFF);
   String[] title={"Авто","Гроза","Рябь"};
   int[] back={0xFF4A86D8,0xFF3D4766,0xFF99A8CC};
   int[] cloud={0xFFF4F1EA,0xFF8E99BA,0xFFEDEEE8};
   for(int i=0;i<3;i++){
    int px=cardX(i);
    boolean on=cloudSky==i;
    if(on)box(g,px-2,py-2,104,94,c);
    box(g,px,py,100,90,back[i]);
    if(i==2){
     for(int r=0;r<5;r++)for(int q=0;q<5;q++)g.fill(px+6+q*18+(r%2)*6,py+8+r*10,px+17+q*18+(r%2)*6,py+11+r*10,cloud[i]);
    }else{
     g.fill(px+10,py+12,px+62,py+20,cloud[i]);
     g.fill(px+36,py+28,px+92,py+38,cloud[i]);
     g.fill(px+8,py+46,px+54,py+53,cloud[i]);
    }
    g.fill(px,py+66,px+100,py+90,0xB0000000);
    g.text(font,title[i],px+8,py+74,on?c:0xFFFFFFFF);
   }
   box(g,width/2-50,py+100,100,20,0x40FFFFFF);
   g.text(font,"Назад",width/2-14,py+106,0xFFFFFFFF);
   if(!cloudOk)g.text(font,"Не переключилось",width/2+30,py-20,0xFFFF7070);
  }
  @Override public boolean isPauseScreen(){return false;}
  @Override public void onClose(){Minecraft.getInstance().gui.setScreen(parent);}
 }
 '''

s=one(s,'static void toggle(int i){',JAVA+'static void toggle(int i){')
s=one(s,'END_CLIENT_TICK.register(mc->{','END_CLIENT_TICK.register(mc->{cloudTick(mc);')
s=one(s,'"Индикация","FPS Boost"};','"Индикация","FPS Boost","Cloud"};')
s=one(s,'"Лёгкая графика"};','"Лёгкая графика","Выбор неба"};')
s,n=re.subn(r'(static boolean\[\] active=\{[^}]*)\};',r'\1,false};',s)
assert n==1,"CLOUD active"
s=one(s,'{4,5,6,7,11,12,15,16}','{4,5,6,7,11,12,15,16,17}')
s=one(s,'int ch(){return Math.max(26,Math.min(34,(ht()-62)/4-4));}','int ch(){return Math.max(24,Math.min(34,(ht()-48)/Math.max(4,(count()+1)/2)-4));}')
s=one(s,'else if(tabMap[tab][k]==15)show(new S(this));','else if(tabMap[tab][k]==15)show(new S(this));\n     else if(tabMap[tab][k]==17)Minecraft.getInstance().gui.setScreen(new CloudScreen(this));')
s=one(s,'for(int n:tabMap[tab])if(n!=15){','for(int n:tabMap[tab])if(n!=15&&n!=17){')
s=one(s,'else if(n==15)g.text(','else if(n==15||n==17)g.text(')

COVER=r'''vec3 coverSky(vec3 dir, vec3 base) {
    float turn = GameTime * 6.2831853;
    vec2 drift = vec2(cos(turn), sin(turn));
    vec2 q = dir.xz / (dir.y + 0.15);
    float lum = dot(ColorModulator.rgb, vec3(0.299, 0.587, 0.114));
    float light = 0.25 + 0.75 * smoothstep(0.03, 0.5, lum);
    vec3 col;
    if (MenuBlurRadius == 1) {
        vec2 p = q * vec2(0.6, 1.6) + drift * 12.0;
        float w = fbm(p * 0.8);
        float n = fbm(p * 1.3 + vec2(w * 1.6, w));
        col = mix(vec3(0.23, 0.26, 0.39), vec3(0.38, 0.43, 0.58), smoothstep(0.30, 0.52, n));
        col = mix(col, vec3(0.62, 0.68, 0.83), smoothstep(0.52, 0.76, n));
    } else {
        vec2 p = q * 3.0 + drift * 14.0;
        vec2 w = vec2(fbm(p), fbm(p + vec2(5.2, 1.3)));
        float n = fbm(p * 1.2 + w * 2.2);
        float vein = 1.0 - smoothstep(0.0, 0.11, abs(n - 0.47));
        float area = smoothstep(0.28, 0.55, fbm(q * 0.7 + drift * 3.0));
        col = mix(vec3(0.58, 0.65, 0.80), vec3(0.93, 0.93, 0.89), vein * area);
    }
    return mix(base, col * light, smoothstep(0.02, 0.2, dir.y));
}

'''

f=one(f,'void main() {',COVER+'void main() {')
f=one(f,'    vec2 q = dir.xz / (dir.y + 0.12)','    if (MenuBlurRadius == 1 || MenuBlurRadius == 2) {\n        fragColor = vec4(coverSky(dir, base.rgb), base.a);\n        return;\n    }\n    vec2 q = dir.xz / (dir.y + 0.12)')

open(path,"w").write(s)
open(sky_file,"w").write(f)
print("CLOUD_OK")
