import os,re,json,glob,zipfile,subprocess,urllib.request
s=open(path).read()

def one(a,b):
    global s
    n=s.count(a)
    assert n==1,"ANIM found %d: %s"%(n,a[:60])
    s=s.replace(a,b)

JAVA=r'''static int animMode=-1;
 static void animTick(Minecraft mc){
  if(animMode>=0)return;
  try{animMode=Integer.parseInt(Files.readString(file.resolveSibling("anim.txt")).trim());}catch(Exception e){animMode=0;}
  System.setProperty("anora.anim",""+animMode);
 }
 static void animPick(int v){
  animMode=v;
  System.setProperty("anora.anim",""+v);
  try{Files.createDirectories(file.getParent());Files.writeString(file.resolveSibling("anim.txt"),""+v);}catch(Exception e){}
 }
 static final class AnimScreen extends Screen {
  final Screen parent;
  AnimScreen(Screen p){super(Component.literal("Anora"));parent=p;}
  int rowY(int i){return height/2-68+i*24;}
  @Override protected void init(){
   for(int i=0;i<5;i++){
    final int k=i;
    addWidget(Button.builder(Component.literal("Anora"),b->animPick(k)).bounds(width/2-100,rowY(i),200,22).build());
   }
   addWidget(Button.builder(Component.literal("Anora"),b->onClose()).bounds(width/2-50,rowY(5)+4,100,20).build());
  }
  @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
   int c=colors[theme];
   box(g,width/2-110,rowY(0)-24,220,176,0xD0161C2A);
   g.text(font,"Анимация меча",width/2-100,rowY(0)-14,0xFFFFFFFF);
   String[] title={"Обычная","Свайп","Вертушка","Укол","Плавная"};
   for(int i=0;i<5;i++){
    boolean on=animMode==i;
    box(g,width/2-100,rowY(i),200,22,on?(0xC0000000|(c&0xFFFFFF)):0x28FFFFFF);
    g.text(font,title[i],width/2-90,rowY(i)+7,0xFFFFFFFF);
   }
   box(g,width/2-50,rowY(5)+4,100,20,0x40FFFFFF);
   g.text(font,"Назад",width/2-14,rowY(5)+10,0xFFFFFFFF);
  }
  @Override public boolean isPauseScreen(){return false;}
  @Override public void onClose(){Minecraft.getInstance().gui.setScreen(parent);}
 }
 '''

one('static void toggle(int i){',JAVA+'static void toggle(int i){')
one('END_CLIENT_TICK.register(mc->{','END_CLIENT_TICK.register(mc->{animTick(mc);')
one('"FPS Boost","Cloud"};','"FPS Boost","Cloud","Анимации"};')
one('"Выбор неба"};','"Выбор неба","Удар мечом"};')
s,n=re.subn(r'(static boolean\[\] active=\{[^}]*)\};',r'\1,false};',s)
assert n==1,"ANIM active"
one('{4,5,6,7,11,12,15,16,17}','{4,5,6,7,11,12,15,16,17,18}')
one('else if(tabMap[tab][k]==17)','else if(tabMap[tab][k]==18)Minecraft.getInstance().gui.setScreen(new AnimScreen(this));\n     else if(tabMap[tab][k]==17)')
one('if(n!=15&&n!=17){','if(n!=15&&n!=17&&n!=18){')
one('else if(n==15||n==17)g.text(','else if(n==15||n==17||n==18)g.text(')
open(path,"w").write(s)

MIXIN=r'''package dev.anora.mixin;

import com.mojang.blaze3d.vertex.PoseStack;
import net.minecraft.client.Minecraft;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.HumanoidArm;
import org.joml.Quaternionf;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(targets="net.minecraft.client.renderer.FirstPersonHandsAndItemsRenderer")
public class HandMixin {
 @Inject(method="swingArm",at=@At("HEAD"),cancellable=true)
 private void anora$swing(float a,PoseStack p,int side,HumanoidArm arm,CallbackInfo ci){
  String mode=System.getProperty("anora.anim","0");
  if(mode.equals("0"))return;
  var pl=Minecraft.getInstance().player;
  if(pl==null||arm!=pl.getMainArm())return;
  if(!pl.getItemInHand(InteractionHand.MAIN_HAND).getItem().toString().contains("sword"))return;
  float s=(float)Math.sin(a*Math.PI);
  float r=(float)Math.sin(Math.sqrt(a)*Math.PI);
  if(mode.equals("1")){
   p.translate(-side*0.45f*r,0.12f*s,-0.15f*s);
   turn(p,-70f*r,side*45f*s,side*70f*r);
  }else if(mode.equals("2")){
   p.translate(0f,0.15f*s,-0.2f*s);
   turn(p,-360f*a*a*(3f-2f*a),0f,0f);
  }else if(mode.equals("3")){
   p.translate(-side*0.2f*s,0.1f*s,-0.7f*s);
   turn(p,-80f*s,0f,0f);
  }else{
   p.translate(-side*0.2f*s,0.25f*s,-0.1f*s);
   turn(p,-55f*s,side*25f*s,side*35f*s);
  }
  ci.cancel();
 }
 private static void turn(PoseStack p,float x,float y,float z){
  float k=(float)(Math.PI/180.0);
  p.mulPose(new Quaternionf().rotationY(y*k).rotateZ(z*k).rotateX(x*k));
 }
}
'''
classes=os.path.dirname(meta) or "."
os.makedirs("/tmp/anim/dev/anora/mixin",exist_ok=True)
open("/tmp/anim/dev/anora/mixin/HandMixin.java","w").write(MIXIN)
urllib.request.urlretrieve("https://maven.fabricmc.net/net/fabricmc/sponge-mixin/0.17.5+mixin.0.8.7/sponge-mixin-0.17.5+mixin.0.8.7.jar","/tmp/anim/mixin.jar")
cp=glob.glob("deps/**/*.jar",recursive=True)
if not any("org/joml/Quaternionf.class" in zipfile.ZipFile(j).namelist() for j in cp):
    urllib.request.urlretrieve("https://repo1.maven.org/maven2/org/joml/joml/1.10.8/joml-1.10.8.jar","/tmp/anim/joml.jar")
    cp.append("/tmp/anim/joml.jar")
cp.append("/tmp/anim/mixin.jar")
res=subprocess.run(["javac","-proc:none","-encoding","utf-8","-cp",os.pathsep.join(cp),"-d",classes,"/tmp/anim/dev/anora/mixin/HandMixin.java"],capture_output=True,text=True)
print(res.stderr)
assert res.returncode==0,"ANIM mixin compile"

json.dump({"required":False,"package":"dev.anora.mixin","compatibilityLevel":"JAVA_25","client":["HandMixin"],"injectors":{"defaultRequire":0}},open(os.path.join(classes,"anora.mixins.json"),"w"))
info=json.loads(open(meta).read())
info["mixins"]=["anora.mixins.json"]
text=json.dumps(info,ensure_ascii=False)
open(meta,"w").write(text)
print("ANIM_OK")
