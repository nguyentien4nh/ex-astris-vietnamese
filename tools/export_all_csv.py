import os
import UnityPy

IN_STD_AB = r"D:\Ex Astris Mod\localizationtext_std.ab"
OUT_CSV_DIR = r"D:\Ex Astris Mod\csv_work"

os.makedirs(OUT_CSV_DIR, exist_ok=True)
env = UnityPy.load(IN_STD_AB)

count = 0
for obj in env.objects:
    if obj.type.name == "TextAsset":
        data = obj.read()
        out_path = os.path.join(OUT_CSV_DIR, f"{data.m_Name}.csv")
        raw_bytes = data.m_Script.encode("utf-8", errors="surrogateescape")
        with open(out_path, "wb") as f:
            f.write(raw_bytes)
        count += 1

print(f"Đã xuất xong {count} file CSV vào: {OUT_CSV_DIR}")