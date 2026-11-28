# Từ Điển Thuật Ngữ Cộng Đồng — *Ex Astris* Việt Hóa (`GLOSSARY.md` v1.0)

> **Phiên bản đối chiếu:** Bản mod Việt hóa *Ex Astris* (Hypergryph, Google Play v1.3.1) — Đã hoàn tất kiểm định kỹ thuật 61 tệp CSV (10.858 dòng) & Đối chiếu Voice-Over Tiếng Nhật (5.342 dòng có Audio).
> **Mục đích:** Tài liệu tra cứu nhanh (`Ctrl+F` theo tiếng Trung, Anh, Nhật hoặc Việt) và làm chuẩn thống nhất cho cộng đồng góp ý, biên tập bản dịch.

## Mục lục

1. [Nguyên tắc chung & Phân cấp ngôn ngữ](#1-nguyên-tắc-chung--phân-cấp-ngôn-ngữ)
2. [Quy ước nhãn trạng thái (`Status`)](#2-quy-ước-nhãn-trạng-thái-status)
3. [Nhân vật & Ma trận Xưng hô](#3-nhân-vật--ma-trận-xưng-hô)
4. [Địa danh, Quốc gia, Phương tiện & Tên chương](#4-địa-danh-quốc-gia-phương-tiện--tên-chương)
5. [Thuật ngữ Thế giới quan, Tổ chức, Tác phẩm & Hồ sơ Lore](#5-thuật-ngữ-thế-giới-quan-tổ-chức-tác-phẩm--hồ-sơ-lore)
6. [Hệ thống, Chỉ số, Chiến đấu, Kỹ năng & Từ khóa `[keyword=...]`](#6-hệ-thống-chỉ-số-chiến-đấu-kỹ-năng--từ-khóa-keyword)
7. [Sinh vật Tinh Trần, Kẻ địch, Vật phẩm, Công thức & Khóa Laylah](#7-sinh-vật-tinh-trần-kẻ-địch-vật-phẩm-công-thức--khóa-laylah)
8. [Điểm chưa thống nhất cần cộng đồng biểu quyết](#8-điểm-chưa-thống-nhất-cần-cộng-đồng-biểu-quyết)
9. [Hướng dẫn cộng đồng đề xuất chỉnh sửa thuật ngữ](#9-hướng-dẫn-cộng-đồng-đề-xuất-chỉnh-sửa-thuật-ngữ)

## 1. Nguyên tắc chung & Phân cấp ngôn ngữ

* **Tiếng Trung (`Chinese`):** Nguyên tác của đội ngũ biên kịch Hypergryph — là chuẩn xác thực cao nhất cho cốt truyện, lore, cơ chế kỹ năng và thông điệp ẩn dụ.
* **Tiếng Anh (`English`):** Chuẩn hệ thống tên riêng quốc tế (`Vi³`, `Yan`, `ZERO²`, `Lam`, `Starling`, `Deterrent`, `Allindo`, `Laylah`, `Doronium`) và giới hạn độ dài khung giao diện UI ($\le +15	ext{--}20\%$).
* **Tiếng Nhật (`Japanese`):** Chuẩn đối chiếu sắc thái, kính ngữ (`です/ます`), vai vế đại từ (`私/あたし/俺/貴様ら`) và nhịp đọc phụ đề khi bật **Voice-Over Tiếng Nhật**.
* **Quy tắc kỹ thuật Unity:** Bảo toàn 100% chỉ số mũ (`Vi³`, `ZERO²`, `¹Ish`, `Ep⁶`), thẻ Rich Text (`<i>`, `<b>`, `<color=#HEX>`), biến số (`{0}`, `{P1}`, `{F0}`) và ID từ khóa (`[keyword=...]`). Không sử dụng Markdown `*...*` hay ngoặc sách `《...》` trong CSV.

## 2. Quy ước nhãn trạng thái (`Status`)

| Nhãn | Ý nghĩa | Quy tắc đóng góp |
| :---: | :--- | :--- |
| `🔒 LOCKED` | Thuật ngữ cốt lõi, nhân vật chính, địa danh chính đã khóa đồng bộ xuyên suốt 61 tệp CSV. | Không tự ý sửa cục bộ; chỉ thay đổi khi có đồng thuận lớn toàn dự án. |
| `💬 OPEN` | Món ăn, vật phẩm phụ, tên kỹ năng/buff, biệt danh đời thường hoặc NPC phụ. | Khuyến khích cộng đồng đề xuất phương án dịch mượt, giàu hình ảnh hơn. |
| `⚠️ JP-DIFF` | Có chênh lệch phát âm rõ rệt giữa phụ đề Anh–Việt và lồng tiếng Nhật (ví dụ `Starling` ↔ *Ryou*). | Giữ nguyên tên riêng theo hệ EN/VI; chỉ góp ý về sắc thái & xưng hô. |

## 3. Nhân vật & Ma trận Xưng hô

### 3.1. Nhân vật chính & Đồng hành

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 雁 | Yan | 雁 (ガン) | **Yan** | `🔒 LOCKED` | Điều Tra Viên Trái Đất (T.36—YAN). Tự xưng **tôi**; điềm tĩnh, ngắn gọn. |
| 薇³ | Vi³ | Vi³ (ヴィー) | **Vi³** | `🔒 LOCKED` | Người Hành Hương xứ Doran. Giữ nguyên số mũ `³`; tự xưng **tôi / mình / cháu**. |
| 罗意 | Roy | ロイ | **Roy** | `🔒 LOCKED` | Thiết bị hỗ trợ thám hiểm không gian (B0012). Xưng **tôi**, gọi Yan là **cô**. |
| 零² | ZERO² | 0² (ゼロツー) | **ZERO²** | `🔒 LOCKED` | Trưởng Viện Nghiên Cứu Hồ Mãn Tịch. Giữ số mũ `²`; lịch thiệp, giữ kính ngữ. |
| 锰 | Manganese | マンガン | **Manganese** | `⚠️ JP-DIFF` | Voice JP đọc *Mangan* (khớp gốc hóa học). Tiếng kêu dùng chữ sạch `Gù-ri-gù` (không bọc `*`). |
| 德特伦特 | Deterrent | ディタレント | **Deterrent** | `🔒 LOCKED` | Cựu hiệp sĩ Shadarra, hoa tiêu tàu *Dauntless*. Gọi tắt **Deter** (*Dita-san*); giọng phong trần (`俺`), xưng **tôi**. |

### 3.2. Nhân vật trọng yếu theo Chương

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 莱 | Lam | Λ (ラム) | **Lam** | `⚠️ JP-DIFF` | Hoàng tử Doran, anh trai Vi³. Voice JP đọc *Ramu*. Tự xưng **ta / tôi**; người khác gọi **Điện hạ / Hoàng tử Lam**. |
| 椋 | Starling | リョウ | **Starling** | `⚠️ JP-DIFF` | **Lưu ý cao:** Voice JP đọc *Ryou-san*, khác hẳn âm *Starling*. Giữ chuẩn EN; Hiệp sĩ thứ 13 Shadarra. |
| ¹十 | ¹Ish | ¹Ish (イチジュウ) | **¹Ish** | `🔒 LOCKED` | Thương nhân tình báo & Hình Nhân của Ep⁶. Giữ chỉ số mũ đầu `¹`. |
| 厄⁶ | Ep⁶ | Ep⁶ (イプシックス) | **Ep⁶** | `🔒 LOCKED` | Hiền giả Cảng Nhật Phong, thầy của ZERO². Giữ chỉ số mũ `⁶`. |
| 星 | Astero | アステロ | **Astero** | `🔒 LOCKED` | Chúa Tể / Lãnh chúa Shadarra. Tự xưng **ta** (uy nghiêm); thuộc hạ gọi **Lãnh chúa / Ngài**. |
| 赫 | Hearth | ハース | **Hearth** | `🔒 LOCKED` | Người đàn ông Shadarra, cha của Hyacinth. Khi phẫn nộ (`貴様ら`) dùng **ta – các ngươi**; Vi³ gọi **Ông Hearth**. |
| 风信 | Hyacinth | ヒヤシンス | **Hyacinth** | `🔒 LOCKED` | Nghiên cứu viên Hồ Mãn Tịch, bạn thân ZERO², con gái Hearth và Shun. |
| 瞬 | Shun | シュン | **Shun** | `🔒 LOCKED` | Nữ nghiên cứu viên Doran, mẹ của Hyacinth; u hồn tại Zin-Gerzen. |
| 帕斯卡 | Pascal | パスカル | **Pascal** | `🔒 LOCKED` | Thợ sửa xe tại Làng Hồ Mãn Tịch. |
| 站长 | Station Master | 駅長 | **Trưởng ga** | `🔒 LOCKED` | Trưởng ga Hồ Mãn Tịch, chủ nhân cũ của xe *Zeolite*. |
| 帕尔·林德 | Bohr Lindor | ボーア・リンドー | **Bohr Lindor** | `🔒 LOCKED` | Đoàn trưởng Đoàn Điều Tra số 11 (19 năm trước). |
| 玲雾 | Rin-Wu | リンウー | **Rin-Wu** | `🔒 LOCKED` | Thiết bị hỗ trợ mã A0005 của Bohr Lindor tại Trạm Nghỉ Trái Đất. |
| 雾 | Wu | ウー | **Wu** | `🔒 LOCKED` | Cô gái Shadarra vượt Zin-Gerzen xuất hiện trong nhật ký Bohr Lindor. |
| 克拉特 | Krate | クラタ | **Krate** | `🔒 LOCKED` | Thiếu niên thuộc Gia Tộc Thợ Đá bị trói trước Đại Sảnh Shadarra. |
| 莎 / 痧 | Sharr / Shazz | サキ / サチ | **Sharr / Shazz** | `⚠️ JP-DIFF` | Không có lồng tiếng trực tiếp; giữ chuẩn EN không ảnh hưởng trải nghiệm nghe. |
| 拉 | Ra | ラ | **Ra** | `🔒 LOCKED` | Nhà nghiên cứu Juyoyo tại Vách Lặng Gió. |
| 布雷啾恩 | Brayjon | ブレイジョン | **Brayjon** | `🔒 LOCKED` | Chúa tể loài Juyoyo toàn thân trắng bạc tại Vách Lặng Gió. |
| 闪 / 织 | Shan / Sheen | シャン / シーン | **Shan / Sheen** | `🔒 LOCKED` | Cặp chị em song sinh kỳ thủ Cờ Astra-Do tại Khu Giao Thương. |
| 胡安 | Juan | フアン | **Juan** | `🔒 LOCKED` | Nhân vật nhiệm vụ phụ Gia đình tan vỡ tại Thành Thị Shadarra. |
| 烟狼 | Smoky | スモーキー | **Smoky** | `🔒 LOCKED` | Chú chó có đuôi Nguyên Chất trên Trái Đất trong ký ức của Yan. |

### 3.3. Ma trận Xưng hô theo cặp & Diễn biến Chương

| Cặp nhân vật | Quy tắc xưng hô chuẩn xuyên suốt bản mod |
| :--- | :--- |
| **Yan ↔ Vi³** | Chương 0 → đầu Chương 1: **tôi – cô** (`Cô điều tra viên`). Từ giữa Chương 1 trở đi: **tôi – cậu** (`Yan – Vi³`). |
| **Roy → Yan** | Luôn giữ kính ngữ lịch thiệp: **tôi – cô** (`Yan`), tuyệt đối không nhảy sang *cậu*. |
| **Vi³ → Roy** | Thống nhất gọi **Anh Roy** (khớp `ロイさん`), tránh gọi *Ông* hoặc *Thưa ngài*. |
| **Vi³ ↔ ZERO²** | Vi³ gọi **cô ZERO²** (`0²さん`); ZERO² giữ giọng lễ phép, dùng **tôi – cô**. |
| **Vi³ ↔ Trưởng ga** | Vi³ xưng **cháu – ông** (khi nói với Manganese cạnh ông dùng **mình**); Trưởng ga gọi Vi³ là **cháu**, gọi chung Yan & Vi³ là **hai cô**. |
| **Vi³ / Yan ↔ Hearth** | Vi³ gọi **Ông Hearth** (`ハースさん`); Hearth khi phẫn nộ trong chiến đấu/đối chất dùng **ta – các ngươi** (`俺 – 貴様ら`). |
| **Nhóm ↔ Deterrent** | Gọi **anh Deter / Deterrent** (`ディタさん`); Deterrent tự xưng **tôi**, khẩu ngữ phong trần (`俺`), tránh xưng *ta* cổ trang. |
| **Lam ↔ Vi³ / Nhóm** | Lam tự xưng **ta** (với người ngoài/thuộc hạ) và **anh / ta – em** với Vi³; thuộc hạ gọi **Điện hạ / Ngài**. |
| **Astero ↔ Mọi người** | Astero tự xưng **ta** (`余`), gọi đối thủ **ngươi**; thuộc hạ & Vi³ gọi **Astero / Lãnh chúa / Ngài**. |

### 3.4. Danh sách NPC & Danh xưng phụ

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Xem chi tiết toàn bộ NPC phụ (83 mục)&lt;/strong&gt;&lt;/summary&gt;

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 测试NPC001 | Test NPC 001 | テストNPC001 | **NPC thử nghiệm 001** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 满汐湖居民 | Fulltide Villager | 満汐湖の住民 | **Cư dân Hồ Mãn Tịch** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 陌生男人 | Male Stranger | 見知らぬ男 | **Người đàn ông lạ mặt** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 路边的居民 | Bystander | 道端にいる住民 | **Cư dân bên đường** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 晒太阳的居民 | Sunbather | 日向ぼっこする住民 | **Cư dân tắm nắng** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 看湖的居民 | Lake Watcher | 湖を見つめる住民 | **Cư dân ngắm hồ** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 陌生人 | Stranger | 見知らぬ人 | **Người lạ** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 研究助手 | Research Assistant | 研究助手 | **Trợ lý nghiên cứu** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 冷淡的研究员 | Cold Researcher | 冷たい研究員 | **Nghiên cứu viên lạnh nhạt** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 神秘行商 | Mystery Trader | 謎の行商人 | **Thương nhân bí ẩn** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 小女孩 | Little Girl | 女の子 | **Cô bé** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 风利利养殖员 | Furinrin Rancher | フリリンの養殖員 | **Người nuôi Furinrin** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 旅馆主人 | Innkeeper | ホテルオーナー | **Chủ nhà trọ** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 亲切的研究员 | Friendly Assistant | 親切な研究員 | **Nghiên cứu viên thân thiện** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 焦虑的研究员 | Anxious Assistant | 焦っている研究員 | **Nghiên cứu viên lo âu** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 守林人 | Forester | 森の守り人 | **Người giữ rừng** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 拾叶的居民 | Leaf Picker | 葉っぱを拾う住民 | **Cư dân nhặt lá** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 垂钓的居民 | Fisher | 釣りをする住民 | **Cư dân câu cá** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 望湖的居民 | Watcher of the Lake | 湖を眺める住民 | **Cư dân ngắm hồ** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 旅馆接待员 | Inn Receptionist | ホテルフロント | **Lễ tân nhà trọ** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 拾贝的居民 | Shell Picker | 貝殻を拾う住民 | **Cư dân nhặt vỏ sò** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 用餐的居民 | Diner | 食事をしている住民 | **Thực khách** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 旅馆商店 | Inn Shop | ショップ | **Cửa hàng nhà trọ** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 神秘商店 | Mysterious Shop | 謎のショップ | **Cửa hàng bí ẩn** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 旅店老板 | Innkeeper | ホテルオーナー | **Chủ nhà trọ** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 虚弱的研究员 | Frail Researcher | 弱っている研究員 | **Nghiên cứu viên yếu ớt** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 药店商人 | Herbalist | 薬商人 | **Thương nhân dược phẩm** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 怪物材料商人 | Monster Parts Vendor | 怪物素材商人 | **Thương nhân nguyên liệu quái vật** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 食材商人 | Ingredient Vendor | 食材商人 | **Thương nhân nguyên liệu nấu ăn** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 装备制造商人 | Gear Crafter | 装備商人 | **Thợ chế tác trang bị** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 蔚蓝星球店长 | Azul Planet Owner | アズールプラネットの店長 | **Chủ tiệm Hành Tinh Xanh** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 占卜师 | Diviner | 占い師 | **Thầy bói** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 星铎棋室店长 | Astra-Do Parlor Host | アストラ・ド会館の館長 | **Chủ phòng cờ Astra-Do** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 贸易地居民 | Trade Zone Resident | 貿易地域の住民 | **Cư dân Khu Giao Thương** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 好奇小男孩 | Curious Boy | 好奇心旺盛な男の子 | **Cậu bé tò mò** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 斗篷少女 | Cloaked Girl | マントの少女 | **Thiếu nữ áo choàng** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 怪物猎人 | Predator of Monstrosities | 怪物ハンター | **Thợ săn quái vật** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 厨师 | Chef | シェフ | **Đầu bếp** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 小男孩 | Little boy | 男の子 | **Cậu bé** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 卫兵 | Guard | 兵士 | **Vệ binh** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 流民战士 | Reaver Warrior | 流浪者の戦士 | **Chiến binh lưu vong** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 道格道的手下 | Minion of Dogdor | ドクドルの手下 | **Thuộc hạ của Dogdor** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 流民 | Reaver | 流浪者 | **Dân lưu vong** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 道格道 | Dogdor | ドクドル | **Dogdor** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 盗猎者 | Poacher | 密猟者 | **Kẻ săn trộm** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 黑色卫兵 | Black Guard | 兵士 | **Vệ binh Áo Đen** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 莱的护卫 | Lam's Guard | Λの護衛 | **Hộ vệ của Lam** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 贩卖机 | Vending Machine | 販売機 | **Máy bán hàng tự động** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 精英舵手 | Coxswain | 精鋭舵手 | **Lái tàu tinh nhuệ** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 才 | Zai | ザイ | **Zai** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 尤文 | Uven | ユブン | **Uven** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 贸易地少年 | Trade Zone Lad | 貿易地域の少年 | **Thiếu niên Khu Giao Thương** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 被欺负的小男孩 | Bullied Boy | いじめられている男の子 | **Cậu bé bị bắt nạt** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 都燃少女 | Doranese Girl | ドランの少女 | **Thiếu nữ Doran** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 都燃小女孩 | Young Doranese Girls | ドランの女の子 | **Bé gái Doran** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 都燃老人 | Doranese Elder | ドランの長者 | **Cụ ông Doran** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 上了年纪的都燃女人 | Old Doranese Lady | 年取ったドランの女性 | **Cụ bà Doran** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 都燃女人 | Doranese Lady | ドランの女性 | **Phụ nữ Doran** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 都燃男人 | Doranese Man | ドランの男性 | **Đàn ông Doran** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 都燃研究员 | Doranese Researcher | ドランの研究員 | **Nghiên cứu viên Doran** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 都燃商人 | Doranese Merchant | ドランの商人 | **Thương nhân Doran** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 夏塔拉男人 | Shadarrish Man | シャダラの男性 | **Đàn ông Shadarra** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 都燃士兵 | Doranese Soldier | ドランの兵士 | **Binh sĩ Doran** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 都燃艺术家 | Doranese Artist | ドランのアーティスト | **Nghệ sĩ Doran** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 列车广播 | Train Broadcast | 車内アナウンス | **Phát thanh tàu hỏa** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 谜之女孩 | Girl of Puzzles | 謎の女の子 | **Cô bé bí ẩn** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 无畏号船员 | Dauntless Crew | ドーントレス号の船員 | **Thủy thủ tàu Dauntless** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 偷懒的船员 | Lazy Crew | 怠惰な船員 | **Thủy thủ lười biếng** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 焦虑的船员 | Worried Crew | 焦る船員 | **Thủy thủ lo âu** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 偷渡的流民 | Reaver Stowaway | 不法越境の流浪者 | **Dân lưu vong đi lậu tàu** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 鸟 | Birdie | 小鳥 | **Birdie** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 夏塔拉少年 | Shadarrish Youth | シャダラの少年 | **Thiếu niên Shadarra** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 夏塔拉士兵 | Shadarrish Soldier | シャダラの兵士 | **Binh sĩ Shadarra** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 夏塔拉监管者 | Shadarrish Monitor | シャダラの監視者 | **Giám sát viên Shadarra** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 人形灰体 | Humanoid Symbiont | 人型灰体 | **Thể Xám dạng người** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 玩偶 | Doll | ぬいぐるみ | **Búp bê** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 双胞胎姐姐 | Older Twin | 双子の姉 | **Chị gái sinh đôi** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 双胞胎妹妹 | Younger Twin | 双子の妹 | **Em gái sinh đôi** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 艺术家的好友 | Artist's Friend | 芸術家の友人 | **Bạn thân của nghệ sĩ** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 奇怪的毛球 | Strange Furball | 奇妙な毛玉 | **Cục bông kỳ lạ** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 犬形灰体 | Canine Symbiont | 犬型の灰体 | **Thể Xám dạng chó** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 军需官 | Quartermaster | 補給員 | **Quân nhu quan** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |
| 无名星尘 | Unknown Astrite | 名もなきアストリス | **Tinh Trần vô danh** | `💬 OPEN` | NPC / Danh xưng phụ trong hội thoại. |

&lt;/details&gt;

## 4. Địa danh, Quốc gia, Phương tiện & Tên chương

### 4.1. Tên Chương

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 风暴之始 | The Nascent Storm | 序開きの暴風 | **Khởi Nguồn Cơn Bão** | `🔒 LOCKED` | Chương 0 (Mở đầu trên tàu GT2316). |
| 蔽日之影 | The Shadowed Sun | 空を覆う影 | **Bóng Che Mặt Trời** | `🔒 LOCKED` | Chương 1 (Hồ Mãn Tịch & Kỳ Điểm Mãn Tịch). |
| 无畏之航 | The Dauntless Voyage | ドーントレスの旅 | **Hải Trình Vô Úy** | `🔒 LOCKED` | Chương 2 (Cảng Nhật Phong & Tàu *Dauntless*). Bám sát nguyên tác ZH. |
| 颠倒之国 | The Overturned Nation | 顛倒の国 | **Vương Quốc Đảo Ngược** | `🔒 LOCKED` | Chương 3 (Zin-Gerzen & Shadarra). |

### 4.2. Quốc gia, Địa danh & Khu vực chính

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 阿尔林铎 | Allindo | アリンド | **Allindo** | `🔒 LOCKED` | Tên hành tinh chính (mã thiên văn Es02). |
| 都燃 | Doran | ドラン | **Doran** | `🔒 LOCKED` | Quốc gia cực trú (vĩnh viễn ban ngày). |
| 夏塔拉 | Shadarra | シャダラ | **Shadarra** | `🔒 LOCKED` | Quốc gia cực dạ (vĩnh viễn ban đêm). |
| 白银之乡 | Argentum | 白銀の郷 | **Xứ Bạch Ngân** | `🔒 LOCKED` | Biệt danh của Shadarra. |
| 满汐湖 | Fulltide Lake | 満汐湖 | **Hồ Mãn Tịch** | `🔒 LOCKED` | Dùng **Làng Hồ Mãn Tịch** khi EN ghi *Fulltide Lake Village*. |
| 满汐湖站 | Fulltide Lake Station | 満汐湖駅 | **Ga Hồ Mãn Tịch** | `🔒 LOCKED` | Nhà ga đầu tiên Chương 1. |
| 满汐山丘 | Fulltide Hills | 満汐の丘 | **Đồi Mãn Tịch** | `🔒 LOCKED` | Vùng đồi nhiều Najara gần Hồ Mãn Tịch. |
| 满汐奇点 | Fulltide Singularity | 満汐特異点 | **Kỳ Điểm Mãn Tịch** | `🔒 LOCKED` | Hầm mỏ Doronium cổ & nơi đặt Bạch Bi đầu tiên. |
| 满汐奇点研究所 | Fulltide Singularity Research Lab | 満汐特異点研究所 | **Viện Nghiên Cứu Kỳ Điểm Mãn Tịch** | `🔒 LOCKED` | Phòng thí nghiệm nơi ZERO² và Hyacinth làm việc. |
| 风榫古道 | Scoured Road | 風蝕古道 | **Cổ Đạo Xói Gió** | `🔒 LOCKED` | Điểm đổ bộ đầu tiên của người Trái Đất năm 2293. |
| 止风峭壁 | Windstill Cliff | 静寂絶壁 | **Vách Lặng Gió** | `🔒 LOCKED` | Khu sinh sống của loài Juyoyo. |
| 贸易地 | Trade Zone | 貿易地域 | **Khu Giao Thương** | `🔒 LOCKED` | Khu chợ lớn nhất vùng Cảng Nhật Phong. |
| 蚤盒 | Fleashack | ノミの箱 | **Hộp Bọ Chét** | `💬 OPEN` | Khu dân lưu vong rìa Khu Giao Thương; mở góp ý tên gần gũi hơn. |
| 日风港 | Port Windward | 日風港 | **Cảng Nhật Phong** | `🔒 LOCKED` | Cảng hàng không liên sao do Lam & Ep⁶ xây dựng. |
| 日之塔 / 月之塔 / 星之塔 | Auros / Lunan / Astra Spire | 日ノ塔 / 月ノ塔 / 星ノ塔 | **Tháp Mặt Trời / Tháp Mặt Trăng / Tháp Tinh Tú** | `🔒 LOCKED` | Ba ngọn hải đăng mở hải trình cho tàu *Dauntless*. |
| 薪格森 | Zin-Gerzen | ジングゼン | **Zin-Gerzen** | `🔒 LOCKED` | Vành đai đại bão ngăn cách Doran và Shadarra. |
| 夏塔拉城镇 | City of Shadarra | シャダラの街 | **Thành Thị Shadarra** | `🔒 LOCKED` | Khu đô thị đổ nát bị treo ngược trên Mặt Trời. |
| 夏塔拉大厅 | Great Hall of Shadarra | シャダラのホール | **Đại Sảnh Shadarra** | `🔒 LOCKED` | Đại sảnh chính dẫn xuống nơi Laylah ngự trị. |
| 铁匠之炉 | Forge of the Smith | 鍛冶の炉 | **Lò Rèn Thợ Sắt** | `🔒 LOCKED` | Nơi rèn Trục Sắt ở Chương 3. |
| 冷凝中枢 | Coolant Hub | 冷却中枢 | **Trung Tâm Ngưng Lạnh** | `🔒 LOCKED` | Cơ quan dập tắt Mặt Trời Shadarra. |
| 骑士团圣堂 | Order Shrine | 騎士団聖堂 | **Thánh Đường Hội Hiệp Sĩ** | `🔒 LOCKED` | Thánh đường của Hội Hiệp Sĩ Thập Tam. |
| 莱拉 | Laylah | ライラ | **Laylah** | `🔒 LOCKED` | Cội nguồn của mọi Sinh Vật Tinh Trần. |

### 4.3. Phương tiện & Công trình đặc trưng

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 沸石号 | &lt;i&gt;Zeolite&lt;/i&gt; | ゼオライト号 | **Xe &lt;i&gt;Zeolite&lt;/i&gt;** | `🔒 LOCKED` | Xe trung chuyển Trưởng ga tặng; dùng thẻ `<i>...</i>` trong mô tả. |
| 无畏号 | &lt;i&gt;Dauntless&lt;/i&gt; | ドーントレス号 | **Tàu &lt;i&gt;Dauntless&lt;/i&gt;** | `🔒 LOCKED` | Cự hạm không trung của Hoàng tử Lam; dùng thẻ `<i>...</i>` trong mô tả. |
| 摩托车 | Motorray | モーターレイ | **Xe mô-tô** | `💬 OPEN` | Phương tiện Trái Đất của Yan; mở góp ý nếu muốn giữ *Motorray*. |
| 箱湖 | Waterbox | 箱湖 | **Hồ Hộp** | `🔒 LOCKED` | Thủy hệ nhân tạo phân tầng của Doran. |
| 星河盆 | Galactic Basin | 星辰盆 | **Chậu Tinh Hà** | `🔒 LOCKED` | Khí cụ chiêm bốc của Thầy Bói. |
| 蔚蓝星球 | Azul Planet | アズールプラネット | **Hành Tinh Xanh** | `🔒 LOCKED` | Cửa tiệm bán hàng hóa Trái Đất tại Khu Giao Thương. |

## 5. Thuật ngữ Thế giới quan, Tổ chức, Tác phẩm & Hồ sơ Lore

### 5.1. Thuật ngữ cốt lõi, Dự án & Tác phẩm

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 星尘 | Astrite | アストリス | **Tinh Trần** | `🔒 LOCKED` | Vật chất cơ bản cấu thành sự sống & khoáng thạch trên Allindo. |
| 星尘原质 / 原质 | Astrom | 原質 | **Nguyên Chất** | `🔒 LOCKED` | Năng lượng nền tảng vận hành mọi sinh vật và cơ quan. |
| 原质流速 | Astroflow | 原質流速 | **Dòng Nguyên Chất** | `🔒 LOCKED` | Tốc độ lưu chuyển Nguyên Chất trong cơ thể. |
| 原质束 | Astrospect | 原質線 | **Tia Nguyên Chất** | `🔒 LOCKED` | Luồng Nguyên Chất ngưng tụ trong chiến đấu. |
| 星尘生物 | Astramorph | アストラモーフ | **Sinh Vật Tinh Trần** | `🔒 LOCKED` | Mọi dạng sống hình thành từ Nguyên Chất trên Allindo. |
| 莱拉键 | Laylah-Key | ライラキー | **Khóa Laylah** | `🔒 LOCKED` | Phiến tam giác Doronium dẫn Nguyên Chất & làm chìa khóa. |
| 莱拉环 | Laylah-Ring | ライラリング | **Vòng Laylah** | `🔒 LOCKED` | Vòng điều tiết Nguyên Chất đeo trên người. |
| 熵核 | Entropith | エントロピース | **Lõi Entropy** | `🔒 LOCKED` | Khí tài chiến đấu phóng qua thiết bị hỗ trợ Roy. |
| 绝对棱 | Absolute Prism | 絶対プリズム | **Lăng Kính Tuyệt Đối** | `🔒 LOCKED` | Động cơ cốt lõi của tàu *Dauntless*. |
| 铎金 / 通币 | Doronium / Doron | ドロニウム / ドロ | **Doronium / Doron** | `🔒 LOCKED` | Kim loại dẫn Nguyên Chất & đơn vị tiền tệ Allindo. |
| 高密铎 / 中密铎 | Dense / Solid Doronite | 高密度ドロ / 中密度ドロ | **Doronite Đậm Đặc / Doronite Trung Mật** | `🔒 LOCKED` | Hai cấp độ quặng Doronium (≥80% và 50–80%). |
| 高密铎初矿 | Dense Doronite Prime | 高密度ドロ初鉱 | **Quặng Sơ Khai Doronite Đậm Đặc** | `🔒 LOCKED` | Mẻ quặng đầu tiên rèn vũ khí cho Lam & nhân vật trọng yếu. |
| 灰体 | Symbiont | 灰体 | **Thể Xám** | `🔒 LOCKED` | Nguyên Chất tràn khỏi cơ thể người Shadarra tạo thành bóng khói. |
| 白石碑 / 黑石碑 | Stela Albus / Penumbra | 白石碑 / 黒石碑 | **Bạch Bi / Hắc Bi** | `🔒 LOCKED` | Bia lưu ký ức & bia phát động Cơn Bão / Tái Khởi. |
| 坠月 | Felmoon | フェルムーン | **Trụy Nguyệt** | `🔒 LOCKED` | Khối cầu khoáng thạch hình mắt trong Kỳ Điểm Mãn Tịch. |
| 黑金 | Ebongeld | 黒金 | **Hắc Kim** | `🔒 LOCKED` | Hoa văn ấn ký cổ xưa của Allindo. |
| 凿刻仪式 / 巡礼人 | Rite of Recording / Pilgrim | 銘刻の儀式 / 巡礼者 | **Nghi Thức Khắc Ghi / Người Hành Hương** | `🔒 LOCKED` | Sứ mệnh lưu ký ức toàn dân lên Bạch Bi của Vi³. |
| 回归 / 重启 / 循环 | Return / Reset / Cycle | 還る / リセット / 輪廻 | **Quy Về / Tái Khởi / Vòng Tuần Hoàn** | `🔒 LOCKED` | Ba khái niệm nền tảng của vòng đời Sinh Vật Tinh Trần. |
| 坐标箱 | Obscura | オプスキューラ | **Hộp Tọa Độ** | `⚠️ JP-DIFF` | Voice JP đọc *Obusukyūra* (Katakana); giữ **Hộp Tọa Độ** theo nghĩa gốc ZH. |
| 时仪 / 黄月 | Chronolith / Auros | 記録儀 / 黄月 | **Thời Nghi / Hoàng Nguyệt** | `🔒 LOCKED` | Thiết bị đo thời gian & ngôi sao lùn đỏ trung tâm hệ Allindo. |
| 星铎棋 | Astra-Do | アストラ・ド | **Cờ Astra-Do** | `🔒 LOCKED` | Trò chơi cờ lục giác mô phỏng cờ lật Reversi. |
| 箱型键 | Box Switch | ブロックキー | **Khóa Dạng Hộp** | `🔒 LOCKED` | Cơ quan đẩy khối hộp nạp Nguyên Chất. |
| 人偶计划 / 三原光计划 / 萤火计划 | Puppet / Trinity Prime / Firefly Project | 人形計画 / 三原光計画 / 蛍火計画 | **Dự Án Hình Nhân / Dự Án Tam Nguyên Quang / Dự Án Đom Đóm** | `🔒 LOCKED` | Ba dự án bí mật xuyên suốt cốt truyện. |
| 十三骑士团 | Order of the Thirteen | 十三騎士団 | **Hội Hiệp Sĩ Thập Tam** | `🔒 LOCKED` | Đội cận vệ tinh nhuệ của Lãnh chúa Astero. |
| 流民 | Reaver | 流浪者 | **Dân lưu vong** | `🔒 LOCKED` | Cư dân Allindo sống tách biệt, chống đối kế hoạch hàng hải. |
| 《远风》 | &lt;i&gt;Farside Wind&lt;/i&gt; | 『遠風』 | **&lt;i&gt;Viễn Phong&lt;/i&gt;** | `🔒 LOCKED` | Bản nhạc do Ep⁶ sáng tác; luôn dùng thẻ `<i>...</i>`, không dùng `《》`. |
| 《在地球之外》 | &lt;i&gt;Outside the Earth&lt;/i&gt; | 『地球の外で』 | **&lt;i&gt;Ngoài Trái Đất&lt;/i&gt;** | `🔒 LOCKED` | Tiểu thuyết của K. Tsiolkovsky; luôn dùng thẻ `<i>...</i>`. |

### 5.2. Mục lục Tiêu đề Hồ sơ Sổ tay (`HandbookDiary`)

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Xem toàn bộ tiêu đề hồ sơ sổ tay (138 mục)&lt;/strong&gt;&lt;/summary&gt;

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 满汐湖站 | Fulltide Lake Station | 満汐湖駅 | **Ga Hồ Mãn Tịch** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 贝屏风 | Shell Partition | 貝屏風 | **Bình Phong Vỏ Sò** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 探月湖（箱湖） | Touchmoon Lake (Waterbox) | 知月湖（箱湖） | **Hồ Thám Nguyệt (Hồ Hộp)** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 特赫莱特 | Trygonyte | テヘレット | **Trygonyte** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 娜杰拉 | Najara | ナジェラ | **Najara** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 车站控制器 | Station Controller | 駅のコントローラ | **Bộ Điều Khiển Nhà Ga** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 车辆启动器 | Coach Activator | 車両起動器 | **Bộ Khởi Động Xe** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 沸石号 | Zeolite | ゼオライト号 | **Zeolite** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 满汐湖 | Fulltide Lake | 満汐湖 | **Hồ Mãn Tịch** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 银河水瓶 | Cosmaquarius | 銀河の瓶 | **Bình Nước Ngân Hà** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 时间树 | Tree of Time | タイムツリー | **Cây Thời Gian** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| “阿尔林铎玩偶” | "Allindish Doll" | 「アリンドのぬいぐるみ」 | **"Búp Bê Allindo"** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 斯卡列普 | Scarb | スカープ | **Scarb** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 料理台 | Stove | 調理台 | **Bếp Nấu** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 卡普普帕 | Kapupupa | カププパ | **Kapupupa** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 虚闪生物诱导仪 | Flashy Lure | フラッシュルアー | **Máy Dẫn Dụ Sinh Vật Nhấp Nháy** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 满汐山丘 | Fulltide Hills | 満汐の丘 | **Đồi Mãn Tịch** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 铎金 | Doronium | ドロニウム | **Doronium** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 箱型键 | Box Switch | ブロックキー | **Khóa Dạng Hộp** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 坠月 | Felmoon | フェルムーン | **Trụy Nguyệt** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 夏塔拉男人 | Shadarrish Man | シャダラの男性 | **Người Đàn Ông Shadarra** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 夏塔拉女人 | Shadarrish Woman | シャダラの女性 | **Người Phụ Nữ Shadarra** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 风榫古道 | Scoured Road | 風蝕古道 | **Cổ Đạo Xói Gió** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 流民战士.黑衣 | Darkrobe Reaver | 黒装備の戦士 | **Dân Lưu Vong Áo Đen** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 马斯噶拉.黄 | Yellow Mascarar | イエローマスカ | **Mascarar Vàng** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 星尘滑索 | Astrite Rope Slide | アストリスのロープウェイ | **Cáp Trượt Tinh Trần** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 地球休息站 | Earth Resupply Station | 地球休憩所 | **Trạm Nghỉ Trái Đất** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 流民战士.白衣 | Palerobe Reaver | 白装備の戦士 | **Dân Lưu Vong Áo Trắng** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 太空探索辅助仪（编号：A0005） | Space Exploration Support Probe (No. A0005) | 宇宙探索補助機（シリアル番号：A0005番） | **Thiết Bị Hỗ Trợ Thám Hiểm Không Gian (Mã số: A0005)** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 星铎棋 | Astra-Do | アストラ・ド | **Cờ Astra-Do** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 帕尔·林德日记   其一 | Bohr Lindor's Diary Entry I | ボア・リンドルの日記 その一 | **Nhật ký Bohr Lindor · Kỳ I** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 帕尔·林德日记   其二 | Bohr Lindor's Diary Entry II | ボア・リンドルの日記 その二 | **Nhật ký Bohr Lindor · Kỳ II** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 帕尔·林德日记   其三 | Bohr Lindor's Diary Entry III | ボア・リンドルの日記 その三 | **Nhật ký Bohr Lindor · Kỳ III** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 如何睡个好觉？ | How to sleep properly | よく眠れる方法は？ | **Làm sao để ngủ ngon?** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 贸易地 | Trade Zone | 貿易地域 | **Khu Giao Thương** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 贸易地的建筑 | Trade Zone Buildings | 貿易地域の建築 | **Kiến trúc Khu Giao Thương** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 骨笛 | Bone Whistle | 骨笛 | **Sáo Xương** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 贸易地蚤盒 | Trade Zone Fleashack | 貿易地域のノミ箱 | **Hộp Bọ Chét Khu Giao Thương** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 啾呦呦 | Juyoyo | ジュヨヨ | **Juyoyo** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 夏塔拉士兵 | Shadarrish Soldier | シャダラの兵士 | **Binh Lính Shadarra** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 召唤师 | Summoner | 召喚士 | **Triệu Hồi Sư** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 风箱水循环 | Waterbox Circulator | 水循環装置 | **Hệ Thống Tuần Hoàn Nước Hộp Gió** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 黑金 | Ebongeld | 黒金 | **Hắc Kim** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 水手.白衣 | Palerobe Sailor | 白装備の船員 | **Thủy Thủ Áo Trắng** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 占卜师 | Diviner | 占い師 | **Thầy Bói** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 星河盆 | Galactic Basin | 星辰盆 | **Chậu Tinh Hà** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 阿尔林铎调查任务指南 | Guidelines for the Allindo Investigation Mission | アリンド調査任務マニュアル | **Hướng Dẫn Nhiệm Vụ Điều Tra Allindo** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 时仪 | Chronolith | 記録儀 | **Thời Nghi** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 坐标箱 | Obscura | オプスキューラ | **Hộp Tọa Độ** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 薪格森幽魂 | Zin-Gerzen Wraith | ジングゼンのレイス | **U Hồn Zin-Gerzen** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 库奇奇奇 | Koúkekeke | クキキキ | **Koúkekeke** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 熵核 | Entropith | エントロピース | **Lõi Entropy** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 研究资料RD001 | Research Data RD001 | 研究資料RD001 | **Tài Liệu Nghiên Cứu RD001** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 研究资料RD002 | Research Data RD002 | 研究資料RD002 | **Tài Liệu Nghiên Cứu RD002** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 研究资料RD003 | Research Data RD003 | 研究資料RD003 | **Tài Liệu Nghiên Cứu RD003** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 研究资料RD0■■ | Research Data RD003 | 研究資料RD0■■ | **Tài Liệu Nghiên Cứu RD0■■** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 伊利斯 | Iris | イリス | **Iris** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 研究资料-异化实验 | Research Data: Mutation Experiment | 研究資料-異変実験 | **Tài Liệu Nghiên Cứu: Thí Nghiệm Biến Dị** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 风信的信 | Hyacinth's Letter | ヒヤシンスの手紙 | **Thư của Hyacinth** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 研究资料RD004 | Research Data RD004 | 研究資料RD004 | **Tài Liệu Nghiên Cứu RD004** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 满汐奇点的开采历史和矿物分类 | Mining and Ore Grades at Fulltide Singularity | 満汐特異点における採掘の歴史及び鉱物の分類 | **Lịch sử khai thác và phân loại khoáng sản Kỳ Điểm Mãn Tịch** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 巨大的特赫莱特 | Giant Trygonyte | 巨大なテヘレット | **Trygonyte Khổng Lồ** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 操作台 | Control Panel | 操作盤 | **Bảng Điều Khiển** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 矿车 | Mining Cart | 鉱車 | **Xe Goòng Khai Thác** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 莱拉键 | Laylah-Key | ライラキー | **Khóa Laylah** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 满汐奇点 | Fulltide Singularity | 満汐特異点 | **Kỳ Điểm Mãn Tịch** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 白石碑与凿刻仪式 | Stela Albus and Rite of Recording | 白石碑と銘刻の儀式 | **Bạch Bi và Nghi Thức Khắc Ghi** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 都燃王子——莱 | Lam, Prince of Doran | そして、これら人工白石碑自体も人の理解を超える現象を創造する。 | **Hoàng Tử Doran — Lam** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 日风港建立 | Founding of Port Windward | 日風港の誕生 | **Thành lập Cảng Nhật Phong** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 《在地球之外》 | &lt;i&gt;Outside the Earth&lt;/i&gt; | 『地球の外で』 | **&lt;i&gt;Ngoài Trái Đất&lt;/i&gt;** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 通信记录——莱与帕尔·林德 | Message log: Lam and Bohr Lindor | 通信記録ーーΛ、ボア・リンドル | **Bản ghi liên lạc — Lam và Bohr Lindor** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 日之塔 | Auros Spire | 日ノ塔 | **Tháp Mặt Trời** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 水手.黑衣 | Darkrobe Sailor | 黒装備の船員 | **Thủy Thủ Áo Đen** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 来自厄⁶的讯息 其一 | Message from Ep⁶: Part I | Ep⁶からの情報　その1 | **Thông điệp từ Ep⁶ · Phần I** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 来自厄⁶的讯息 其二 | Message from Ep⁶: Part II | Ep⁶からの情報　その2 | **Thông điệp từ Ep⁶ · Phần II** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 黄金货箱 | Golden Crate | ゴールドボックス | **Thùng Hàng Vàng** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 月之塔 | Lunan Spire | 月ノ塔 | **Tháp Mặt Trăng** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 来自厄⁶的讯息 其三 | Message from Ep⁶: Part III | Ep⁶からの情報　その3 | **Thông điệp từ Ep⁶ · Phần III** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 来自厄⁶的讯息 其四 | Message from Ep⁶: Part IV | Ep⁶からの情報　その4 | **Thông điệp từ Ep⁶ · Phần IV** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 精英舵手 | Coxswain | 精鋭舵手 | **Hoa Tiêu Tinh Nhuệ** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 星之塔 | Astra Spire | 星ノ塔 | **Tháp Tinh Tú** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 流民团 | Reavers | 流浪者の集団 | **Nhóm Dân Lưu Vong** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 《远风》上半部分 | First half of &lt;i&gt;Farside Wind&lt;/i&gt; | 『遠い風』の前半部分 | **Nửa đầu bản nhạc &lt;i&gt;Viễn Phong&lt;/i&gt;** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 来自厄⁶的讯息 其五 | Message from Ep⁶: Part V | Ep⁶からの情報　その5 | **Thông điệp từ Ep⁶ · Phần V** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 来自厄⁶的讯息 其六 | Message from Ep⁶: Part VI | Ep⁶からの情報　その6 | **Thông điệp từ Ep⁶ · Phần VI** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 厄⁶的信件 | Letter from Ep⁶ | Ep⁶の手紙 | **Thư của Ep⁶** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 灯塔莱拉键 | Spire Laylah-Key | 灯台のライラキー | **Khóa Laylah Hải Đăng** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 布雷啾恩 | Brayjon | ブレージョン | **Brayjon** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 日风港 | Port Windward | 日風港 | **Cảng Nhật Phong** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 吊臂 | Crane Jib | ジブ | **Cần Cẩu** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 无畏号货运体系 | Cargo transport aboard &lt;i&gt;Dauntless&lt;/i&gt; | ドーントレス号の輸送システム | **Hệ thống vận chuyển trên tàu &lt;i&gt;Dauntless&lt;/i&gt;** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 惠特曼（阿尔林铎语） | Whitman (Allindish) | ホイットマン（アリンド語） | **Whitman (Tiếng Allindo)** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 无畏号 | Dauntless | ドーントレス号 | **Dauntless** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 无畏号实验区 | &lt;i&gt;Dauntless&lt;/i&gt; Research Site | ドーントレス号実験区 | **Khu Thí Nghiệm tàu &lt;i&gt;Dauntless&lt;/i&gt;** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 《远风》下半部分 | Second half of &lt;i&gt;Farside Wind&lt;/i&gt; | 『遠い風』（後半） | **Nửa sau bản nhạc &lt;i&gt;Viễn Phong&lt;/i&gt;** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 《远风》 | &lt;i&gt;Farside Wind&lt;/i&gt; | 『遠い風』 | **&lt;i&gt;Viễn Phong&lt;/i&gt;** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 绝对棱 | Absolute Prism | アブソリュート・プリズム | **Lăng Kính Tuyệt Đối** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 水平仪 | Stabilizer | 水平儀 | **Bộ Cân Bằng** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 狼群与小鸟·其一 | Wolves and Birdie, Part I | 狼の群れと小鳥・その一 | **Bầy Sói và Chim Nhỏ · Phần I** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 狼群与小鸟·其二 | Wolves and Birdie, Part II | 狼の群れと小鳥・その二 | **Bầy Sói và Chim Nhỏ · Phần II** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 狼群与小鸟·其三 | Wolves and Birdie, Part III | 狼の群れと小鳥・その三 | **Bầy Sói và Chim Nhỏ · Phần III** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 狼群与小鸟·其四 | Wolves and Birdie, Part IV | 狼の群れと小鳥・その四 | **Bầy Sói và Chim Nhỏ · Phần IV** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 薪格森 | Zin-Gerzen | ジングゼン | **Zin-Gerzen** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 石碑林 | Stelhenge | 石碑群 | **Rừng Bia Đá** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 一号石碑 | Stela I | 石碑1号 | **Bia Đá Số I** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 二号石碑 | Stela II | 石碑2号 | **Bia Đá Số II** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 三号石碑 | Stela III | 石碑3号 | **Bia Đá Số III** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 四号石碑 | Stela IV | 石碑4号 | **Bia Đá Số IV** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 太阳 | Sun | 太陽 | **Mặt Trời** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 止风峭壁 | Windstill Cliff | 静寂絶壁 | **Vách Lặng Gió** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 莱拉键的诞生·其一 | Birth of Laylah-Keys, Part I | ライラキーの誕生・その一 | **Sự ra đời của Khóa Laylah · Phần I** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 莱拉键的诞生·其二 | Birth of Laylah-Keys, Part II | ライラキーの誕生・その二 | **Sự ra đời của Khóa Laylah · Phần II** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 倒吊的夏塔拉 | Inverted Shadarra | 吊されたシャダラ | **Shadarra Treo Ngược** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 灰体 | Amalgamated Symbiont | 灰体 | **Thể Xám Hợp Thể** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 夏塔拉战士 | Shadarrish Soldier | シャダラの兵士 | **Chiến Binh Shadarra** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 监管者 | Monitor | 監視者 | **Giám Sát Viên** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 铁匠之炉 | Forge of the Smith | 鍛造炉 | **Lò Rèn Thợ Sắt** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 锻造铁质轴承的步骤·其一 | Iron Bearing Forging Instructions Part I | 鉄製のベアリングの鍛造方法・その一 | **Hướng dẫn rèn Trục Sắt · Phần I** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 锻造铁质轴承的步骤·其二 | Iron Bearing Forging Instructions Part II | 鉄製のベアリングの鍛造方法・その二 | **Hướng dẫn rèn Trục Sắt · Phần II** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 锻造铁质轴承的步骤·其三 | Iron Bearing Forging Instructions Part III | 鉄製のベアリングの鍛造方法・その三 | **Hướng dẫn rèn Trục Sắt · Phần III** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 锻造铁质轴承的步骤·其四 | Iron Bearing Forging Instructions Part IV | 鉄製のベアリングの鍛造方法・その四 | **Hướng dẫn rèn Trục Sắt · Phần IV** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 铁匠雷乃的日记·其一 | Diary of Resnais the Smith, Part I | 鍛冶屋レネの日記・その一 | **Nhật ký thợ rèn Resnais · Phần I** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 铁匠雷乃的日记·其二 | Diary of Resnais the Smith, Part II | 鍛冶屋レネの日記・その二 | **Nhật ký thợ rèn Resnais · Phần II** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 骑士团誓言 | The Order's Oath | 騎士団の宣言 | **Lời Thề Hội Hiệp Sĩ** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 椋的信件 | Letter from Starling | リョウの手紙 | **Thư của Starling** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 冷凝中枢 | Coolant Hub | 冷却中枢 | **Trung Tâm Ngưng Lạnh** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 冷凝剂 | Coolant | 冷却剤 | **Chất Ngưng Lạnh** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 夏塔拉大厅 | Great Hall of Shadarra | シャダラのホール | **Đại Sảnh Shadarra** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 人形灰体 | Humanoid Symbiont | 人型灰体 | **Thể Xám Hình Người** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 星 | Astero | アステロ | **Astero** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 日风港开埠纪念 | Opening Celebrations of Port Windward | 日風港開港記念 | **Kỷ niệm khai trương Cảng Nhật Phong** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 《颂夜》 | Ode to the Night | 『星夜頌歌』 | **Tụng Đêm** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 《斑斓》 | Resplendent Soul | 『虹色の生命』 | **Sắc Màu Rực Rỡ** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 《欢迎来到白银之乡》 | Welcome to Argentum Shadarra | 『白銀郷へようこそ』 | **Chào Mừng Đến Xứ Bạch Ngân** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 幽魂留下的卷轴 | Scroll of a Wraith | レイスが残した巻物 | **Cuộn Giấy Của U Hồn** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 女孩的谜题 | Girl's Riddle | 女の子の謎の言葉 | **Câu Đố Của Cô Bé** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 莱拉 | Laylah | ライラ | **Laylah** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |
| 调查记录上交责任书 | Submission of Records Gathered from this Investigation | 調査記録提出申告書 | **Báo Cáo Trách Nhiệm Bàn Giao Hồ Sơ Điều Tra** | `💬 OPEN` | Tiêu đề mục Sổ tay Hành trình (`HandbookDiary`). |

&lt;/details&gt;

## 6. Hệ thống, Chỉ số, Chiến đấu, Kỹ năng & Từ khóa `[keyword=...]`

### 6.1. Từ khóa cơ chế chiến đấu & Chỉ số cốt lõi

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 活性 / 生命值 | Vitality / HP | 活性 / HP | **Sinh Lực** | `🔒 LOCKED` | Chỉ số máu của nhân vật & kẻ địch. |
| 稳定性 | Balance | 安定性 | **Độ Ổn Định** | `🔒 LOCKED` | Thanh cân bằng; phá vỡ sẽ gây Choáng / Phá vỡ. |
| 回光 / 匿影 | Warding Light / Shadow Shift | 回光 / 匿影 | **Đỡ Đòn / Né Tránh** | `🔒 LOCKED` | Hai thao tác phòng thủ chuẩn xác thời gian thực. |
| 莱拉浪涌 | Laylah Surge | ライラサージ | **Sóng Trào Laylah** | `🔒 LOCKED` | Thanh năng lượng Tuyệt Kỹ. |
| 击飞 / 浮空 | Lift / Airborne | 打ち上げ / 空中 | **Hất Tung / Lơ Lửng** | `🔒 LOCKED` | Từ khóa `[keyword=skill_keyword_HitFly]`. |
| 击倒 / 倒地 | Knock down / Downed | ダウン / 転倒 | **Đánh Ngã / Ngã Đất** | `🔒 LOCKED` | Từ khóa `[keyword=skill_keyword_HitDown]`. |
| 击坠 | Drop | 打ち落とす | **Đập Xuống** | `🔒 LOCKED` | Từ khóa `[keyword=skill_keyword_KnockDown]`. |
| 浮空追击 / 倒地追击 | Aerial / Downed strike | 空中追撃 / 転倒追撃 | **Truy kích Lơ Lửng / Truy kích Ngã Đất** | `🔒 LOCKED` | Hiển thị nhanh trên UI combo (`Battle_ComboCheck_*`). |
| 浮空击溃！ / 倒地击溃！ | Aerial / Downed break! | 空中撃倒！ / 転倒撃倒！ | **Phá vỡ Lơ Lửng! / Phá vỡ Ngã Đất!** | `🔒 LOCKED` | Trạng thái phá vỡ liên kích. |
| 聚拢 / 先攻 / 终结 | Pull in / First move / Empowered | 集合 / 初発 / 痛撃 | **Gom Mục Tiêu / Tiên Phong / Kết Liễu** | `🔒 LOCKED` | Nhãn thao tác chiến đấu trên giao diện. |
| 共轭印记 | [Anchor Marked] | 共役印 | **Dấu Ấn Neo** | `🔒 LOCKED` | Hiệu ứng đặc biệt của bộ Khóa Laylah Hải Đăng (*Njoror* / *Hofum* / *Horgum*). |
| 满溢 | Overflow | オーバーフロー | **Tràn Đầy** | `🔒 LOCKED` | Trạng thái Nguyên Chất dồi dào tối đa. |

### 6.2. Kỹ năng nhân vật (`HeroSkill`) & Đặc tính (`Trait`)

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Xem chi tiết Kỹ năng &amp; Đặc tính (52 mục)&lt;/strong&gt;&lt;/summary&gt;

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 升皎弦 | Rising Crescent | 昇月撃 | **Thăng Kiểu Huyền** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 碎冰魄 | Shattering Thrust | 幻月砕き | **Toái Băng Phách** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 斩盈溢 | Orbits of Auros | 月白斬り | **Trảm Doanh Dật** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 凝粹霜满 | Burst of Purity | 無垢なる清輝 | **Ngưng Túy Sương Mãn** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 银光倾泻 | Auroblast | 砕け散る銀光 | **Ngân Quang Khuynh Tả** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 寒光散乱 | Cold Vortex | 揺らぎ寒光 | **Hàn Quang Tán Loạn** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 斩零落 | Winnower of Auros | 月白斬り・極 | **Trảm Linh Lạc** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 直环焰 | Fire Hew | 炎威斬 | **Trực Hoàn Diễm** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 叠影交错 | Umbral Crosscut | 切裂斬 | **Điệp Ảnh Giao Thác** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 黑焰冲日 | Dark Sunrise | 破竹斬 | **Hắc Diễm Xung Nhật** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 复归反射 | Skirmish Reflex | 乱流斬 | **Phục Quy Phản Xạ** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 陀螺透 | Whirling Cleave | 旋回斬 | **Đà Loa Thấu** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 弥焰斩 | Swooping Falchion | 落焔斬 | **Di Diễm Trảm** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 速影追 | Umbral Flurry | 速影撃 | **Tốc Ảnh Truy** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 逐影追 | Umbral Spin | 幻影撃 | **Trục Ảnh Truy** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 风影追 | Umbral Twister | 風影撃 | **Phong Ảnh Truy** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 黄金钩爪 | Gold Claws | 鋭爪猛撃 | **Hoàng Kim Câu Trảo** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 黄金翼扫 | Gold Swipe | 黄金翼掃 | **Hoàng Kim Dực Tảo** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 黄金扑袭 | Gold Pounce | 梟猛急襲 | **Hoàng Kim Phác Tập** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 黄金甩尾 | Gold Whiplash | 尾羽薙倒 | **Hoàng Kim Súy Vĩ** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 黄金猛浪 | Gold Tsunami Slam | 猛禽突進 | **Hoàng Kim Mãnh Lãng** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 黄金垂坠 | Gold Astrosmash | 鳥獣落撃 | **Hoàng Kim Thùy Trụy** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 风鸣腔 | Roiling Clasp | 紫電 | **Phong Minh Khang** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 风透膛 | Mending Coil | 清風 | **Phong Thấu Đường** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 锈焰重燃 | Rustfyre Ignition | 銹焔の爆燃 | **Tú Diễm Trùng Nhiên** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 鼎垂千轫 | Foundry Cleave | 地鳴り | **Đỉnh Thùy Thiên Nhận** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 锈焰轮转 | Rustfyre Gyro | 銹焔の渦巻 | **Tú Diễm Luân Chuyển** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 鼎垂回旋 | Foundry Riven | 岩刺し | **Đỉnh Thùy Hồi Toàn** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 锈焰直刃 | Rustfyre Eruption | 銹焔の焚焼 | **Tú Diễm Trực Nhẫn** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 鼎垂千轮 | Foundry Splitter | 山揺れ | **Đỉnh Thùy Thiên Luân** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 该技能将为我方单位施加<color=#03887d>增益效果&lt;/color&gt; | This skill can <color=#03887d>buff&lt;/color&gt; our party members. | このスキルは味方に<color=#03887d>バフ&lt;/color&gt;を付与する | **Kỹ năng này ban <color=#03887d>hiệu ứng tăng cường&lt;/color&gt; cho phe ta.** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 该技能将为敌方单位施加<color=#03887d>减益效果&lt;/color&gt; | This skill can <color=#03887d>debuff&lt;/color&gt; enemy units. | このスキルは敵に<color=#03887d>デバフ&lt;/color&gt;を付与する | **Kỹ năng này gắn <color=#03887d>hiệu ứng bất lợi&lt;/color&gt; lên kẻ địch.** | `💬 OPEN` | Nguồn: `HeroSkill.csv` — giữ ngắn gọn vừa khung UI. |
| 开合波动 | Volatile Waveform | 開合波動 | **Dao Động Khai Hợp** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 能量装置 | Energy Gear | エネルギーギア | **Thiết Bị Năng Lượng** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 怒气积攒 | Seething Anger | 怒気蓄積 | **Tích Tụ Nộ Khí** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 双流汇聚 | Twin Cascade | 双流会合 | **Song Lưu Hội Tụ** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 锻造山岳 | Mountain Forge | 山岳鍛造 | **Đoán Tạo Sơn Nhạc** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 双向控制 | Duality Control | 双月転換 | **Kiểm Soát Hai Chiều** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 月华流转 | Aurolight Javelin | 月華流転 | **Nguyệt Hoa Lưu Chuyển** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 月水纹 | Moon Ripple | 月下波紋 | **Nguyệt Thủy Văn** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 动能流转 | Dynamic Flow | 動力循環 | **Động Năng Lưu Chuyển** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 环影幻象 | Shadowreath Falchion | 冥闇斬 | **Hoàn Ảnh Huyễn Tượng** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 弓影刻 | Crescent Umbra | 弓影斬 | **Cung Ảnh Khắc** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 怒气承载 | Furious Duty | 激怒奮発 | **Gánh Chịu Nộ Khí** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 黄金交界 | Chimera Ultragold | 爆炎突貫 | **Hoàng Kim Giao Giới** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 自动援护 | Auto-Assist | 自動援護 | **Tự Động Chi Viện** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 风起月咏 | Grasp of the Stars | 星降一閃 | **Phong Khởi Nguyệt Vịnh** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 量材为用 | Material Feed | 適材適所 | **Lượng Tài Vi Dụng** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 百巧千工 | Artisan | 百錬成鋼 | **Bách Xảo Thiên Công** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 锈蚀鼎岳 | Rustforge Crucible | 銹蝕の晶塚 | **Tú Thực Đỉnh Nhạc** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 精准化解-招架 | Obscuran Maneuver: Warding Light | 光影協同-ブロック | **Hóa Giải Chuẩn Xác - Đỡ Đòn** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |
| 精准化解-闪避 | Obscuran Maneuver: Shadow Shift | 光影協同-回避 | **Hóa Giải Chuẩn Xác - Né Tránh** | `💬 OPEN` | Nguồn: `Trait.csv` — giữ ngắn gọn vừa khung UI. |

&lt;/details&gt;

### 6.3. Lõi Entropy (`Magic`) & Đồng Quỹ (`Perk`)

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Xem chi tiết Lõi Entropy &amp; Đồng Quỹ (81 mục)&lt;/strong&gt;&lt;/summary&gt;

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 熵核·乱刃 | EP: Razor Gale | エントロピース・乱舞 | **Lõi Entropy: Loạn Nhẫn** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 针对<color=#03887d>浮空&lt;/color&gt;敌方 | Counters <color=#03887d>airborne&lt;/color&gt; enemies. | <color=#03887d>漂空&lt;/color&gt;状態の敵の場合 | **Khắc chế địch <color=#03887d>Lơ Lửng&lt;/color&gt;.** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·悬风 | EP: Gust | エントロピース・竜巻 | **Lõi Entropy: Huyền Phong** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·强雷 | EP: Lightning | エントロピース・天雷 | **Lõi Entropy: Cường Lôi** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 针对<color=#03887d>导体&lt;/color&gt;敌方 | Counters <color=#03887d>Conductive&lt;/color&gt; enemies. | <color=#03887d>導体&lt;/color&gt;特性の敵の場合 | **Khắc chế địch <color=#03887d>Dẫn điện&lt;/color&gt;.** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·光屏 | EP: Barrier | エントロピース・守護 | **Lõi Entropy: Quang Bình** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 抵御高额伤害 | Blocks massive DMG. | 大ダメージを防ぐ | **Chặn lượng sát thương lớn.** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·雷场 | EP: Arc Field | エントロピース・雷場 | **Lõi Entropy: Lôi Trường** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·三段雷 | EP: Triple Bolt | エントロピース・三段雷 | **Lõi Entropy: Tam Đoạn Lôi** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·冲击 | EP: Impact | エントロピース・衝撃 | **Lõi Entropy: Xung Kích** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 针对<color=#03887d>稳固&lt;/color&gt;敌方 | Counters <color=#03887d>Stable&lt;/color&gt; enemies. | <color=#03887d>堅固&lt;/color&gt;特性の敵の場合 | **Khắc chế địch <color=#03887d>Vững chắc&lt;/color&gt;.** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·强击 | EP: Smite | エントロピース・空爆 | **Lõi Entropy: Cường Kích** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·云火 | EP: Igneous | エントロピース・風火 | **Lõi Entropy: Vân Hỏa** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·震弦 | EP: Concussion | エントロピース・震動 | **Lõi Entropy: Chấn Huyền** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·强风 | EP: Tempest | エントロピース・疾風 | **Lõi Entropy: Cuồng Phong** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·强焰 | EP: Blaze | エントロピース・火焔 | **Lõi Entropy: Cường Diễm** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·回潮 | EP: Mender | エントロピース・回流 | **Lõi Entropy: Hồi Triều** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 恢复生命值 | Restores Vitality. | 活性値回復 | **Hồi phục Sinh Lực.** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 熵核·镏丸 | EP: Cluster | エントロピース・榴弾 | **Lõi Entropy: Lưu Hoàn** | `💬 OPEN` | Nguồn: `Magic.csv`. |
| 活性强化 | Vitality Perk | 活性強化 | **Cường Hóa Sinh Lực** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 防御强化 | Defense Perk | 防御強化 | **Cường Hóa Phòng Thủ** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 力量强化 | Strength Perk | 攻撃強化 | **Cường Hóa Sức Mạnh** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 暴击率强化 | Criticals Perk | 会心率強化 | **Cường Hóa Tỉ Lệ Bạo** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 暴击伤害强化 | Critical Damage Perk | 会心ダメージ強化 | **Cường Hóa ST Bạo Kích** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 跃迁强化 | Transit Perk | 遷移強化 | **Cường Hóa Bước Nhảy** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 隧穿强化 | Penetrate Perk | 貫通強化 | **Cường Hóa Xuyên Thấu** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 晶相强化 | Lattice Perk | 晶相強化 | **Cường Hóa Tinh Thể** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 激发强化 | Excite Perk | 励起強化 | **Cường Hóa Kích Phát** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 活化强化 | Valence Perk | 結合強化 | **Cường Hóa Hoạt Hóa** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero01_skill1# | Drill: #hero01_skill1# | 研鑽・#hero01_skill1# | **Luyện tập · #hero01_skill1#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero01_skill6# | Drill: #hero01_skill6# | 研鑽・#hero01_skill6# | **Luyện tập · #hero01_skill6#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero01_skill7# | Drill: #hero01_skill7# | 研鑽・#hero01_skill7# | **Luyện tập · #hero01_skill7#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero01_skill8# | Drill: #hero01_skill8# | 研鑽・#hero01_skill8# | **Luyện tập · #hero01_skill8#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 盈虚 | Wane | 盈虚 | **Doanh Hư** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 霰雪 | Blistering Snow | 雪霰 | **Tản Tuyết** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 清昼 | Glistening Day | 清昼 | **Thanh Trú** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 孤弓 | Lone Bow | 孤弓 | **Cô Cung** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 追露 | Blue Moon's Dew | 追露 | **Truy Lộ** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 光晕 | Dazzling Halo | 光暈 | **Quang Vận** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 粒聚焦 | Particle Focus | 粒子収束 | **Hội Tụ Hạt** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 波调谐 | Wave Focus | 波動調和 | **Điều Hòa Sóng** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero02_skill3# | Drill: #hero02_skill3# | 研鑽・#hero02_skill3# | **Luyện tập · #hero02_skill3#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero02_skill4# | Drill: #hero02_skill4# | 研鑽・#hero02_skill4# | **Luyện tập · #hero02_skill4#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero02_skill5# | Drill: #hero02_skill5# | 研鑽・#hero02_skill5# | **Luyện tập · #hero02_skill5#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero02_skill6# | Drill: #hero02_skill6# | 研鑽・#hero02_skill6# | **Luyện tập · #hero02_skill6#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 叠影 | Stacking Shade | 雲影 | **Điệp Ảnh** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 陷影 | Umbral Trap | 残影 | **Hãm Ảnh** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 逐影 | Shadow Ambush | 閃影 | **Trục Ảnh** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 聚影 | Shade Focus | 孤影 | **Tụ Ảnh** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 重影 | Umbral Magnify | 照影 | **Trùng Ảnh** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 环影 | Shadow Dance | 疎影 | **Hoàn Ảnh** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero03_skill3# | Drill: #hero03_skill3# | 研鑽・#hero03_skill3# | **Luyện tập · #hero03_skill3#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero03_skill4# | Drill: #hero03_skill4# | 研鑽・#hero03_skill4# | **Luyện tập · #hero03_skill4#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero03_skill5# | Drill: #hero03_skill5# | 研鑽・#hero03_skill5# | **Luyện tập · #hero03_skill5#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero03_skill6# | Drill: #hero03_skill6# | 研鑽・#hero03_skill6# | **Luyện tập · #hero03_skill6#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 发怒 | Ferocity | 怒火 | **Phát Nộ** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 易怒 | Hairy Trigger | 易怒 | **Dịch Nộ** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 狂怒 | Vehemence | 震怒 | **Cuồng Nộ** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 激怒 | Bottled Anger | 激怒 | **Kích Nộ** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 余怒 | Lingering Fury | 怒涛 | **Dư Nộ** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 持怒 | Undying Rage | 怒鳴 | **Trì Nộ** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 萧瑟 | Nova Grip | 蕭索 | **Tiêu Sắt** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 和畅 | Curative Harmony | 諧和 | **Hòa Sướng** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 拂面 | Succor of Pain | 微風 | **Phất Diện** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 怒号 | Roaring Storm | 怒号 | **Nộ Hào** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 肆纵 | Merging Cyclone | 恣意 | **Tứ Túng** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 乱叶 | Violent Gale | 乱葉 | **Loạn Diệp** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 侵袭 | Disorienting Aid | 強襲 | **Xâm Tập** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 摧朽 | Terminus Est | 枯朽 | **Tồi Hủ** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 推浪 | Breaking Swell | 荒波 | **Thôi Lãng** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 扩波 | Annealing Wave | 逆浪 | **Khuếch Ba** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 浪袭 | Crashing Wave | 風浪 | **Lãng Tập** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 月影 | Moon Shadow | 星降 | **Nguyệt Ảnh** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero05_skill5# | Drill: #hero05_skill5# | 研鑽・#hero05_skill5# | **Luyện tập · #hero05_skill5#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 研习·#hero05_skill6# | Drill: #hero05_skill6# | 研鑽・#hero05_skill6# | **Luyện tập · #hero05_skill6#** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 填筑 | Double Feed | 装填 | **Điền Trúc** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 铸冶 | Full Arsenal | 鍛冶 | **Chú Dã** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 重铸 | Forgemaster | 再鍛造 | **Trùng Chú** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 层峦 | Folded Iron | 連山 | **Tầng Loan** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 巅崖 | Fallen Zenith | 絶壁 | **Điên Nhai** | `💬 OPEN` | Nguồn: `Perk.csv`. |
| 登峰 | Peak Recovery | 登頂 | **Đăng Phong** | `💬 OPEN` | Nguồn: `Perk.csv`. |

&lt;/details&gt;

### 6.4. Trạng thái & Hiệu ứng (`Buff`–`Buff4`)

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Xem chi tiết Trạng thái &amp; Buff (78 mục)&lt;/strong&gt;&lt;/summary&gt;

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 拮抗反应 | Tolerance | 拒絶反応 | **Phản Ứng Đối Kháng** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 痛觉封闭 | Analgesia | 痛覚遮断 | **Phong Bế Đau Đớn** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 熵核.光屏 | Entropith: Barrier | エントロピース・守護 | **Lõi Entropy: Quang Bình** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 力量琥珀 | Attack Amber | 攻撃琥珀 | **Hổ Phách Sức Mạnh** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 爆流琥珀 | Burst Amber | 爆流琥珀 | **Hổ Phách Bộc Lưu** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 强流琥珀 | Flux Amber | 強流琥珀 | **Hổ Phách Cường Lưu** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 硬化琥珀 | Hardening Amber | 硬化琥珀 | **Hổ Phách Cứng Hóa** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 殊流琥珀 | Stimulant Amber | 死闘琥珀 | **Hổ Phách Kích Lưu** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 兑流琥珀 | Frenzy Amber | 覚醒琥珀 | **Hổ Phách Cuồng Lưu** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 竭力琥珀 | Overload Amber | 傾注琥珀 | **Hổ Phách Kiệt Lực** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 风味炒甘草 | Fried Licosphere | 甘草玉の風味炒め | **Cam Thảo Xào Hương Vị** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 升级版风味炒甘草 | Fried Licosphere Plus | 甘草玉の贅沢風味炒め | **Cam Thảo Xào Hương Vị+** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 共轭印记 | Anchor Marked | 共軛刻印 | **Ấn Liên Hợp** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 共轭印记.起锚 | Anchor Weighed | 共軛刻印・抜錨 | **Ấn Liên Hợp: Nhổ Neo** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 浮空击溃 | Aerial Break | 空中撃倒 | **Phá Vỡ Lơ Lửng** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 倒地击溃 | Downed Break | 転倒撃倒 | **Phá Vỡ Ngã Đất** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 高大 | Giant | 巨体 | **Khổng Lồ** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 盈虚.盈 | Wax | 盈虚・盈 | **Doanh Hư · Doanh** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 盈虚.虚 | Wane | 盈虚・虚 | **Doanh Hư · Hư** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 风痕 | Wind Trace | 風花 | **Phong Ngân** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 躁动 | Annoyed | 焦燥 | **Bất An** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 充盈 | Fully Charged | 満タン | **Tràn Đầy** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 扇叶破损.壹 | Fan Shattered I | 破損した羽根・壱 | **Cánh Quạt Hỏng I** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 扇叶破损.贰 | Fan Shattered II | 破損した羽根・弐 | **Cánh Quạt Hỏng II** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 扇叶破损.叁 | Fan Shattered III | 破損した羽根・参 | **Cánh Quạt Hỏng III** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 虚弱 | Weakened | 衰弱 | **Suy Yếu** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 松散 | Scattered | 散開 | **Tán Rã** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 夺取星尘 | Astrite Nabbed | アストリス強奪 | **Cướp Tinh Trần** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 准备开溜 | Run For It | 脱走準備 | **Chuẩn Bị Chuồn** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 姿态不稳 | Imbalanced | 平衡失調 | **Mất Thăng Bằng** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 耐心 | Patience | 忍耐 | **Kiên Nhẫn** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 欣慰 | Content | 満足 | **Hài Lòng** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 重振 | Reinvigorated | 再起 | **Chấn Chỉnh** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 共鸣 | Resonance | 共鳴 | **Cộng Hưởng** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 枯竭 | Withering | 枯渇 | **Cạn Kiệt** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 强行军 | Forced March | 強行 | **Cưỡng Hành Quân** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 涌动 | Surge | 逆巻 | **Dâng Trào** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 同调反应 | Harmonic Reaction | 調和 | **Phản Ứng Đồng Điệu** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 施 | Morphlink | 連結 | **Thi Triển** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 承 | Parasitize | 共生 | **Thừa Hưởng** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 坚守 | Stalwart | 堅牢 | **Kiên Thủ** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 溃阵 | Broken | 破陣 | **Vỡ Trận** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 如炬 | Burning Torch | 昂揚 | **Như Đuốc** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 威能 | Fueled | 奮起 | **Uy Năng** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 召龙 | Summon Wyrm | 飛龍召喚 | **Triệu Long** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 召鹰 | Summon Eagle | 飛鷹召喚 | **Triệu Ưng** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 炎阳 | Fire of Utu-Vvan | 炎陽 | **Viêm Dương** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 满溢 | Overflow | 充溢 | **Tràn Đầy** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 瘫痪 | Paralyzed | 麻痺 | **Tê Liệt** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 蜡翼 | Wax Wing | 鶴翼 | **Cánh Sáp** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 炽阳 | Blazing Sun | 陽炎 | **Xích Dương** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 胆怯 | Timid | 怖気 | **Nhút Nhát** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 制御灰体 | Deter Symbiont | 灰体制御 | **Chế Ngự Thể Xám** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 铸冶.战锤 | Forged Hammer | 鍛冶・ハンマー | **Chú Dã · Chiến Chùy** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 铸冶.大剑 | Forged Claymore | 鍛冶・大剣 | **Chú Dã · Đại Kiếm** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 回旋 | Hyperspin | 回旋 | **Hồi Toàn** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 狂暴 | Vexed | 狂暴 | **Cuồng Nộ** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 失衡 | Imbalance | 脆弱 | **Thất Hành** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 深渊 | Abyssal | 修羅 | **Thâm Uyên** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 潜沙 | Burrowing | 潜伏 | **Tiềm Sa** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 汇聚 | Priming | 結集 | **Hội Tụ** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 蓄能 | Energize | 蓄積 | **Tích Năng** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 蓄力 | Power Up | 蓄力 | **Tụ Lực** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 严阵 | Steadfast | 堅陣 | **Nghiêm Trận** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 防御 | Defending | 防御 | **Phòng Thủ** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 破损 | Overwhelmed | 破損 | **Vỡ Giáp** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 意志 | Grit | 窮地 | **Ý Chí** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 盛怒 | Fury | 暴怒 | **Thịnh Nộ** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 决绝 | Decisive | 決然 | **Quyết Tuyệt** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 弹跳 | Bounce | 旋風 | **Đàn Khiêu** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 闷燃 | Smolder | 爆燃 | **Âm Ỉ** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 合奏 | Ensemble | 合奏 | **Hợp Tấu** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 断角 | Broken Horn | 角折 | **Gãy Sừng** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 残骸 | Carcass | 残骸 | **Tàn Hài** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 破绽 | Weakpoint | 破綻 | **Sơ Hở** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 反抗.单体 | Single Tolerance | 反抗・単体 | **Đối Kháng · Đơn** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 反抗.群体 | Mass Tolerance | 反抗・群体 | **Đối Kháng · Quần** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |
| 接地 | Rooted | 不動 | **Bám Đất** | `💬 OPEN` | Tên trạng thái / hiệu ứng chiến đấu (cần cực ngắn để không tràn icon). |

&lt;/details&gt;

## 7. Sinh vật Tinh Trần, Kẻ địch, Vật phẩm, Công thức & Khóa Laylah

### 7.1. Sinh vật Tinh Trần, Kẻ địch & Boss

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Xem danh sách Sinh vật &amp; Kẻ địch (55 mục)&lt;/strong&gt;&lt;/summary&gt;

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 薪格森幽魂 | Zin-Gerzen Wraith | ジングゼンのレイス | **U Hồn Zin-Gerzen** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 幽魂.同调 | Binding Wraith | バインドレイス | **U Hồn · Đồng Điệu** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 幽魂.吸食 | Siphoning Wraith | サイフォンレイス | **U Hồn · Hấp Thực** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 特赫莱特.蓝 | Blue Trygonyte | ブルーテヘレット | **Trygonyte Lam** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 特赫莱特.红 | Red Trygonyte | レッドテヘレット | **Trygonyte Đỏ** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 特赫莱特.诱导 | Vex Trygonyte | ベックステヘレット | **Trygonyte Kích Nộ** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 娜杰拉 | Najara | ナジェラ | **Najara** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 娜杰拉.铎金 | Doro Najara | ドロナジェラ | **Najara Doronium** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 娜杰拉.宝矿 | Auro Najara | アウロナジェラ | **Najara Bảo Khoáng** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 娜杰拉.锈斑 | Rustspot Najara | マダラナジェラ | **Najara Rỉ Sét** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 斯卡列普 | Scarb | スカープ | **Scarb** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 库奇奇奇 | Koúkekeke | クキキキ | **Koúkekeke** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 库奇.异化 | Prisma Koúke | プリズムクキ | **Koúke Dị Hóa** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 库奇.巨变 | Fusion Koúke | ジャイアントクキ | **Koúke Hợp Thể** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 库奇.虚弱 | Feeble Koúke | ウィークンクキ | **Koúke Suy Nhược** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 卡普普帕 | Kapupupa | カププパ | **Kapupupa** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 伊利斯.白 | White Iris | ホワイトイリス | **Iris Trắng** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 伊利斯.黑 | Black Iris | ブラックイリス | **Iris Đen** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 赫 | Hearth | ハース | **Hearth** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 夏塔拉女人 | Shadarrish Woman | シャダラの女性 | **Phụ Nữ Shadarra** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 椋 | Starling | リョウ | **Starling** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 啾呦呦 | Juyoyo | ジュヨヨ | **Juyoyo** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 尖刺啾呦呦 | Thorny Juyoyo | トゲジュヨヨ | **Juyoyo Gai Nhọn** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 幼体啾呦呦 | Juvenile Juyoyo | ヨウタイジュヨヨ | **Juyoyo Non** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 布雷啾恩 | Brayjon | ブレージョン | **Brayjon** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 伴生啾呦呦 | Symbiotic Juyoyo | キョウセイジュヨヨ | **Juyoyo Đồng Hành** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 骑乘啾呦呦 | Mount Juyoyo | マウントジュヨヨ | **Juyoyo Cưỡi** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 马斯噶拉.红 | Red Mascarar | レッドマスカ | **Mascarar Đỏ** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 马斯噶拉.蓝 | Blue Mascarar | ブルーマスカ | **Mascarar Lam** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 马斯噶拉.黄 | Yellow Mascarar | イエローマスカ | **Mascarar Vàng** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 流民战士.黑衣 | Darkrobe Reaver | 黒装備の戦士 | **Chiến Binh Lưu Vong Áo Đen** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 流民战士.白衣 | Palerobe Reaver | 白装備の戦士 | **Chiến Binh Lưu Vong Áo Trắng** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 水手.黑衣 | Darkrobe Sailor | 黒装備の船員 | **Thủy Thủ Áo Đen** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 水手.白衣 | Palerobe Sailor | 白装備の船員 | **Thủy Thủ Áo Trắng** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 夏塔拉战士 | Shadarrish Warrior | シャダラの戦士 | **Chiến Binh Shadarra** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 召唤师 | Summoner | 召喚士 | **Triệu Hồi Sư** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 精英舵手 | Coxswain | 精鋭舵手 | **Lái Tàu Tinh Nhuệ** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 精英舵手.赤眼 | Bloodgaze Helm | 赤い目の精鋭舵手 | **Lái Tàu Tinh Nhuệ · Xích Nhãn** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 莱 | Lam | Λ | **Lam** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 灰体 | Symbiont | 灰体 | **Thể Xám** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 灰体.监管 | Monitor Symbiont | 灰体・監視 | **Thể Xám · Giám Sát** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 灰体.爆破 | Blast Symbiont | 灰体・爆炎 | **Thể Xám · Bạo Phá** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 灰体.重械 | Armor Symbiont | 灰体・覆面 | **Thể Xám · Trọng Giáp** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 灰体.巨物 | Colossal Symbiont | 灰体・巨躯 | **Thể Xám · Cự Vật** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 灰体.巨幕 | Curtain Symbiont | 灰体・巨体 | **Thể Xám · Cự Mạc** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 灰体.巨墙 | Bulwark Symbiont | 灰体・巨壁 | **Thể Xám · Cự Tường** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 夏塔拉士兵 | Shadarrish Soldier | シャダラの兵士 | **Binh Sĩ Shadarra** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 监管者 | Monitor | 監視者 | **Giám Sát Viên** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 星 | Astero | アステロ | **Astero** | `🔒 LOCKED` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 警惕 | Alert | 警戒 | **Cảnh giác** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 愤怒 | Angry | 憤怒 | **Phẫn nộ** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 狂暴 | Vexed | 激昂 | **Cuồng nộ** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 虚弱 | Weakened | 衰弱 | **Suy yếu** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 防守 | Defensive | 防御 | **Phòng thủ** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |
| 背水一战 | No Retreat | 決戦 | **Quyết tử** | `💬 OPEN` | Sinh vật / Kẻ địch (`Monster.csv`). |

&lt;/details&gt;

### 7.2. Hệ thống Khóa Laylah (`Laylah-Keys`)

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Xem danh sách Khóa Laylah (12 mục)&lt;/strong&gt;&lt;/summary&gt;

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 尼奥铎 | Njoror | ニョロル | **Njoror** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 霍弗铎 | Hofum | ホファム | **Hofum** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 霍贡铎 | Horgum | ホルゴム | **Horgum** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 艾克查恩 | Ek-Zam | エクシャーン | **Ek-Zam** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 苔赫莱柏 | Takh-Rabb | タクラブ | **Takh-Rabb** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 莫提斯达毕 | Mot-Sitab | モティシテブ | **Mot-Sitab** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 奥弗达比利 | Alf-Tabil | アルフタビル | **Alf-Tabil** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 道本赫拉 | Daben-Khra | ダベンカラ | **Daben-Khra** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 费林艾克 | Firin-Ek | フィリンエク | **Firin-Ek** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 弗胥赫拉 | Fush-Khra | フシュカラ | **Fush-Khra** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 娜本达比利 | Naben-Tabil | ナブンタビル | **Naben-Tabil** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |
| 那本德赛斯 | Nab-Dazas | ナブダザス | **Nab-Dazas** | `🔒 LOCKED` | Tên riêng Khóa Laylah — giữ nguyên gốc EN trên toàn bộ giao diện. |

&lt;/details&gt;

### 7.3. Nguyên liệu, Món ăn, Công thức & Vật phẩm nhiệm vụ

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Xem toàn bộ Vật phẩm &amp; Công thức (217 mục)&lt;/strong&gt;&lt;/summary&gt;

| Tiếng Trung (ZH) | Tiếng Anh (EN) | Tiếng Nhật (JP) | Việt hóa hiện tại (VI) | Trạng thái | Ghi chú ngữ cảnh / Quy tắc dùng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 任务获得 | Quest | 任務から獲得 | **Nhiệm vụ** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 怪物掉落 | Monsters | ドロップから獲得 | **Quái vật rơi** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| <color=#03887d>导体&lt;/color&gt;类怪物掉落 | <color=#03887d>Conductive&lt;/color&gt; monsters | <color=#03887d>導体&lt;/color&gt;類の敵からドロップ | **Quái vật <color=#03887d>Dẫn điện&lt;/color&gt;** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| <color=#03887d>稳固&lt;/color&gt;类怪物掉落 | <color=#03887d>Stable&lt;/color&gt; monsters | <color=#03887d>堅固&lt;/color&gt;類の敵からドロップ | **Quái vật <color=#03887d>Vững chắc&lt;/color&gt;** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| <color=#03887d>漂浮&lt;/color&gt;类怪物掉落 | <color=#03887d>Floating&lt;/color&gt; monsters | <color=#03887d>浮遊&lt;/color&gt;類の敵からドロップ | **Quái vật <color=#03887d>Bay lơ lửng&lt;/color&gt;** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| <color=#03887d>易燃&lt;/color&gt;类怪物掉落 | <color=#03887d>Flammable&lt;/color&gt; monsters | <color=#03887d>可燃&lt;/color&gt;類の敵からドロップ | **Quái vật <color=#03887d>Dễ cháy&lt;/color&gt;** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 探索发现 | Exploration | 探索から入手 | **Khám phá** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 商人出售 | Merchants | 商人から購入 | **Thương nhân** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 虚闪生物诱导仪 | Flashy Lure | フラッシュルアー | **Máy Dụ Sinh Vật Hư Thiểm** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 赫的星尘 | Astrite of Hearth | ハースのアストリス | **Tinh Trần của Hearth** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 玩偶 | Doll | ぬいぐるみ | **Búp Bê** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 机械核心 | Mechatronic Core | 機械コア | **Lõi Cơ Khí** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 风味炒甘草 | Fried Licosphere | 甘草玉の風味炒め | **Cam Thảo Xào Hương Vị** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 超时空银河玛莎拉 | Galactic Masala | 超時空銀河マサラ | **Gia Vị Ngân Hà Masala** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 风信的盒子 | Hyacinth's Box | ヒヤシンスの箱 | **Chiếc Hộp của Hyacinth** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 银河水瓶 | Cosmaquarius | 銀河の瓶 | **Bình Thủy Ngân Hà** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 车辆启动器 | Coach Activator | 車両起動器 | **Bộ Khởi Động Xe** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 骨笛 | Bone Whistle | 骨笛 | **Sáo Xương** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 乐谱《远风》 | Farside Wind Score | 楽譜『遠い風』 | **Bản Nhạc &lt;i&gt;Viễn Phong&lt;/i&gt;** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 乐谱《远风》（上半） | Farside Wind Score (Left) | 楽譜『遠い風』（左） | **Bản Nhạc &lt;i&gt;Viễn Phong&lt;/i&gt; (Nửa đầu)** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 乐谱《远风》（下半） | Farside Wind Score (Right) | 楽譜『遠い風』（右） | **Bản Nhạc &lt;i&gt;Viễn Phong&lt;/i&gt; (Nửa sau)** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 车站的星尘 | Astrite from the Station | 駅内のアストリス | **Tinh Trần ở Nhà Ga** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 取样仪 | Sampler | サンプル採取器 | **Máy Lấy Mẫu** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 椋的铎金手甲 | Starling's Doronium Gauntlet | リョウのドロニウムの鉄腕 | **Găng Giáp Doronium của Starling** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 石质轴承 | Stone Bearing | 石製のベアリング | **Vòng Bi Đá** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 铁质轴承 | Iron Bearing | 鉄製のベアリング | **Vòng Bi Sắt** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 黑金 | Ebongeld | 黒金 | **Hắc Kim** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 藏有钥匙的胸针 | Brooch with Hidden Key | キーが隠されているプローチ | **Trâm Cài Giấu Chìa Khóa** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 神秘钥匙 | Mysterious Key | 不思議なキー | **Chìa Khóa Bí Ẩn** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 不明生物的鳞片 | Unidentified Scales | 謎の生物の鱗 | **Vảy Sinh Vật Không Rõ** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 无名的星尘堆 | Unknown Astrite | 名もなきアストリスの塊 | **Khối Tinh Trần Vô Danh** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 星尘 | Astrite | アストリス | **Tinh Trần** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 金核莱拉 | Laylah Kernel | 金核ライラ | **Kim Hạch Laylah** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 碎星触手 | Blasting Tentacle | 星砕きの触手 | **Xúc Tu Phá Đá** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 熵核束管 | Entropith Triode | エントロピース増倍管 | **Ống Lõi Entropy** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 强流琥珀 | Flux Amber | 強流琥珀 | **Hổ Phách Cường Lưu** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 力量琥珀 | Attack Amber | 攻撃琥珀 | **Hổ Phách Sức Mạnh** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 兑流琥珀 | Frenzy Amber | 覚醒琥珀 | **Hổ Phách Cuồng Lưu** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 爆流琥珀 | Burst Amber | 爆流琥珀 | **Hổ Phách Bộc Lưu** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| Sa—SDs | Sa-SDs | Sa—SDs | **Sa-SDs** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 活性琥珀 | Vitality Amber | 活性琥珀 | **Hổ Phách Sinh Lực** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 群流琥珀 | Vitaflow Amber | 群流琥珀 | **Hổ Phách Quần Lưu** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 硬化琥珀 | Hardening Amber | 硬化琥珀 | **Hổ Phách Cứng Hóa** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 竭力琥珀 | Overload Amber | 傾注琥珀 | **Hổ Phách Kiệt Lực** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 殊流琥珀 | Stimulant Amber | 死闘琥珀 | **Hổ Phách Kích Lưu** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 类合金外骨骼 | Alloid Shell | 類合金外骨格 | **Vỏ Ngoài Giả Hợp Kim** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 类碳外骨骼 | Carboid Shell | 類炭質外骨格 | **Vỏ Ngoài Giả Carbon** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 炭化筋膜 | Carbonized Fascia | 炭化ファシア | **Màng Gân Carbon Hóa** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 炭化脆膜 | Carbonized Hyaline | 炭化ヒアリン | **Màng Giòn Carbon Hóa** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 生物沉积石 | Bio-deposit | 生物堆積岩 | **Đá Trầm Tích Sinh Học** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 生物沉积石屑 | Bio-debris | 生物堆積岩の欠片 | **Vụn Đá Trầm Tích Sinh Học** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 柔性凝胶 | Molding Jel | 柔性ゲル | **Gel Dẻo** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 纤维果实 | Fibrous Fruit | 繊維果実 | **Quả Sợi** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 纤维种子 | Fibrous Seed | 繊維種子 | **Hạt Sợi** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 块状毛皮 | Matted Fur | 野生獣皮 | **Mảng Da Lông** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 凝胶 | Jel | ゲル | **Gel** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 纤维毛发 | Fibrous Fur | 獣毛繊維 | **Sợi Lông** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 啮虫（涩） | Bitterpot | 苦いポットムシ | **Rệp Mật (Đắng)** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 啮虫（酸） | Sourpot | 酸っぱいポットムシ | **Rệp Mật (Chua)** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 啮虫（蜜） | Honeypot | 甘いポットムシ | **Rệp Mật (Ngọt)** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 啮虫（壳） | Potbug Shell | ポットムシの殻 | **Vỏ Rệp Mật** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 泪晶（涩） | Bitter Tear | 苦い涙晶 | **Lệ Tinh (Đắng)** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 泪晶（蜜） | Sweet Tear | 甘い涙晶 | **Lệ Tinh (Ngọt)** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 月读银 | Silver Mirrormoon | 銀ツキヨミ | **Nguyệt Độc Ngân** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 月读金 | Gold Mirrormoon | 金ツキヨミ | **Nguyệt Độc Kim** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 缇坦米肉 | Titami Meat | ティタミ肉 | **Thịt Titami** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 壳下苔藓 | Shellwort | 殻付き蘚苔 | **Rêu Dưới Vỏ** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 大块壳下苔藓 | Shellwort Mass | 殻付き蘚苔玉 | **Mảng Rêu Dưới Vỏ** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 流流草 | Floweed | 浮流草 | **Cỏ Lưu Lưu** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 致幻蒲公英 | Craver's Puff | 幻影タンポポ | **Bồ Công Anh Ảo Giác** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 滑伞菇 | Smoothcap | 滑笠茸 | **Nấm Dù Trơn** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 萤火石 | Fluorite | 蛍火石 | **Đá Huỳnh Quang** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 甘草球 | Licosphere | 甘草玉 | **Cầu Cam Thảo** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 丛丛蕈 | Stacker Caps | カサムラタケ | **Nấm Tầng** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 生物化石 | Fossil | 生物化石 | **Hóa Thạch Sinh Học** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 生物结石 | Fossil Chip | 生物結石 | **Sỏi Hóa Thạch** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 高密铎 | Dense Doronite | 高密度ドロニウム | **Doronite Đậm Đặc** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 中密铎 | Solid Doronite | 中密度ドロニウム | **Doronite Trung Mật** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 月读饸 | Mirrortack | ツキヨミモッチ | **Bánh Nguyệt Độc** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：月读饸 | Mirrortack | ツキヨミモッチ | **Bánh Nguyệt Độc** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 肉质鲜嫩 | Tender and fresh. | 新鮮で食感も柔らかい | **Mềm và tươi.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 月白霜 | Moon Snow | 月白霜 | **Nguyệt Bạch Sương** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：月白霜 | Moon Snow | 月白霜 | **Nguyệt Bạch Sương** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 一股甜味 | Sweet. | とても甘い | **Ngọt ngào.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 滑溜溜的月白霜 | Slippery Moon Snow | つるつる月白霜 | **Nguyệt Bạch Sương Trơn Mượt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：滑溜溜的月白霜 | Slippery Moon Snow | つるつる月白霜 | **Nguyệt Bạch Sương Trơn Mượt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 一股甜味 | Sweet | とても甘い | **Ngọt ngào** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 苔藓饭 | Moss Rice | 蘚苔丼 | **Cơm Rêu** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：苔藓饭 | Moss Rice | 蘚苔丼 | **Cơm Rêu** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 清爽耐嚼 | Refreshing and chewy. | あっさりした味で歯ごたえがある | **Thanh mát, hơi dai.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 大碗苔藓 | Bowl o'Moss | 蘚苔の和え物 | **Tô Rêu Lớn** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：大碗苔藓 | Bowl o'Moss | 蘚苔の和え物 | **Tô Rêu Lớn** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 口感爽滑 | Refreshing and goes down easily. | さわやかな味わい | **Thanh mát, trơn miệng.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 滑溜溜的大碗苔藓 | Slippery Bowl o'Moss | つるつる蘚苔の和え物 | **Tô Rêu Lớn Trơn Mượt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：滑溜溜的大碗苔藓 | Slippery Bowl o'Moss | つるつる蘚苔の和え物 | **Tô Rêu Lớn Trơn Mượt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 纤纤面 | Fibronoodles | 繊々面 | **Mì Sợi Mảnh** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：纤纤面 | Fibronoodles | 繊々面 | **Mì Sợi Mảnh** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 真难吃 | Terrible. | 不味い | **Quá dở.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 纤纤宽面 | Fibropasta | 繊々太面 | **Mì Sợi Bản To** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：纤纤宽面 | Fibropasta | 繊々太面 | **Mì Sợi Bản To** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 也很难吃 | Disgusting. | これも不味い | **Cũng dở tệ.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 滑溜溜的纤纤宽面 | Slippery Fibropasta | つるつる繊々太面 | **Mì Sợi Bản To Trơn Mượt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：滑溜溜的纤纤宽面 | Slippery Fibropasta | つるつる繊々太面 | **Mì Sợi Bản To Trơn Mượt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 非常难吃 | An abomination. | 非常に不味い | **Dở kinh khủng.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 苦晶冻 | Bitter Tears Jello | 苦い涙晶ジェリー | **Thạch Lệ Đắng** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：苦晶冻 | Bitter Tears Jello | 苦い涙晶ジェリー | **Thạch Lệ Đắng** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 仿佛吃药 | Tastes like medicine. | 薬のような味 | **Như uống thuốc.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 蜜晶冻 | Honey Jello | 甘い涙晶ジェリー | **Thạch Lệ Mật** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：蜜晶冻 | Honey Jello | 甘い涙晶ジェリー | **Thạch Lệ Mật** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 水果味 | Fruity. | フルーツ味 | **Vị trái cây.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：风味炒甘草 | Fried Licosphere | 甘草玉の風味炒め | **Cam Thảo Xào Hương Vị** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 原汁原味的辣 | Unadulterated spice and heat. | 本場の辛さ | **Cay nồng nguyên bản.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 升级版风味炒甘草 | Fried Licosphere Plus | 甘草玉の贅沢風味炒め | **Cam Thảo Xào Hương Vị+** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：升级版风味炒甘草 | Fried Licosphere Plus | 甘草玉の贅沢風味炒め | **Cam Thảo Xào Hương Vị+** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 超级酸 | Super sour. | 超すっぱい | **Siêu chua.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 锈骨棒 | Rustbone | 銹骨棒 | **Que Xương Gỉ** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：锈骨棒 | Rustbone | 銹骨棒 | **Que Xương Gỉ** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 口感硬，费牙 | Tough and overly chewy. | 硬いし顎が痛い | **Cứng, hại răng.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 炭化脆片 | Charred Crisp | 炭化クリスプ | **Bánh Giòn Carbon** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：炭化脆片 | Charred Crisp | 炭化クリスプ | **Bánh Giòn Carbon** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 酥脆 | Crispy. | サクサク | **Giòn tan.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 滑溜溜的炭化脆片 | Slippery Charred Crisp | つるつる炭化クリスプ | **Bánh Giòn Carbon Trơn Mượt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：滑溜溜的炭化脆片 | Slippery Charred Crisp | つるつる炭化クリスプ | **Bánh Giòn Carbon Trơn Mượt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 红.袪曲菌 | Red Buggy Stacks | 赤色のムシソウキン | **Nấm Trùng Đỏ** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：红.袪曲菌 | Red Buggy Stacks | 赤色のムシソウキン | **Nấm Trùng Đỏ** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 黄.袪曲菌 | Yellow Buggy Stacks | 黄色のムシソウキン | **Nấm Trùng Vàng** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：黄.袪曲菌 | Yellow Buggy Stacks | 黄色のムシソウキン | **Nấm Trùng Vàng** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 蓝.袪曲菌 | Blue Buggy Stacks | 青色のムシソウキン | **Nấm Trùng Lam** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：蓝.袪曲菌 | Blue Buggy Stacks | 青色のムシソウキン | **Nấm Trùng Lam** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 没味道 | Tasteless. | 味がしない | **Nhạt nhẽo.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 生流流草 | Raw Floweed | 生浮流草 | **Cỏ Lưu Lưu Sống** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：生流流草 | Raw Floweed | 生浮流草 | **Cỏ Lưu Lưu Sống** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 口感清爽 | Refreshing. | さわやかな味わい | **Thanh mát.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 风干缇坦米肉（含蘸酱） | Titami Jerky (w/Dip) | ティタミの干し肉 | **Thịt Titami Khô (Kèm Sốt Chấm)** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：风干缇坦米肉（含蘸酱） | Titami Jerky (w/Dip) | ティタミの干し肉 | **Thịt Titami Khô (Kèm Sốt Chấm)** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 较硬 | Pretty hard. | 肉が硬い | **Hơi cứng.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 滑流流草 | Smooth Floweed | 滑浮流草 | **Cỏ Lưu Lưu Trộn** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：滑流流草 | Smooth Floweed | 滑浮流草 | **Cỏ Lưu Lưu Trộn** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 清新的蔬菜味 | Tastes like fresh vegetables. | あっさりした野菜の味 | **Vị rau tươi mát.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 甘草球汤 | Licosphere Soup | 甘草玉スープ | **Súp Cầu Cam Thảo** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：甘草球汤 | Licosphere Soup | 甘草玉スープ | **Súp Cầu Cam Thảo** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 普通的蔬菜汤 | Common vegetable soup. | 普通の野菜スープ | **Súp rau bình thường.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 原味缇坦米肉 | Plain Titami | ティタミ肉の煮物 | **Thịt Titami Nguyên Vị** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：原味缇坦米肉 | Plain Titami | ティタミ肉の煮物 | **Thịt Titami Nguyên Vị** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 偏硬，清淡 | Tough and mild. | 固くて味がしない | **Hơi cứng, nhạt.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 甘草球饼 | Licosphere Crisp | 甘草玉クリスプ | **Bánh Cầu Cam Thảo** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 食谱：甘草球饼 | Licosphere Crisp | 甘草玉クリスプ | **Bánh Cầu Cam Thảo** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 酥脆 | Crispy. | サクサク | **Giòn rụm.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 人型生物掉落 | Dropped by humanoid lifeforms. | 人型生物のドロップから獲得 | **Rơi từ sinh vật dạng người.** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 水手.黑衣的食材包 | Dark Rations | 黒装備の船員の食材パック | **Gói Lương Thực Áo Đen** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 流民的食材包 | Reaver Rations | 流浪者の食材パック | **Gói Lương Thực Lưu Vong** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 召唤师的食材包 | Summoner Rations | 召喚士の食材パック | **Gói Lương Thực Triệu Hồi Sư** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 水手.白衣的食材包 | Pale Rations | 白装備の船員の食材パック | **Gói Lương Thực Áo Trắng** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 精英舵手的食材包 | Coxswain Rations | 精鋭舵手の食材パック | **Gói Lương Thực Lái Tàu Tinh Nhuệ** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 水手.黑衣的材料包 | Dark Materials | 黒装備の船員の素材パック | **Gói Nguyên Liệu Áo Đen** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 流民的材料包 | Reaver Materials | 流浪者の素材パック | **Gói Nguyên Liệu Lưu Vong** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 召唤师的材料包 | Summoner Materials | 召喚士の素材パック | **Gói Nguyên Liệu Triệu Hồi Sư** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 水手.白衣的材料包 | Pale Materials | 白装備の船員の素材パック | **Gói Nguyên Liệu Áo Trắng** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 精英舵手的材料包 | Coxswain Materials | 精鋭舵手の素材パック | **Gói Nguyên Liệu Lái Tàu Tinh Nhuệ** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：弗思达比利 | Passage Key: Vo-Tabil | 通行キー：ブォータビル | **Khóa Thông Hành: Vo-Tabil** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：佐鲁克 | Passage Key: Zurq | 通行キー：ズウック | **Khóa Thông Hành: Zurq** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：斯达毕 | Passage Key: Sitab | 通行キー：シテブ | **Khóa Thông Hành: Sitab** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：费特 | Passage Key: Fet | 通行キー：フェット | **Khóa Thông Hành: Fet** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：因斯特博塞斯 | Passage Key: Yin-Sitab-Sik | 通行キー：インシテブシク | **Khóa Thông Hành: Yin-Sitab-Sik** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：塔克艾克 | Passage Key: Tak-Ek | 通行キー：タックエック | **Khóa Thông Hành: Tak-Ek** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：那赫艾克 | Passage Key: Nak-Ek | 通行キー：ナックエック | **Khóa Thông Hành: Nak-Ek** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：费伦德塞斯 | Passage Key: Feron-Sik | 通行キー：フェロンシク | **Khóa Thông Hành: Feron-Sik** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：普菲特琼 | Passage Key: Pafazan | 通行キー：パファザン | **Khóa Thông Hành: Pafazan** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：乌普劳芬特 | Passage Key: Ubolfaz | 通行キー：ユボルファズ | **Khóa Thông Hành: Ubolfaz** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：塔克胥达亨 | Passage Key: Tak-Sitahyn | 通行キー：タックシタフン | **Khóa Thông Hành: Tak-Sitahyn** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：那赫安曼 | Passage Key: Nak-Aman | 通行キー：ナックアマン | **Khóa Thông Hành: Nak-Aman** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 伍德键组 | Vvoden Set | ブォデンセット | **Bộ Khóa Vvoden** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 安可键组 | Anchor Set | エンカーセット | **Bộ Khóa Anchor** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 通行键：塔克哈娜 | Passage Key: Tak-Hanna | 通行キー：タックハンナ | **Khóa Thông Hành: Tak-Hanna** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 比因 | Biyn | ビイン | **Biyn** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 弗思达比利 | Vo-Tabil | ブォータビル | **Vo-Tabil** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：弗思达比利 | Pattern: Vo-Tabil | 図形：ブォータビル | **Bản Mẫu: Vo-Tabil** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 斯达毕 | Sitab | シテブ | **Sitab** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：斯达毕 | Pattern: Sitab | 図形：シテブ | **Bản Mẫu: Sitab** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 塔克格隆 | Tak-Kron | タッククロン | **Tak-Kron** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：塔克格隆 | Pattern: Tak-Kron | 図形：タッククロン | **Bản Mẫu: Tak-Kron** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 那赫格隆 | Nak-Kron | ナッククロン | **Nak-Kron** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：那赫格隆 | Pattern: Nak-Kron | 図形：ナッククロン | **Bản Mẫu: Nak-Kron** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 费特 | Fet | フェット | **Fet** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：费特 | Pattern: Fet | 図形：フェット | **Bản Mẫu: Fet** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 普菲特琼 | Pafazan | パファザン | **Pafazan** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：普菲特琼 | Pattern: Pafazan | 図形：パファザン | **Bản Mẫu: Pafazan** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 乌普劳芬特 | Ubolfaz | ユボルファズ | **Ubolfaz** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：乌普劳芬特 | Pattern: Ubolfaz | 図形：ユボルファズ | **Bản Mẫu: Ubolfaz** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 因斯特博塞斯 | Yin-Sitab-Sik | インシテブシク | **Yin-Sitab-Sik** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：因斯特博塞斯 | Pattern: Yin-Sitab-Sik | 図形：インシテブシク | **Bản Mẫu: Yin-Sitab-Sik** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 塔克胥达亨 | Tak-Sitahyn | タックシタフン | **Tak-Sitahyn** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：塔克胥达亨 | Pattern: Tak-Sitahyn | 図形：タックシタフン | **Bản Mẫu: Tak-Sitahyn** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 那赫胥达亨 | Nak-Sitahyn | ナックシタフン | **Nak-Sitahyn** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：那赫胥达亨 | Pattern: Nak-Sitahyn | 図形：ナックシタフン | **Bản Mẫu: Nak-Sitahyn** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 塔克哈娜 | Tak-Hanna | タックハンナ | **Tak-Hanna** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：塔克哈娜 | Pattern: Tak-Hanna | 図形：タックハンナ | **Bản Mẫu: Tak-Hanna** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 那赫哈娜 | Nak-Hanna | ナックハンナ | **Nak-Hanna** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：那赫哈娜 | Pattern: Nak-Hanna | 図形：ナックハンナ | **Bản Mẫu: Nak-Hanna** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 塔克安曼 | Tak-Aman | タックアマン | **Tak-Aman** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：塔克安曼 | Pattern: Tak-Aman | 図形：タックアマン | **Bản Mẫu: Tak-Aman** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 那赫安曼 | Nak-Aman | ナックアマン | **Nak-Aman** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：那赫安曼 | Pattern: Nak-Aman | 図形：ナックアマン | **Bản Mẫu: Nak-Aman** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 塔克塞特 | Tak-Satt | タックサット | **Tak-Satt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：塔克塞特 | Pattern: Tak-Satt | 図形：タックサット | **Bản Mẫu: Tak-Satt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 那赫塞特 | Nak-Satt | ナックサット | **Nak-Satt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：那赫塞特 | Pattern: Nak-Satt | 図形：ナックサット | **Bản Mẫu: Nak-Satt** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 塔克乌博苏 | Tak-Ubolso | タックウボルソ | **Tak-Ubolso** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：塔克乌博苏 | Pattern: Tak-Ubolso | 図形：タックウボルソ | **Bản Mẫu: Tak-Ubolso** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 那赫乌博苏 | Nak-Ubolso | ナックウボルソ | **Nak-Ubolso** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：那赫乌博苏 | Pattern: Nak-Ubolso | 図形：ナックウボルソ | **Bản Mẫu: Nak-Ubolso** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 塔克翁格赫 | Tak-Ongahe | タックオンガー | **Tak-Ongahe** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：塔克翁格赫 | Pattern: Tak-Ongahe | 図形：タックオンガー | **Bản Mẫu: Tak-Ongahe** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 那赫翁格赫 | Nak-Ongahe | ナックオンガー | **Nak-Ongahe** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 图谱：那赫翁格赫 | Pattern: Nak-Ongahe | 図形：ナックオンガー | **Bản Mẫu: Nak-Ongahe** | `💬 OPEN` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 布雷啾恩蜜晶 | Brayjon's Sweet Tear | ブレージョンの甘い涙晶 | **Lệ Mật của Brayjon** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |
| 感恩蜜晶 | Grateful Sweet Tear | 恩恵の甘い涙晶 | **Lệ Mật Biết Ơn** | `🔒 LOCKED` | Vật phẩm / Nguyên liệu / Món ăn (`Item.csv`). |

&lt;/details&gt;

## 8. Điểm chưa thống nhất cần cộng đồng biểu quyết

Quá trình trích xuất tự động `glossary_conflicts.csv` phát hiện một số cặp thuật ngữ phụ đang tồn tại 2 cách viết/dịch khác nhau giữa các tệp CSV (chủ yếu giữa `Monster.csv`, `Speaker.csv`, `Item.csv` và `HandbookDiary.csv`). Cộng đồng có thể biểu quyết chọn 1 phương án duy nhất để chuẩn hóa đồng loạt ở bản cập nhật kế tiếp:

| Thuật ngữ gốc (ZH / EN) | Các biến thể hiện có trong CSV | Khuyến nghị chuẩn hóa |
| :--- | :--- | :--- |
| 精英舵手 / Coxswain | `Hoa Tiêu Tinh Nhuệ` (`HandbookDiary`) vs `Lái Tàu Tinh Nhuệ` (`Monster` / `Battle`) | Đề xuất chốt **`Hoa Tiêu Tinh Nhuệ`** cho đúng thuật ngữ hàng hải. |
| 夏塔拉士兵 / Shadarrish Soldier | `Binh Lính Shadarra` (`HandbookDiary`) vs `Binh Sĩ Shadarra` (`Monster`) vs `Chiến Binh Shadarra` (`夏塔拉战士`) | Đề xuất chốt **`Binh Lính Shadarra`** cho lính thường và **`Chiến Binh Shadarra`** cho `夏塔拉战士`. |
| 流民战士.黑衣 / 白衣 | `Dân Lưu Vong Áo Đen / Trắng` (`HandbookDiary`) vs `Chiến Binh Lưu Vong Áo Đen / Trắng` (`Monster`) | Đề xuất chốt **`Dân Lưu Vong Áo Đen / Trắng`** cho gọn và đồng nhất với `Dân lưu vong`. |
| 银河水瓶 / Cosmaquarius | `Bình Nước Ngân Hà` (`HandbookDiary`) vs `Bình Thủy Ngân Hà` (`Item`) | Đề xuất chốt **`Bình Nước Ngân Hà`** (dễ hiểu, tránh nhầm với *thủy ngân*). |
| 虚闪生物诱导仪 / Flashy Lure | `Máy Dẫn Dụ Sinh Vật Nhấp Nháy` (`HandbookDiary` / `Quest` / `C01_VI_Main`) vs `Máy Dụ Sinh Vật Hư Thiểm` (`Item`) | Đề xuất chốt **`Máy Dẫn Dụ Sinh Vật Nhấp Nháy`** (đã đồng bộ ở hội thoại). |
| 生物化石 / Fossil | `Hóa Thạch` (`HandbookOutgrowth`) vs `Hóa Thạch Sinh Học` (`Item`) | Đề xuất chốt **`Hóa Thạch Sinh Vật`** hoặc **`Hóa Thạch`**. |
| 风味炒甘草 / Fried Licosphere | `Cam Thảo Xào Hương Vị` (`Item` / `HandbookOutgrowth` / `Quest`) — nhất quán 100%, mở biểu quyết tên Việt hóa gọn hơn nếu cần. | Trạng thái `💬 OPEN`. |

## 9. Hướng dẫn cộng đồng đề xuất chỉnh sửa thuật ngữ

Cộng đồng rất hoan nghênh mọi đóng góp giúp bản Việt hóa *Ex Astris* tự nhiên và sát nguyên tác hơn. Để giữ tính nhất quán trên toàn bộ 61 tệp CSV, vui lòng tuân thủ 4 nguyên tắc sau khi tạo Issue hoặc Pull Request:

1. **Đổi thuật ngữ phải đồng bộ toàn dự án:** Khi đề xuất thay đổi một mục trong `GLOSSARY.md` (ví dụ đổi tên một địa danh phụ, món ăn hoặc chỉ số), thay đổi đó sẽ được áp dụng hàng loạt trên toàn bộ 61 tệp CSV — vui lòng không sửa lẻ tẻ trong 1 câu hội thoại.
2. **Tôn trọng cấu trúc kỹ thuật Unity:**
   * Giữ nguyên chỉ số mũ ở tên nhân vật (`Vi³`, `ZERO²`, `¹Ish`, `Ep⁶`).
   * Dùng thẻ `<i>...</i>` cho tên tác phẩm và tên tàu — **không** dùng dấu `*...*` (Markdown) hoặc `《...》` (ngoặc sách tiếng Trung).
   * Không sửa phần `ID` trong các thẻ `[keyword=ID text=...]` và không xóa biến `{0}`, `{P1}`, `{F0}`.
3. **Lưu ý khi đối chiếu với Voice-Over Tiếng Nhật:** Các mục gắn nhãn `⚠️ JP-DIFF` (như `Starling` ↔ `リョウ / Ryou`) là chủ đích thống nhất theo hệ tên tiếng Anh của giao diện. Khi góp ý theo giọng Nhật, vui lòng tập trung vào **ngữ khí, kính ngữ và đại từ xưng hô**, giữ nguyên tên riêng.
4. **Biểu mẫu đề xuất ngắn (copy khi tạo Issue/Góp ý):**
   * **Thuật ngữ gốc (ZH / EN / JP):** ...
   * **Bản Việt hóa hiện tại:** ...
   * **Đề xuất mới:** ...
   * **Lý do & Ngữ cảnh xuất hiện (tệp/cảnh thoại):** ...
