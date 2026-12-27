import glob,subprocess
L=open(path).read().split("\n")
keys=("swap","consumeclick","keymapping","glfw","inputconstants")
show=set()
for i,q in enumerate(L):
 if len(q)<600 and any(k in q.lower() for k in keys):
  show.update(range(max(0,i-2),min(len(L),i+8)))
for i in sorted(show):
 if len(L[i])<600: print("SRC",i,L[i])
cp=":".join(glob.glob("deps/**/*.jar",recursive=True))
out=subprocess.run(["javap","-cp",cp,"com.mojang.blaze3d.platform.InputConstants"],capture_output=True,text=True).stdout
for q in out.splitlines():
 if "isKeyDown" in q or "getKey(" in q: print("API",q.strip())
