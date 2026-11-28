# Ex Astris — Bản Mod Việt Hóa (Android)

Dự án Việt hóa dành cho tựa game **Ex Astris** trên Android (thử nghiệm trên phiên bản `v1.3.1`). Bản mod hoạt động trực tiếp trên bản game gốc mua từ Google Play thông qua cơ chế nạp dữ liệu ngoài, không cần chỉnh sửa hay ký lại file APK nên vẫn giữ nguyên đồng bộ dữ liệu đám mây (Cloud Save) và Achievements.

## LNĐ

> Dự án được thực hiện với công cụ AI hỗ trợ, xin hãy hiểu rằng mình không có nhiều thời gian hay kỹ năng để có thể tự mình thực toàn bộ bản dịch một cách tốt nhất. Nếu bạn muốn đóng góp xin hãy fork repo này.

---

## Tính năng hiện tại

* Việt hóa toàn bộ hệ thống bảng văn bản trong `localizationtext.ab` (giao diện, kỹ năng, vật phẩm, nhật ký, nhiệm vụ và hội thoại) bằng cách thay thế cột **English**.
* Thay thế bộ 6 font chữ chính của game (**Noto Sans**, **Noto Serif** và **Montserrat**) để khắc phục hiện tượng nhảy font/lệch nét ở các ký tự có dấu tiếng Việt mở rộng.
* Tương thích trực tiếp với bản game gốc trên Google Play, không cần root máy.

---

## Hướng dẫn cài đặt nhanh (Dành cho người chơi)

1. Tải gói mod mới nhất ở mục [**Releases**](https://github.com/nguyentien4nh/ex-astris-vietnamese/releases) và giải nén.
2. Kết nối thiết bị Android với PC qua cáp USB (hoặc dùng trình quản lý file có cấp quyền **Shizuku** trên Android 14/15).
3. *(Khuyên dùng)* Sao lưu lại file `Android/data/com.gryphline.exastris.gp/files/downloaded_res_paths.json` gốc trên máy trước khi chép đè.
4. Chép đè toàn bộ thư mục `com.gryphline.exastris.gp` vừa giải nén vào đúng đường dẫn `Android/data/` trên máy (chọn **Gộp thư mục / Merge** và **Ghi đè / Replace** khi được hỏi).
5. Buộc dừng (Force Stop) game nếu đang chạy ngầm rồi mở lại. Đảm bảo ngôn ngữ hiển thị trong cài đặt game đang để là **English**.

### Hướng dẫn sửa thủ công `downloaded_res_paths.json` (khi bản đính kèm không hoạt động hoặc game có bản cập nhật mới)

Nếu chép đè file `downloaded_res_paths.json` sẵn bị lỗi hoặc sau khi game cập nhật dữ liệu mới từ máy chủ khiến bản mod mất tác dụng, hãy dùng lại file `downloaded_res_paths.json` gốc mới nhất của game và tự thêm các đường dẫn mod như sau:

1. Mở file `Android/data/com.gryphline.exastris.gp/files/downloaded_res_paths.json` bằng trình soạn thảo văn bản (Notepad++, VS Code...).
2. Dán các đường dẫn của file mod (chưa có sẵn trong file) vào ngay đầu mảng `"$rcontent": [` (mặc định gồm 7 file sau):
   ```json
   "ab/assets/data/localizationtext.ab",
   "ab/assets/artres/ui/fonts/montserrat-regular.ttf.ab",
   "ab/assets/artres/ui/fonts/notosanssc-light-small.ttf.ab",
   "ab/assets/artres/ui/fonts/sourcehansanscn-medium-small.ttf.ab",
   "ab/assets/artres/ui/fonts/sourcehansanscn-bold-small.ttf.ab",
   "ab/assets/artres/ui/fonts/sourcehansanscn-heavy-small.ttf.ab",
   "ab/assets/artres/ui/fonts/sourcehanserifcn-heavy-small.ttf.ab",
   ```
3. Tìm dòng `"$rlength"` ở đầu file và **cộng thêm 7 vào giá trị** (ví dụ: `$rlength": 12301` thành `$rlength": 12308`).
4. Lưu lại file JSON, buộc dừng game rồi mở lại.

---

## Cấu trúc thư mục

* `csv_vi/` — Toàn bộ các bảng văn bản đã Việt hóa ở định dạng CSV (`UTF-8-BOM`).
* `csv_original/` — Toàn bộ các bảng văn bản CSV gốc xuất trực tiếp từ game để cộng đồng dễ đối chiếu nguyên bản (Trung/Anh/Nhật/Hàn) khi hiệu đính.
* `tools/` — Bộ script Python hỗ trợ giải mã/đóng gói chuẩn nén Type 5 của game (`ex_astris_ab.py`), xuất/nhập CSV (`export_all_csv.py`, `import_csv.py`) và thay font hàng loạt (`batch_fonts.py`).
* `GLOSSARY.md` — Bảng thuật ngữ tham khảo.

---

## Hướng dẫn đóng góp & Tự đóng gói

Vì bản dịch hiện tại được làm bằng AI nên chắc chắn sẽ còn nhiều chỗ dịch chưa sát nghĩa, sai xưng hô hoặc chưa mượt. Rất hoan nghênh mọi người **fork repo này** về để tự phát triển, hiệu đính lại hoặc gửi **Pull Request**.

### Lưu ý khi sửa file CSV
* Đối chiếu với bản gốc trong `csv_original/` và chỉnh sửa nội dung ở cột **English** trong thư mục `csv/`.
* Nên dùng **Notepad++** hoặc **VS Code** để sửa và **giữ nguyên bảng mã `UTF-8-BOM`**. Tránh mở và lưu trực tiếp bằng Microsoft Excel vì dễ làm hỏng dấu tiếng Việt hoặc cấu trúc file.
* Giữ nguyên cấu trúc 7 cột của file gốc; nếu câu dịch có chứa dấu phẩy `,` thì cần bọc trong ngoặc kép `"..."`.
* Không xóa hoặc làm sai lệch các thẻ định dạng của game như `<color=#...>`, `\n`, `{0}`.

### Tự đóng gói lại file `localizationtext.ab`
Yêu cầu máy đã cài Python 3 và thư viện cần thiết:

```bash
pip install -r tools/requirements.txt
```

Chuẩn bị sẵn file `localizationtext_std.ab` (được decode từ `localizationtext.ab` gốc của game), sau đó chạy 2 lệnh sau để chèn toàn bộ thư mục `csv/` và nén ngược về chuẩn Type 5:

```bash
python tools/import_csv.py localizationtext_std.ab csv localizationtext_mod.ab
python tools/ex_astris_ab.py encode localizationtext_mod.ab localizationtext.ab
```

---

## Bản quyền & Miễn trừ trách nhiệm

* **Ex Astris** và toàn bộ tài nguyên gốc thuộc bản quyền của **Hypergryph / GRYPHLINE**. Repo này không chia sẻ file APK hay dữ liệu thương mại của game.
* Bộ font thay thế sử dụng **Noto Sans**, **Noto Serif** và **Montserrat** theo giấy phép mã nguồn mở SIL Open Font License (OFL).
