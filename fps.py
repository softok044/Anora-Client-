s=open(path).read()
def r3(a,b):
 global s
 assert a in s,"FPS NOT FOUND: "+a[:60]
 s=s.replace(a,b,1)
r3('"Health HUD","Индикация"};','"Health HUD","Индикация","FPS Boost"};')
r3('"HP и голод","Скины предметов"};','"HP и голод","Скины предметов","Лёгкая графика"};')
r3('{4,5,6,7,11,12,15}','{4,5,6,7,11,12,15,16}')
a=s.index('static boolean[] active={');b=s.index('}',a)
s=s[:b]+',false'+s[b:]
r3('i<16;i++)p.setProperty','i<17;i++)p.setProperty')
r3('j<16','j<17')
java=r'''static final String[][] FPS={{"renderDistance","6"},{"simulationDistance","5"},{"cloudStatus","OFF"},{"particles","MINIMAL"},{"entityShadows","false"},{"entityDistanceScaling","0.75"},{"biomeBlendRadius","0"},{"ambientOcclusion","false"},{"enableVsync","false"},{"framerateLimit","260"}};
 static void fpsBoost(boolean on){
  var o=Minecraft.getInstance().options;var bk=file.resolveSibling("fps.properties");var p=new Properties();
  try{if(Files.exists(bk))try(var in=Files.newInputStream(bk)){p.load(in);}}catch(Exception e){}
  for(String[] f:FPS){
   try{
    Object opt=o.getClass().getMethod(f[0]).invoke(o);
    Object cur=opt.getClass().getMethod("get").invoke(opt);
    if(on&&!p.containsKey(f[0]))p.setProperty(f[0],cur instanceof Enum<?> en?en.name():cur.toString());
    String v=on?f[1]:p.getProperty(f[0]);if(v==null)continue;
    Object nv=null;
    if(cur instanceof Integer)nv=Integer.valueOf(v);
    else if(cur instanceof Double)nv=Double.valueOf(v);
    else if(cur instanceof Boolean)nv=Boolean.valueOf(v);
    else if(cur instanceof Enum<?> en){for(Object c:en.getDeclaringClass().getEnumConstants())if(((Enum<?>)c).name().equals(v))nv=c;}
    if(nv!=null)opt.getClass().getMethod("set",Object.class).invoke(opt,nv);
   }catch(Exception e){System.out.println("ANORA_FPS skip "+f[0]+" "+e);}
  }
  try{if(on){Files.createDirectories(bk.getParent());try(var out=Files.newOutputStream(bk)){p.store(out,"Anora FPS");}}else Files.deleteIfExists(bk);}catch(Exception e){}
  o.save();
 }
 static void toggle(int i){'''
r3('static void toggle(int i){',java)
r3('active[i]=!active[i];','active[i]=!active[i];\n   if(i==16)fpsBoost(active[16]);')
open(path,'w').write(s)
print("FPS_OK")
