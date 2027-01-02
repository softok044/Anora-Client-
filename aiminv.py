s=open(path,encoding="utf-8").read()
s=s.replace("if(!e.isAlive()||e.isInvisible())continue;","if(!e.isAlive())continue;")
open(path,"w",encoding="utf-8").write(s)
print("AIM_INV_OK")
