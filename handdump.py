import glob,zipfile,subprocess,urllib.request
print("=====HAND2_START=====")
for jar in glob.glob("deps/**/*.jar",recursive=True):
    z=zipfile.ZipFile(jar)
    for n in z.namelist():
        if not n.startswith("net/minecraft/client/renderer/") or not n.endswith(".class") or "$" in n or "/layers/" in n:
            continue
        data=z.read(n)
        if b"InteractionHand" in data and b"PoseStack" in data:
            name=n[:-6].replace("/",".")
            print("CLASS",name)
            out=subprocess.run(["javap","-p","-classpath",jar,name],capture_output=True,text=True).stdout
            for line in out.splitlines():
                if "(" in line and ("PoseStack" in line or "InteractionHand" in line or "HumanoidArm" in line):
                    print(line)
try:
    url="https://maven.fabricmc.net/net/fabricmc/sponge-mixin/maven-metadata.xml"
    text=urllib.request.urlopen(url,timeout=20).read().decode()
    for line in text.splitlines()[-12:]:
        print("MIXIN_META",line.strip())
except Exception as e:
    print("MIXIN_ERR",e)
print("=====HAND2_END=====")
