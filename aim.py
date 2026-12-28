s=open(path).read()
lines=s.split("\n")
idx=set()
for i,q in enumerate(lines):
 if "Aim" in q or "aim" in q or "active[8]" in q:
  for j in range(max(0,i-4),min(len(lines),i+22)):
   idx.add(j)
for i in sorted(idx):
 print("SRC",i,lines[i][:600])
print("AIM_DEFERRED")
