s=open(path).read()
i=s.index("static final class M ")
j=s.index("{",i)
d=0
while True:
    if s[j]=="{":
        d+=1
    elif s[j]=="}":
        d-=1
        if d==0:
            break
    j+=1
print("=====M_START=====")
print(s[i:j+1])
print("=====M_END=====")
