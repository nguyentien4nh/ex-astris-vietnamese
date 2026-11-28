import os
import UnityPy
from ex_astris_ab import convert_bundle

# Đường dẫn thư mục fonts gốc giải nén từ APK
SRC_AB_DIR = r"D:\Ex Astris Mod\Ex-Astris-v1.3.1-full-apkvision\assets\ab\assets\artres\ui\fonts"
# Đường dẫn thư mục chứa 6 file .ttf bạn vừa lọc
NEW_TTF_DIR = r"D:\Ex Astris Mod\fonts"
# Thư mục xuất ra các file .ttf.ab đã mod (chuẩn Type 5)
OUT_DIR = r"D:\Ex Astris Mod\out_fonts"

MAPPING = {
    "montserrat-regular.ttf.ab": "Montserrat-Regular.ttf",
    "notosanssc-light-small.ttf.ab": "NotoSans-Light.ttf",
    "sourcehansanscn-medium-small.ttf.ab": "NotoSans-Medium.ttf",
    "sourcehansanscn-bold-small.ttf.ab": "NotoSans-Bold.ttf",
    "sourcehansanscn-heavy-small.ttf.ab": "NotoSans-Black.ttf",
    "sourcehanserifcn-heavy-small.ttf.ab": "NotoSerif-Black.ttf",
}

os.makedirs(OUT_DIR, exist_ok=True)
tmp_std = os.path.join(OUT_DIR, "_tmp_std.ab")
tmp_mod = os.path.join(OUT_DIR, "_tmp_mod.ab")

for ab_name, ttf_name in MAPPING.items():
    src_ab = os.path.join(SRC_AB_DIR, ab_name)
    new_ttf = os.path.join(NEW_TTF_DIR, ttf_name)
    out_ab = os.path.join(OUT_DIR, ab_name)

    if not os.path.exists(src_ab) or not os.path.exists(new_ttf):
        print(f"[BỎ QUA] Thiếu file: {ab_name} hoặc {ttf_name}")
        continue

    convert_bundle(src_ab, tmp_std, "decode")

    env = UnityPy.load(tmp_std)
    with open(new_ttf, "rb") as f:
        ttf_bytes = f.read()

    for obj in env.objects:
        if obj.type.name == "Font":
            data = obj.read()
            data.m_FontData = list(ttf_bytes) if isinstance(data.m_FontData, list) else ttf_bytes
            data.save()
            break

    with open(tmp_mod, "wb") as f:
        f.write(env.file.save(packer="lz4"))

    convert_bundle(tmp_mod, out_ab, "encode")
    print(f"[OK] Đã tạo xong: {ab_name}")

for tmp in (tmp_std, tmp_mod):
    if os.path.exists(tmp):
        os.remove(tmp)