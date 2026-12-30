import os
sky_file=os.path.join(os.path.dirname(meta) or ".","assets","minecraft","shaders","core","sky.fsh")
code=open(sky_file).read()
a="#include <minecraft:dynamictransforms.glsl>\n"
b="    float warp = fbm("
assert code.count(a)==1,"MOVE no include"
assert code.count(b)==1,"MOVE no warp"
code=code.replace(a,a+"#include <minecraft:globals.glsl>\n")
code=code.replace(b,"    float turn = GameTime * 6.2831853;\n    q += vec2(cos(turn), sin(turn)) * 12.0;\n"+b)
open(sky_file,"w").write(code)
print("MOVE_OK")
