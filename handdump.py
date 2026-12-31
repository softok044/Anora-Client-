import glob,zipfile,subprocess
print("=====HAND_START=====")
mixin=False
for jar in glob.glob("deps/**/*.jar",recursive=True):
    for n in zipfile.ZipFile(jar).namelist():
        if n=="org/spongepowered/asm/mixin/Mixin.class":
            mixin=True
            print("MIXIN_JAR",jar)
        if n.startswith("net/minecraft/client/") and n.endswith(".class") and "$" not in n and ("ItemInHand" in n or "HandRenderer" in n):
            name=n[:-6].replace("/",".")
            print("CLASS",name)
            print(subprocess.run(["javap","-p","-classpath",jar,name],capture_output=True,text=True).stdout)
if not mixin:
    print("MIXIN_NONE")
print("=====HAND_END=====")
