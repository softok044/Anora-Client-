import os
VSH=r'''#version 330
#extension GL_ARB_separate_shader_objects : require

#include <minecraft:fog.glsl>
#include <minecraft:dynamictransforms.glsl>
#include <minecraft:projection.glsl>

layout(location = 0) in vec3 Position;

layout(location = 0) out float sphericalVertexDistance;
layout(location = 1) out float cylindricalVertexDistance;
layout(location = 2) out vec3 skyPos;

void main() {
    gl_Position = ProjMat * ModelViewMat * vec4(Position, 1.0);
    sphericalVertexDistance = fog_spherical_distance(Position);
    cylindricalVertexDistance = fog_cylindrical_distance(Position);
    skyPos = Position;
}
'''
FSH=r'''#version 330
#extension GL_ARB_separate_shader_objects : require

#include <minecraft:fog.glsl>
#include <minecraft:dynamictransforms.glsl>

layout(location = 0) in float sphericalVertexDistance;
layout(location = 1) in float cylindricalVertexDistance;
layout(location = 2) in vec3 skyPos;

layout(location = 0) out vec4 fragColor;

float hash(vec2 p) {
    vec3 p3 = fract(vec3(p.xyx) * 0.1031);
    p3 += dot(p3, p3.yzx + 33.33);
    return fract((p3.x + p3.y) * p3.z);
}

float noise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    float a = mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x);
    float b = mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x);
    return mix(a, b, f.y);
}

float fbm(vec2 p) {
    float v = 0.0;
    float a = 0.5;
    for (int i = 0; i < 4; i++) {
        v += a * noise(p);
        p = p * 2.03 + vec2(17.1, 9.2);
        a *= 0.5;
    }
    return v;
}

void main() {
    vec4 base = apply_fog(ColorModulator, sphericalVertexDistance, cylindricalVertexDistance, 0.0, FogSkyEnd, FogSkyEnd, FogSkyEnd, FogColor);
    vec3 dir = normalize(skyPos);
    if (dir.y <= 0.02) {
        fragColor = base;
        return;
    }
    vec2 q = dir.xz / (dir.y + 0.12) * vec2(0.8, 1.7);
    float warp = fbm(q * 0.9 + vec2(3.7, 1.3));
    float n = fbm(q * 1.4 + vec2(warp * 1.8, warp * 1.2));

    vec3 s = ColorModulator.rgb;
    float lum = dot(s, vec3(0.299, 0.587, 0.114));
    float hi = max(max(s.r, s.g), s.b);
    float lo = min(min(s.r, s.g), s.b);
    float sat = (hi - lo) / max(hi, 0.001);
    float day = smoothstep(0.03, 0.5, lum);
    float storm = (1.0 - smoothstep(0.22, 0.45, sat)) * smoothstep(0.06, 0.2, lum);
    float warm = clamp((FogColor.r - FogColor.b) * 2.5, 0.0, 1.0);

    float cover = smoothstep(mix(0.42, 0.22, storm), mix(0.72, 0.6, storm), n);
    float thick = smoothstep(0.5, 0.8, n);

    vec3 light = mix(vec3(0.13, 0.10, 0.22), vec3(1.0, 0.97, 0.92), day);
    vec3 shade = mix(vec3(0.05, 0.04, 0.11), vec3(0.70, 0.76, 0.86), day);
    light = mix(light, vec3(1.0, 0.55, 0.40), warm);
    shade = mix(shade, vec3(0.45, 0.22, 0.36), warm);
    light = mix(light, vec3(0.58, 0.64, 0.80) * (0.3 + 0.7 * day), storm);
    shade = mix(shade, vec3(0.22, 0.25, 0.37) * (0.3 + 0.7 * day), storm);

    vec3 cloud = mix(light, shade, thick);
    vec3 sky = base.rgb * mix(vec3(1.0), vec3(0.55, 0.72, 0.98), day * (1.0 - storm) * smoothstep(0.15, 0.9, dir.y));
    float amount = cover * smoothstep(0.02, 0.22, dir.y) * 0.92;
    fragColor = vec4(mix(sky, cloud, amount), base.a);
}
'''
folder=os.path.join(os.path.dirname(meta) or ".","assets","minecraft","shaders","core")
os.makedirs(folder,exist_ok=True)
open(os.path.join(folder,"sky.vsh"),"w").write(VSH)
open(os.path.join(folder,"sky.fsh"),"w").write(FSH)
print("CLOUDS_OK")
