import os
import sys
import UnityPy

def import_csvs(in_ab: str, csv_dir_or_file: str, out_ab: str):
    env = UnityPy.load(in_ab)

    # Gom danh sách file .csv cần chèn (hỗ trợ cả 1 file lẻ hoặc cả thư mục)
    targets = {}
    if os.path.isfile(csv_dir_or_file):
        name = os.path.splitext(os.path.basename(csv_dir_or_file))[0]
        targets[name] = csv_dir_or_file
    else:
        for fn in os.listdir(csv_dir_or_file):
            if fn.lower().endswith((".csv", ".txt")):
                name = os.path.splitext(fn)[0]
                targets[name] = os.path.join(csv_dir_or_file, fn)

    replaced = 0
    for obj in env.objects:
        if obj.type.name == "TextAsset":
            data = obj.read()
            if data.m_Name in targets:
                with open(targets[data.m_Name], "rb") as f:
                    raw_bytes = f.read()
                data.m_Script = raw_bytes.decode("utf-8", errors="surrogateescape")
                data.save()
                print(f"Đã chèn đè: {data.m_Name} ({len(raw_bytes)} bytes)")
                replaced += 1

    if replaced == 0:
        print("Không tìm thấy TextAsset nào trùng tên file CSV!")
        sys.exit(1)

    with open(out_ab, "wb") as f:
        f.write(env.file.save(packer="lz4"))
    print(f"Xong! Đã lưu {replaced} file vào: {out_ab}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Cách dùng: python import_csv.py <file_std.ab> <file_hoac_thu_muc_csv> <file_mod.ab>")
        sys.exit(1)
    import_csvs(sys.argv[1], sys.argv[2], sys.argv[3])