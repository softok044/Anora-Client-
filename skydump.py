import os,zipfile
sky_found=False
for sky_root in [os.path.expanduser("~"),os.getcwd()]:
    for sky_dir,sky_dirs,sky_files in os.walk(sky_root):
        for sky_file in sky_files:
            if sky_found or not sky_file.endswith(".jar"):
                continue
            try:
                z=zipfile.ZipFile(os.path.join(sky_dir,sky_file))
                names_list=z.namelist()
            except Exception:
                continue
            shaders=[n for n in names_list if n.startswith("assets/minecraft/shaders/")]
            if not any("/core/" in n for n in shaders):
                continue
            sky_found=True
            print("=====SKY_START=====")
            for n in shaders:
                print("FILE",n)
            for n in shaders:
                base=n.split("/")[-1]
                if "sky" in base or base in ("fog.glsl","globals.glsl","dynamictransforms.glsl","projection.glsl"):
                    print("-----",n)
                    print(z.read(n).decode("utf-8"))
            print("=====SKY_END=====")
if not sky_found:
    print("SKY_NOJAR")
