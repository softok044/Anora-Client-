s=open(path).read()
def r2(a,b):
 global s
 assert a in s,"TSWAP NOT FOUND: "+a[:60]
 s=s.replace(a,b,1)
r2('static KeyMapping menu,swapKey;','static KeyMapping menu;')
r2('static String swap1="totem",swap2="head";','static String swap1="totem",swap2="head";\n static String swapKeyName="F";static int swapKeyCode=70;static boolean swapPrev=false;')
r2('p.setProperty("swap1",swap1);p.setProperty("swap2",swap2);','p.setProperty("swap1",swap1);p.setProperty("swap2",swap2);p.setProperty("swapkey",swapKeyName);')
r2('swap1=p.getProperty("swap1","totem");swap2=p.getProperty("swap2","head");','swap1=p.getProperty("swap1","totem");swap2=p.getProperty("swap2","head");swapKeyName=p.getProperty("swapkey","F");swapKeyCode=keyOf(swapKeyName);')
r2('static void toggle(int i){','static int keyOf(String L){try{return InputConstants.getKey("key.keyboard."+L.toLowerCase()).getValue();}catch(Exception e){return 70;}}\n static void toggle(int i){')
r2('swapKey=new KeyMapping("key.anora.swap",InputConstants.getKey("key.keyboard.f").getValue(),KeyMapping.Category.MISC);','swapKeyCode=keyOf(swapKeyName);')
r2('KeyMappingHelper.registerKeyMapping(swapKey);','')
r2('while(swapKey.consumeClick()){if(active[13])swap(mc);}','boolean sd=InputConstants.isKeyDown(swapKeyCode);if(sd&&!swapPrev&&active[13])swap(mc);swapPrev=sd;')
r2('else toggle(tabMap[tab][k]);save();});}','else toggle(tabMap[tab][k]);save();});if(tabMap[tab][k]==13)hit(cx(i)+cw()-26,cy(i)+3,22,12,()->Minecraft.getInstance().gui.setScreen(new C(this)));}')
r2('g.text(font,tab==3?(on?"Выбрана":"Выбрать"):desc[n],px+8,py+18,0xFF8C98AD);','String dsc=n==13?desc[n]+" ["+swapKeyName+"]":(tab==3?(on?"Выбрана":"Выбрать"):desc[n]);g.text(font,dsc,px+8,py+18,0xFF8C98AD);')
r2('box(g,px+cw()-(on?16:28),py+6,8,8,0xFFFFFFFF);}','box(g,px+cw()-(on?16:28),py+6,8,8,0xFFFFFFFF);if(n==13){int gx=px+cw()-24,gy=py+4;box(g,gx,gy,10,10,0x40FFFFFF);g.fill(gx+4,gy,gx+6,gy+2,c);g.fill(gx+4,gy+8,gx+6,gy+10,c);g.fill(gx,gy+4,gx+2,gy+6,c);g.fill(gx+8,gy+4,gx+10,gy+6,c);g.fill(gx+3,gy+3,gx+7,gy+7,c);}}')
c='''static final class C extends Screen{
 final Screen parent;
 static final String[] ITEMS={"totem","head","ender_pearl","shield","golden_apple","enchanted_golden_apple","golden_carrot","crossbow","bow"};
 static final String[] INAMES={"Тотем","Голова","Эндер-перл","Щит","Гэпл","Чарка","Морковка","Арбалет","Лук"};
 C(Screen p){super(Component.literal("TotemSwap"));parent=p;}
 int w(){return Math.min(300,width-16);}
 int ht(){return 150;}
 int x(){return (width-w())/2;}
 int y(){return (height-ht())/2;}
 void hit(int bx,int by,int bw,int bh,Runnable r){addWidget(Button.builder(Component.literal("Anora"),b->r.run()).bounds(bx,by,bw,bh).build());}
 static int idxOf(String v){for(int i=0;i<ITEMS.length;i++)if(ITEMS[i].equalsIgnoreCase(v))return i;return 0;}
 static String iname(String v){return INAMES[idxOf(v)];}
 static void cycle(int row){
  if(row==0)swap1=ITEMS[(idxOf(swap1)+1)%ITEMS.length];
  else if(row==1)swap2=ITEMS[(idxOf(swap2)+1)%ITEMS.length];
  else{int k="ABCDEFGHIJKLMNOPQRSTUVWXYZ".indexOf(swapKeyName);if(k<0)k=25;swapKeyName=""+(char)('A'+(k+1)%26);swapKeyCode=keyOf(swapKeyName);}
  save();
 }
 @Override protected void init(){
  int ax=x(),ay=y(),aw=w();
  for(int i=0;i<3;i++){final int k=i;hit(ax+10,ay+40+k*30,aw-20,24,()->cycle(k));}
  hit(ax+aw-70,ay+ht()-24,60,18,()->onClose());
 }
 @Override public void onClose(){Minecraft.getInstance().gui.setScreen(parent);}
 @Override public void extractRenderState(GuiGraphicsExtractor g,int mx,int my,float d){
  int ax=x(),ay=y(),aw=w(),ah=ht(),c=colors[theme];
  box(g,ax-1,ay-1,aw+2,ah+2,0x80C8E6FF);box(g,ax,ay,aw,ah,0xEB151D2B);g.fill(ax+8,ay+1,ax+aw-8,ay+2,0x90FFFFFF);
  g.text(font,"TotemSwap",ax+12,ay+10,0xFFF2F3FF);g.text(font,"кликни строку, чтобы сменить",ax+12,ay+24,0xFF8C98AD);
  String[] lab={"Левая рука:","Из инвентаря:","Кнопка:"};
  String[] val={iname(swap1),iname(swap2),swapKeyName};
  for(int i=0;i<3;i++){
   int ry=ay+40+i*30;boolean hov=mx>=ax+10&&mx<ax+aw-10&&my>=ry&&my<ry+24;
   box(g,ax+10,ry,aw-20,24,hov?0x30FFFFFF:0x1EFFFFFF);g.fill(ax+10,ry,ax+12,ry+24,c);
   g.text(font,lab[i],ax+18,ry+8,0xFFA9B4C8);
   g.text(font,val[i],ax+aw-18-font.width(val[i]),ry+8,0xFFFFFFFF);
  }
  box(g,ax+aw-70,ay+ah-24,60,18,0x30FFFFFF);g.text(font,"Назад",ax+aw-40-font.width("Назад")/2,ay+ah-19,0xFFFFFFFF);
 }
}'''
if 'static final class C extends Screen' in s:
 s=s[:s.index('static final class C extends Screen')]
s=s.rstrip()
assert s.endswith('}')
s=s[:-1]+c+'\n}\n'
open(path,'w').write(s)
print("TSWAP_OK")
