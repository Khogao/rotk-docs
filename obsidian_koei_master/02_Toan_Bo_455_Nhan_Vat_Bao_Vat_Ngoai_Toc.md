# 02 · Toàn Bộ 455 Nhân Vật, 24 Tướng Ngoại Tộc, 8 Lữ Khách, 24 Bảo Vật & Phẩm Hàm (KOEI 1995)

> [!IMPORTANT] **Phạm vi & Nguồn chuẩn (Zero-Omission)**
> Trích xuất 100% nguyên bản không lược bỏ từ: `CoreRoster1995.swift` (76 tướng cốt lõi), `ExtendedOfficerRoster.swift` + `ExtendedOfficerRosterPart2.swift` (379 tướng mở rộng = **455 tướng lịch sử**: 454 tướng gốc SFC 1995 + Điêu Thuyền ID 76), `OfficerCharacter.swift` (5 trục tính cách ẩn), `Tribes1995.swift` (4 ngoại tộc + 24 tướng ngoại tộc), `Court1995.swift` (8 lữ khách), `Treasures1995.swift` (24 bảo vật + Ngọc Tỷ giả), `Ranks1995.swift` (6 phẩm hàm + 15 tước hiệu Tướng quân) `[SAN004s]` `[SNES/SFC]` `[ROM/Data]`.
> Liên kết chéo: [[00_KOEI_ROTK4_Master_Bible]] · [[01_43_Thanh_Tri_Va_45_Chien_Truong]] · [[ROTK4_KOEI_Master_Knowledge.canvas]]

## 1. Tổng Quan & Bảng Xếp Hạng Nhanh (455 Tướng Lịch Sử)

- **Tổng số tướng lịch sử:** **455** (`76 Core` + `379 Extended`; gồm 454 tướng gốc bản SFC 1995 `[SAN004s p.154]` + Điêu Thuyền ID 76).
- **Kỹ năng Lạc Lôi (`落雷/Bolt`):** **0 tướng** sở hữu sẵn khi mở màn ở mọi kịch bản `[SAN004s p.228]`.
- **Tướng nhiều kỹ năng nhất:** Gia Cát Lượng (`諸葛亮`, ID 24) — **21/24 kỹ năng** `[SAN004s]`.
- **Tướng duy nhất 0 kỹ năng:** Hạ Hầu Mậu (`夏侯楙`, ID 110) — **0/24 kỹ năng** `[SAN004s p.134]`.
- **5 Trục tính cách ẩn (`OfficerCharacter` / `hima.json` ROM `[ROM/Data]`):**
  - `Tương hợp (相性 / Affinity)`: vòng tròn **0..149** (khoảng cách vòng: `min(|a-b|, 150-|a-b|)`; Tào ~25, Lưu ~75, Tôn ~125, Đổng Trác ~1, Lữ Bố ~14, Viên Thiệu ~101) `[SAN004s p.67]` `[SAN004 p.49]`.
  - `Dã vọng (野望 / Ambition)`: 0..15 · `Nghĩa lý (義理 / Honour)`: 0..15 · `Điềm tĩnh (冷静 / Calm)`: 0..7 · `Dũng mãnh (勇猛 / Bravery)`: 0..7 `[ROM/Data]`.
- **Huyết thống (`血縁 / Blood Group`):** Tướng cùng huyết thống với quân chủ **không bao giờ phản bội**, bất kể trung thành thấp `[SAN004s p.234]`.

### Top 10 Tướng Tổng Chỉ Số Cao Nhất (`LDR + WAR + INT + POL + CHR`)
| Hạng | ID | Tên (Việt / Hán) | Thống | Võ | Trí | Chính | Mị | Tổng | Số kỹ năng |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | **Tào Tháo** (曹操) | 99 | 88 | 92 | 97 | 98 | **474** | 16 |
| 2 | 44 | **Chu Du** (周瑜) | 97 | 78 | 98 | 89 | 97 | **459** | 17 |
| 3 | 25 | **Triệu Vân** (趙雲) | 96 | 98 | 85 | 80 | 95 | **454** | 15 |
| 4 | 46 | **Lục Tốn** (陸遜) | 96 | 79 | 97 | 87 | 95 | **454** | 16 |
| 5 | 30 | **Khương Duy** (姜維) | 89 | 91 | 95 | 86 | 85 | **446** | 14 |
| 6 | 24 | **Gia Cát Lượng** (諸葛亮) | 97 | 55 | 100 | 96 | 96 | **444** | 21 |
| 7 | 22 | **Quan Vũ** (關羽) | 100 | 98 | 82 | 65 | 96 | **441** | 15 |
| 8 | 42 | **Tôn Sách** (孫策) | 95 | 93 | 85 | 69 | 92 | **434** | 10 |
| 9 | 10 | **Tư Mã Ý** (司馬懿) | 98 | 61 | 99 | 91 | 81 | **430** | 17 |
| 10 | 41 | **Tôn Kiên** (孫堅) | 95 | 92 | 83 | 68 | 91 | **429** | 9 |

## 2. Danh Sách Đầy Đủ 100% — 455 Nhân Vật Lịch Sử (`ID 1..599`) `[SAN004s]` `[ROM/Data]`

> **Chú giải cột:** `Sinh–Mất` = năm sinh–năm mất lịch sử · `Th/Võ/Tr/Ch/Mị (Tổng)` = 5 chỉ số gốc · `Tương hợp / Dã / Nghĩa / Tĩnh / Dũng` = 5 trục tính cách ẩn (`hima.json`) · `Huyết` = nhóm huyết thống (`1` Tào/Hạ Hầu, `2` Lưu/Quan/Trương, `3` Tôn, `4` Tư Mã, `5` Mã, `6` Viên, `7` Gia Cát, `8` Lưu Biểu) · `Quê / Chủ` = Thành xuất hiện & ID Quân chủ ưu tiên (dành cho tướng mở rộng).

| # | ID | Nhóm | Tên Việt / Anh / Hán | Sinh–Mất | Thống | Võ | Trí | Chính | Mị | Tổng | Tương hợp | Dã/Nghĩa/Tĩnh/Dũng | Huyết | Quê | Chủ ưu tiên | Số KN | Danh sách Kỹ năng (24) |
|---:|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---:|---:|---|
| 1 | 1 | Core | **Tào Tháo** / Cao Cao (曹操) | 155–220 | 99 | 88 | 92 | 97 | 98 | **474** | 25 | `15/10/7/7` | 1 (Tào/Hạ Hầu) | — | — | 16 | Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Phóng hỏa, Điệp báo, Bộ binh, Cung nỏ, Hỏa kế, Đồng thảo, Hỗn loạn, Tu sửa, Mạ trận, Hư báo |
| 2 | 2 | Core | **Hạ Hầu Đôn** / Xiahou Dun (夏侯惇) | 157–220 | 94 | 96 | 62 | 56 | 78 | **386** | 25 | `11/15/6/7` | 1 (Tào/Hạ Hầu) | — | — | 9 | Phóng hỏa, Bộ binh, Kỵ binh, Hỏa kế, Đồng thảo, Hỗn loạn, Tu sửa, Mạ trận, Hư báo |
| 3 | 3 | Core | **Hạ Hầu Uyên** / Xiahou Yuan (夏侯淵) | 158–219 | 90 | 92 | 57 | 56 | 78 | **373** | 25 | `10/14/4/7` | 1 (Tào/Hạ Hầu) | — | — | 7 | Bộ binh, Kỵ binh, Cung nỏ, Hỏa kế, Lăn đá, Hỗn loạn, Mạ trận |
| 4 | 4 | Core | **Trương Liêu** / Zhang Liao (張遼) | 169–222 | 91 | 90 | 82 | 69 | 85 | **417** | 22 | `12/12/5/5` | — | — | — | 9 | Ngoại giao, Nhân tài, Mua chuộc, Phóng hỏa, Kỵ binh, Cung nỏ, Hỏa kế, Đồng thảo, Hư báo |
| 5 | 5 | Core | **Hứa Chử** / Xu Chu (許褚) | 170–230 | 83 | 97 | 26 | 16 | 68 | **290** | 25 | `11/12/4/7` | — | — | — | 4 | Phóng hỏa, Bộ binh, Lăn đá, Mạ trận |
| 6 | 6 | Core | **Điển Vi** / Dian Wei (典韋) | 160–197 | 74 | 97 | 33 | 20 | 56 | **280** | 23 | `9/12/5/6` | — | — | — | 3 | Cung nỏ, Lăn đá, Mạ trận |
| 7 | 7 | Core | **Quách Gia** / Guo Jia (郭嘉) | 170–207 | 42 | 27 | 99 | 92 | 89 | **349** | 25 | `13/14/6/2` | — | — | — | 13 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Đồng thảo, Hỗn loạn, Liên hoàn, Tu sửa, Hư báo |
| 8 | 8 | Core | **Tuân Úc** / Xun Yu (荀彧) | 163–212 | 64 | 35 | 97 | 90 | 84 | **370** | 27 | `2/15/7/1` | — | — | — | 11 | Ngoại giao, Tình báo, Nhân tài, Mua chuộc, Xúi phản, Lưu ngôn, Hỏa kế, Lăn đá, Hỗn loạn, Tu sửa, Hư báo |
| 9 | 9 | Core | **Giả Hủ** / Jia Xu (賈詡) | 147–223 | 75 | 30 | 96 | 93 | 67 | **361** | 8 | `9/9/7/1` | — | — | — | 14 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Bộ binh, Hỏa kế, Đồng thảo, Hỗn loạn, Tu sửa, Hư báo |
| 10 | 10 | Core | **Tư Mã Ý** / Sima Yi (司馬懿) | 179–251 | 98 | 61 | 99 | 91 | 81 | **430** | 26 | `15/13/7/3` | 4 (Tư Mã) | — | — | 17 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Phóng hỏa, Điệp báo, Bộ binh, Hỏa kế, Lăn đá, Đồng thảo, Hỗn loạn, Liên hoàn, Tu sửa, Hư báo |
| 11 | 11 | Core | **Tào Nhân** / Cao Ren (曹仁) | 168–223 | 79 | 83 | 61 | 58 | 68 | **349** | 25 | `13/13/5/6` | 1 (Tào/Hạ Hầu) | — | — | 8 | Nhân tài, Mua chuộc, Phóng hỏa, Kỵ binh, Cung nỏ, Hỏa kế, Đồng thảo, Mạ trận |
| 12 | 12 | Core | **Từ Hoảng** / Xu Huang (徐晃) | 170–227 | 84 | 91 | 48 | 37 | 61 | **321** | 23 | `11/11/5/6` | — | — | — | 5 | Kỵ binh, Cung nỏ, Hỏa kế, Lăn đá, Mạ trận |
| 13 | 13 | Core | **Trương Cáp** / Zhang He (張郃) | 167–231 | 88 | 93 | 61 | 54 | 62 | **358** | 22 | `10/8/4/4` | — | — | — | 4 | Bộ binh, Cung nỏ, Hỗn loạn, Mạ trận |
| 14 | 14 | Core | **Tào Phi** / Cao Pi (曹丕) | 187–226 | 76 | 75 | 64 | 80 | 77 | **372** | 25 | `15/9/6/5` | 1 (Tào/Hạ Hầu) | — | — | 9 | Tình báo, Nhân tài, Chế tạo, Mua chuộc, Cung nỏ, Đồng thảo, Hỗn loạn, Tu sửa, Hư báo |
| 15 | 15 | Core | **Đặng Ngải** / Deng Ai (鄧艾) | 197–264 | 93 | 85 | 93 | 81 | 75 | **427** | 29 | `9/7/5/4` | — | — | — | 10 | Tình báo, Chế tạo, Bộ binh, Cung nỏ, Hỏa kế, Lăn đá, Hỗn loạn, Tu sửa, Mạ trận, Hư báo |
| 16 | 16 | Core | **Chung Hội** / Zhong Hui (鍾會) | 225–264 | 84 | 73 | 95 | 87 | 78 | **417** | 33 | `14/1/5/4` | — | — | — | 11 | Tình báo, Chế tạo, Mua chuộc, Xúi phản, Điệp báo, Bộ binh, Kỵ binh, Thủy chiến, Hỏa kế, Tu sửa, Mạ trận |
| 17 | 21 | Core | **Lưu Bị** / Liu Bei (劉備) | 161–223 | 60 | 72 | 76 | 85 | 99 | **392** | 75 | `12/15/5/3` | 2 (Lưu/Quan/Trương) | — | — | 11 | Ngoại giao, Nhân tài, Chế tạo, Xúi phản, Phóng hỏa, Bộ binh, Hỏa kế, Đồng thảo, Tu sửa, Mạ trận, Hư báo |
| 18 | 22 | Core | **Quan Vũ** / Guan Yu (關羽) | 162–219 | 100 | 98 | 82 | 65 | 96 | **441** | 75 | `4/15/6/7` | 2 (Lưu/Quan/Trương) | — | — | 15 | Tình báo, Lưu ngôn, Phóng hỏa, Điệp báo, Bộ binh, Kỵ binh, Thủy chiến, Hỏa kế, Lăn đá, Đồng thảo, Hỗn loạn, Liên hoàn, Tu sửa, Mạ trận, Hư báo |
| 19 | 23 | Core | **Trương Phi** / Zhang Fei (張飛) | 168–221 | 79 | 99 | 39 | 22 | 39 | **278** | 75 | `12/14/1/7` | 2 (Lưu/Quan/Trương) | — | — | 5 | Bộ binh, Kỵ binh, Hỏa kế, Lăn đá, Mạ trận |
| 20 | 24 | Core | **Gia Cát Lượng** / Zhuge Liang (諸葛亮) | 181–234 | 97 | 55 | 100 | 96 | 96 | **444** | 75 | `11/15/7/5` | 7 (Gia Cát) | — | — | 21 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Phóng hỏa, Điệp báo, Bộ binh, Thủy chiến, Hỏa kế, Lăn đá, Đồng thảo, Thiên biến, Phong biến, Hỗn loạn, Liên hoàn, Tu sửa, Mạ trận, Hư báo |
| 21 | 25 | Core | **Triệu Vân** / Zhao Yun (趙雲) | 158–229 | 96 | 98 | 85 | 80 | 95 | **454** | 75 | `10/14/7/7` | — | — | — | 15 | Tình báo, Nhân tài, Lưu ngôn, Phóng hỏa, Điệp báo, Bộ binh, Kỵ binh, Cung nỏ, Hỏa kế, Lăn đá, Đồng thảo, Hỗn loạn, Liên hoàn, Tu sửa, Hư báo |
| 22 | 26 | Core | **Mã Siêu** / Ma Chao (馬超) | 176–222 | 86 | 99 | 43 | 31 | 70 | **329** | 70 | `8/11/2/7` | 5 (Mã) | — | — | 4 | Kỵ binh, Cung nỏ, Hỏa kế, Mạ trận |
| 23 | 27 | Core | **Hoàng Trung** / Huang Zhong (黃忠) | 148–220 | 93 | 97 | 67 | 65 | 88 | **410** | 71 | `11/15/6/5` | — | — | — | 8 | Phóng hỏa, Bộ binh, Kỵ binh, Lăn đá, Đồng thảo, Hỗn loạn, Tu sửa, Mạ trận |
| 24 | 28 | Core | **Bàng Thống** / Pang Tong (龐統) | 178–214 | 90 | 60 | 98 | 86 | 83 | **417** | 74 | `12/11/5/4` | — | — | — | 12 | Tình báo, Nhân tài, Mua chuộc, Lưu ngôn, Điệp báo, Bộ binh, Hỏa kế, Đồng thảo, Hỗn loạn, Liên hoàn, Tu sửa, Hư báo |
| 25 | 29 | Core | **Ngụy Diên** / Wei Yan (魏延) | 175–234 | 80 | 94 | 45 | 35 | 41 | **295** | 78 | `10/5/2/6` | — | — | — | 6 | Phóng hỏa, Kỵ binh, Cung nỏ, Hỏa kế, Lăn đá, Mạ trận |
| 26 | 30 | Core | **Khương Duy** / Jiang Wei (姜維) | 202–264 | 89 | 91 | 95 | 86 | 85 | **446** | 73 | `12/14/5/6` | — | — | — | 14 | Tình báo, Chế tạo, Mua chuộc, Lưu ngôn, Điệp báo, Bộ binh, Kỵ binh, Cung nỏ, Lăn đá, Phong biến, Hỗn loạn, Liên hoàn, Tu sửa, Hư báo |
| 27 | 31 | Core | **Pháp Chính** / Fa Zheng (法正) | 176–220 | 74 | 45 | 84 | 87 | 80 | **370** | 70 | `10/10/5/4` | — | — | — | 10 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Điệp báo, Hỏa kế, Tu sửa, Hư báo |
| 28 | 32 | Core | **Lưu Thiện** / Liu Shan (劉禪) | 207–271 | 20 | 13 | 17 | 36 | 70 | **156** | 75 | `0/7/3/0` | 2 (Lưu/Quan/Trương) | — | — | 1 | Hư báo |
| 29 | 41 | Core | **Tôn Kiên** / Sun Jian (孫堅) | 156–191 | 95 | 92 | 83 | 68 | 91 | **429** | 125 | `15/9/4/7` | 3 (Tôn) | — | — | 9 | Nhân tài, Phóng hỏa, Bộ binh, Cung nỏ, Thủy chiến, Đồng thảo, Liên hoàn, Tu sửa, Mạ trận |
| 30 | 42 | Core | **Tôn Sách** / Sun Ce (孫策) | 175–200 | 95 | 93 | 85 | 69 | 92 | **434** | 127 | `14/14/4/7` | 3 (Tôn) | — | — | 10 | Nhân tài, Phóng hỏa, Điệp báo, Bộ binh, Cung nỏ, Thủy chiến, Hỏa kế, Lăn đá, Đồng thảo, Mạ trận |
| 31 | 43 | Core | **Tôn Quyền** / Sun Quan (孫權) | 182–252 | 89 | 82 | 87 | 73 | 97 | **428** | 125 | `14/14/5/5` | 3 (Tôn) | — | — | 8 | Nhân tài, Xúi phản, Bộ binh, Thủy chiến, Hỗn loạn, Liên hoàn, Tu sửa, Mạ trận |
| 32 | 44 | Core | **Chu Du** / Zhou Yu (周瑜) | 175–210 | 97 | 78 | 98 | 89 | 97 | **459** | 125 | `14/15/6/6` | — | — | — | 17 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Phóng hỏa, Bộ binh, Thủy chiến, Hỏa kế, Lăn đá, Đồng thảo, Hỗn loạn, Liên hoàn, Tu sửa, Hư báo |
| 33 | 45 | Core | **Lữ Mông** / Lu Meng (呂蒙) | 178–219 | 92 | 85 | 90 | 62 | 87 | **416** | 124 | `11/13/6/4` | — | — | — | 13 | Tình báo, Nhân tài, Mua chuộc, Xúi phản, Phóng hỏa, Điệp báo, Bộ binh, Cung nỏ, Thủy chiến, Hỗn loạn, Liên hoàn, Tu sửa, Hư báo |
| 34 | 46 | Core | **Lục Tốn** / Lu Xun (陸遜) | 183–245 | 96 | 79 | 97 | 87 | 95 | **454** | 126 | `12/15/5/5` | — | — | — | 16 | Ngoại giao, Tình báo, Chế tạo, Mua chuộc, Xúi phản, Phóng hỏa, Điệp báo, Bộ binh, Cung nỏ, Thủy chiến, Hỏa kế, Đồng thảo, Hỗn loạn, Liên hoàn, Tu sửa, Hư báo |
| 35 | 47 | Core | **Cam Ninh** / Gan Ning (甘寧) | 175–220 | 86 | 92 | 60 | 44 | 65 | **347** | 127 | `8/9/4/4` | — | — | — | 9 | Xúi phản, Phóng hỏa, Cung nỏ, Thủy chiến, Hỏa kế, Lăn đá, Hỗn loạn, Liên hoàn, Mạ trận |
| 36 | 48 | Core | **Thái Sử Từ** / Taishi Ci (太史慈) | 166–206 | 82 | 95 | 65 | 49 | 70 | **361** | 120 | `10/11/4/6` | — | — | — | 8 | Tình báo, Phóng hỏa, Điệp báo, Kỵ binh, Cung nỏ, Thủy chiến, Lăn đá, Hỗn loạn |
| 37 | 49 | Core | **Hoàng Cái** / Huang Gai (黃蓋) | 145–215 | 83 | 85 | 68 | 47 | 82 | **365** | 126 | `11/13/5/5` | — | — | — | 9 | Nhân tài, Phóng hỏa, Bộ binh, Cung nỏ, Thủy chiến, Hỏa kế, Hỗn loạn, Liên hoàn, Mạ trận |
| 38 | 50 | Core | **Lỗ Túc** / Lu Su (魯肅) | 172–217 | 80 | 57 | 92 | 95 | 90 | **414** | 124 | `9/12/5/4` | — | — | — | 11 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Điệp báo, Thủy chiến, Lăn đá, Đồng thảo, Liên hoàn, Tu sửa |
| 39 | 51 | Core | **Chu Thái** / Zhou Tai (周泰) | 163–225 | 78 | 84 | 60 | 54 | 67 | **343** | 124 | `9/11/4/5` | — | — | — | 10 | Phóng hỏa, Bộ binh, Cung nỏ, Thủy chiến, Đồng thảo, Hỗn loạn, Liên hoàn, Tu sửa, Mạ trận, Hư báo |
| 40 | 52 | Core | **Trương Chiêu** / Zhang Zhao (張昭) | 156–236 | 37 | 23 | 88 | 98 | 83 | **329** | 122 | `8/8/5/2` | — | — | — | 9 | Tình báo, Nhân tài, Chế tạo, Mua chuộc, Lưu ngôn, Đồng thảo, Hỗn loạn, Tu sửa, Hư báo |
| 41 | 61 | Core | **Lữ Bố** / Lu Bu (呂布) | 156–199 | 78 | 100 | 30 | 13 | 40 | **261** | 14 | `15/0/0/7` | — | — | — | 4 | Kỵ binh, Cung nỏ, Hỏa kế, Mạ trận |
| 42 | 62 | Core | **Đổng Trác** / Dong Zhuo (董卓) | 139–192 | 78 | 89 | 55 | 47 | 46 | **315** | 1 | `15/5/4/5` | — | — | — | 7 | Phóng hỏa, Bộ binh, Cung nỏ, Hỏa kế, Hỗn loạn, Mạ trận, Hư báo |
| 43 | 63 | Core | **Viên Thiệu** / Yuan Shao (袁紹) | 145–202 | 75 | 80 | 72 | 52 | 80 | **359** | 101 | `10/5/5/4` | 6 (Viên) | — | — | 5 | Tình báo, Nhân tài, Bộ binh, Hỗn loạn, Tu sửa |
| 44 | 64 | Core | **Nhan Lương** / Yan Liang (顏良) | 160–200 | 86 | 93 | 34 | 23 | 55 | **291** | 101 | `13/9/1/6` | — | — | — | 5 | Phóng hỏa, Bộ binh, Kỵ binh, Đồng thảo, Hỗn loạn |
| 45 | 65 | Core | **Văn Xú** / Wen Chou (文醜) | 161–200 | 85 | 96 | 20 | 12 | 57 | **270** | 101 | `11/10/1/6` | — | — | — | 5 | Kỵ binh, Cung nỏ, Hỏa kế, Lăn đá, Mạ trận |
| 46 | 66 | Core | **Điền Phong** / Tian Feng (田豐) | 162–200 | 84 | 44 | 92 | 82 | 74 | **376** | 96 | `5/10/5/3` | — | — | — | 12 | Ngoại giao, Tình báo, Nhân tài, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Hỏa kế, Hỗn loạn, Liên hoàn, Tu sửa, Hư báo |
| 47 | 67 | Core | **Thư Thụ** / Ju Shou (沮授) | 156–200 | 78 | 53 | 87 | 88 | 80 | **386** | 97 | `8/15/6/3` | — | — | — | 11 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Phóng hỏa, Hỏa kế, Đồng thảo, Tu sửa, Hư báo |
| 48 | 68 | Core | **Công Tôn Toản** / Gongsun Zan (公孫瓚) | 153–199 | 67 | 81 | 67 | 66 | 59 | **340** | 60 | `12/7/6/4` | — | — | — | 8 | Xúi phản, Lưu ngôn, Phóng hỏa, Kỵ binh, Cung nỏ, Hỏa kế, Đồng thảo, Hỗn loạn |
| 49 | 69 | Core | **Lưu Biểu** / Liu Biao (劉表) | 142–208 | 70 | 65 | 69 | 74 | 68 | **346** | 45 | `0/10/4/1` | 8 (Lưu Biểu) | — | — | 4 | Tình báo, Lăn đá, Liên hoàn, Tu sửa |
| 50 | 70 | Core | **Lưu Chương** / Liu Zhang (劉璋) | 167–219 | 48 | 53 | 50 | 63 | 82 | **296** | 55 | `1/12/4/1` | — | — | — | 3 | Nhân tài, Chế tạo, Tu sửa |
| 51 | 71 | Core | **Mã Đằng** / Ma Teng (馬騰) | 156–212 | 88 | 93 | 54 | 46 | 87 | **368** | 70 | `12/14/3/6` | 5 (Mã) | — | — | 7 | Phóng hỏa, Bộ binh, Kỵ binh, Đồng thảo, Hỗn loạn, Tu sửa, Mạ trận |
| 52 | 72 | Core | **Viên Thuật** / Yuan Shu (袁術) | 154–199 | 78 | 63 | 67 | 61 | 55 | **324** | 140 | `15/4/4/5` | 6 (Viên) | — | — | 3 | Xúi phản, Hỏa kế, Đồng thảo |
| 53 | 73 | Core | **Trương Lỗ** / Zhang Lu (張魯) | 168–216 | 77 | 69 | 81 | 67 | 91 | **385** | 10 | `12/9/4/3` | — | — | — | 7 | Nhân tài, Lưu ngôn, Lăn đá, Thiên biến, Hỗn loạn, Tu sửa, Hư báo |
| 54 | 74 | Core | **Trần Cung** / Chen Gong (陳宮) | 154–199 | 83 | 59 | 84 | 85 | 67 | **378** | 15 | `10/10/6/3` | — | — | — | 11 | Ngoại giao, Tình báo, Nhân tài, Mua chuộc, Xúi phản, Phóng hỏa, Hỏa kế, Hỗn loạn, Tu sửa, Mạ trận, Hư báo |
| 55 | 75 | Core | **Cao Thuận** / Gao Shun (高順) | 158–199 | 68 | 68 | 52 | 41 | 69 | **298** | 11 | `8/10/5/5` | — | — | — | 3 | Điệp báo, Bộ binh, Tu sửa |
| 56 | 76 | Core | **Điêu Thuyền** / Diao Chan (貂蟬) | 175–215 | 52 | 36 | 86 | 80 | 99 | **353** | 75 | `6/13/6/2` | — | — | — | 6 | Lưu ngôn, Ngoại giao, Tình báo, Nhân tài, Hư báo, Điệp báo |
| 57 | 77 | Core | **Hoa Hùng** / Hua Xiong (華雄) | 155–191 | 86 | 89 | 27 | 29 | 44 | **275** | 1 | `11/8/1/6` | — | — | — | 6 | Phóng hỏa, Bộ binh, Cung nỏ, Hỏa kế, Lăn đá, Mạ trận |
| 58 | 78 | Core | **Lý Nho** / Li Ru (李儒) | 150–192 | 67 | 20 | 90 | 84 | 44 | **305** | 149 | `13/7/5/0` | — | — | — | 9 | Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Phóng hỏa, Điệp báo, Lăn đá |
| 59 | 79 | Core | **Công Tôn Độ** / Gongsun Du (公孫度) | 167–204 | 78 | 77 | 61 | 54 | 73 | **343** | 10 | `12/6/3/4` | — | — | — | 2 | Hỏa kế, Lăn đá |
| 60 | 80 | Core | **Đào Khiêm** / Tao Qian (陶謙) | 132–194 | 53 | 39 | 59 | 63 | 75 | **289** | 82 | `5/9/5/2` | — | — | — | 1 | Hỏa kế |
| 61 | 81 | Core | **Khổng Dung** / Kong Rong (孔融) | 153–208 | 68 | 51 | 82 | 76 | 65 | **342** | 19 | `3/8/6/2` | — | — | — | 6 | Tình báo, Nhân tài, Lăn đá, Hỗn loạn, Liên hoàn, Tu sửa |
| 62 | 82 | Core | **Trương Tú** / Zhang Xiu (張繡) | 154–207 | 68 | 76 | 58 | 49 | 70 | **321** | 148 | `9/7/4/4` | — | — | — | 7 | Nhân tài, Chế tạo, Mua chuộc, Phóng hỏa, Kỵ binh, Hỏa kế, Hư báo |
| 63 | 83 | Core | **Sái Mạo** / Cai Mao (蔡瑁) | 155–208 | 85 | 72 | 68 | 74 | 55 | **354** | 36 | `9/9/5/4` | — | — | — | 7 | Tình báo, Mua chuộc, Bộ binh, Thủy chiến, Hỏa kế, Mạ trận, Hư báo |
| 64 | 84 | Core | **Hoàng Tổ** / Huang Zu (黃祖) | 152–208 | 60 | 68 | 50 | 27 | 32 | **237** | 40 | `8/5/3/4` | — | — | — | 3 | Mua chuộc, Cung nỏ, Mạ trận |
| 65 | 85 | Core | **Nghiêm Nhan** / Yan Yan (嚴顏) | 153–222 | 87 | 86 | 72 | 69 | 78 | **392** | 69 | `5/11/6/6` | — | — | — | 10 | Tình báo, Nhân tài, Phóng hỏa, Bộ binh, Cung nỏ, Lăn đá, Đồng thảo, Hỗn loạn, Tu sửa, Mạ trận |
| 66 | 86 | Core | **Trương Nhậm** / Zhang Ren (張任) | 169–214 | 88 | 87 | 70 | 52 | 76 | **373** | 56 | `10/15/7/4` | — | — | — | 7 | Phóng hỏa, Kỵ binh, Cung nỏ, Lăn đá, Hỗn loạn, Tu sửa, Mạ trận |
| 67 | 87 | Core | **Mạnh Hoạch** / Meng Huo (孟獲) | 187–250 | 81 | 90 | 42 | 24 | 57 | **294** | 52 | `9/3/3/6` | — | — | — | 7 | Tình báo, Phóng hỏa, Kỵ binh, Cung nỏ, Hỏa kế, Lăn đá, Mạ trận |
| 68 | 88 | Core | **Từ Thứ** / Xu Shu (徐庶) | 173–230 | 87 | 67 | 96 | 88 | 84 | **422** | 65 | `2/10/7/4` | — | — | — | 14 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Điệp báo, Bộ binh, Hỏa kế, Lăn đá, Đồng thảo, Hỗn loạn, Liên hoàn, Tu sửa |
| 69 | 89 | Core | **Quan Bình** / Guan Ping (關平) | 182–219 | 79 | 81 | 72 | 55 | 74 | **361** | 75 | `11/13/5/5` | 2 (Lưu/Quan/Trương) | — | — | 6 | Tình báo, Mua chuộc, Cung nỏ, Lăn đá, Hỗn loạn, Mạ trận |
| 70 | 90 | Core | **Trương Bào** / Zhang Bao (張苞) | 192–229 | 80 | 90 | 40 | 37 | 55 | **302** | 75 | `9/8/2/6` | 2 (Lưu/Quan/Trương) | — | — | 6 | Phóng hỏa, Kỵ binh, Cung nỏ, Hỏa kế, Lăn đá, Mạ trận |
| 71 | 91 | Core | **Quan Hưng** / Guan Xing (關興) | 193–234 | 85 | 86 | 70 | 50 | 72 | **363** | 75 | `11/13/5/5` | 2 (Lưu/Quan/Trương) | — | — | 6 | Mua chuộc, Kỵ binh, Cung nỏ, Hỏa kế, Liên hoàn, Mạ trận |
| 72 | 92 | Core | **Đinh Phụng** / Ding Feng (丁奉) | 190–271 | 68 | 80 | 64 | 72 | 71 | **355** | 122 | `7/9/3/4` | — | — | — | 7 | Nhân tài, Mua chuộc, Cung nỏ, Thủy chiến, Hỏa kế, Đồng thảo, Mạ trận |
| 73 | 93 | Core | **Tư Mã Sư** / Sima Shi (司馬師) | 208–255 | 81 | 66 | 90 | 83 | 74 | **394** | 26 | `14/12/5/3` | 4 (Tư Mã) | — | — | 10 | Tình báo, Chế tạo, Mua chuộc, Lưu ngôn, Bộ binh, Hỏa kế, Đồng thảo, Hỗn loạn, Tu sửa, Hư báo |
| 74 | 94 | Core | **Tư Mã Chiêu** / Sima Zhao (司馬昭) | 211–265 | 79 | 65 | 86 | 87 | 71 | **388** | 26 | `14/11/6/3` | 4 (Tư Mã) | — | — | 12 | Ngoại giao, Nhân tài, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Bộ binh, Hỏa kế, Đồng thảo, Liên hoàn, Tu sửa, Mạ trận |
| 75 | 95 | Core | **Lục Kháng** / Lu Kang (陸抗) | 234–274 | 94 | 72 | 80 | 72 | 85 | **403** | 126 | `6/10/5/4` | — | — | — | 14 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Phóng hỏa, Bộ binh, Cung nỏ, Thủy chiến, Lăn đá, Đồng thảo, Liên hoàn, Tu sửa, Mạ trận, Hư báo |
| 76 | 96 | Core | **Văn Ương** / Wen Yang (文鴦) | 222–291 | 73 | 81 | 41 | 40 | 56 | **291** | 36 | `8/9/4/3` | — | — | — | 6 | Bộ binh, Kỵ binh, Hỏa kế, Lăn đá, Hỗn loạn, Tu sửa |
| 77 | 101 | Ext | **Tào Hồng** / Cao Hong (曹洪) | 169–232 | 76 | 75 | 45 | 42 | 70 | **308** | 25 | `11/13/5/4` | 1 (Tào/Hạ Hầu) | Hứa Xương (19) | Tào Tháo (1) | 6 | Phóng hỏa, Kỵ binh, Cung nỏ, Hỏa kế, Lăn đá, Mạ trận |
| 78 | 102 | Ext | **Tào Chương** / Cao Zhang (曹彰) | 190–223 | 81 | 94 | 41 | 38 | 70 | **324** | 25 | `13/9/4/7` | 1 (Tào/Hạ Hầu) | Hứa Xương (19) | Tào Tháo (1) | 5 | Kỵ binh, Cung nỏ, Đồng thảo, Hỗn loạn, Mạ trận |
| 79 | 103 | Ext | **Tào Thực** / Cao Zhi (曹植) | 192–232 | 20 | 14 | 89 | 75 | 82 | **280** | 25 | `1/9/7/4` | 1 (Tào/Hạ Hầu) | Hứa Xương (19) | Tào Tháo (1) | 4 | Ngoại giao, Nhân tài, Chế tạo, Liên hoàn |
| 80 | 104 | Ext | **Tào Ngang** / Cao Ang (曹昂) | 175–197 | 54 | 60 | 53 | 49 | 68 | **284** | 25 | `9/14/4/5` | 1 (Tào/Hạ Hầu) | Hứa Xương (19) | Tào Tháo (1) | 3 | Điệp báo, Kỵ binh, Hỗn loạn |
| 81 | 105 | Ext | **Tào Duệ** / Cao Rui (曹叡) | 205–239 | 62 | 65 | 80 | 73 | 73 | **353** | 25 | `14/11/4/3` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 2 | Tình báo, Tu sửa |
| 82 | 106 | Ext | **Tào Chân** / Cao Zhen (曹真) | 185–231 | 79 | 71 | 61 | 50 | 72 | **333** | 24 | `11/11/4/5` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 6 | Bộ binh, Thủy chiến, Lăn đá, Hỗn loạn, Tu sửa, Hư báo |
| 83 | 107 | Ext | **Tào Hưu** / Cao Xiu (曹休) | 190–228 | 74 | 73 | 65 | 59 | 74 | **345** | 26 | `8/11/4/4` | 1 (Tào/Hạ Hầu) | Hứa Xương (19) | Tào Tháo (1) | 6 | Mua chuộc, Phóng hỏa, Kỵ binh, Cung nỏ, Hỗn loạn, Tu sửa |
| 84 | 108 | Ext | **Tào Sảng** / Cao Shuang (曹爽) | 215–249 | 57 | 64 | 50 | 49 | 61 | **281** | 24 | `14/8/4/5` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 1 | Chế tạo |
| 85 | 109 | Ext | **Tào Thuần** / Cao Chun (曹純) | 170–210 | 55 | 62 | 51 | 44 | 49 | **261** | 24 | `6/7/5/4` | 1 (Tào/Hạ Hầu) | Hứa Xương (19) | Tào Tháo (1) | 3 | Lưu ngôn, Kỵ binh, Đồng thảo |
| 86 | 110 | Ext | **Hạ Hầu Mậu** / Xiahou Mao (夏侯楙) | 187–240 | 26 | 47 | 32 | 40 | 25 | **170** | 25 | `8/4/0/1` | 1 (Tào/Hạ Hầu) | Hoằng Nông (13) | Tào Tháo (1) | 0 | *(Không có)* |
| 87 | 111 | Ext | **Hạ Hầu Thượng** / Xiahou Shang (夏侯尚) | 188–225 | 69 | 65 | 67 | 54 | 64 | **319** | 24 | `12/11/3/5` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 7 | Tình báo, Mua chuộc, Phóng hỏa, Bộ binh, Hỗn loạn, Tu sửa, Hư báo |
| 88 | 112 | Ext | **Hạ Hầu Bá** / Xiahou Ba (夏侯霸) | 202–259 | 83 | 89 | 68 | 72 | 73 | **385** | 25 | `12/13/4/6` | 1 (Tào/Hạ Hầu) | Hoằng Nông (13) | Tào Tháo (1) | 8 | Tình báo, Nhân tài, Chế tạo, Phóng hỏa, Kỵ binh, Cung nỏ, Hỏa kế, Đồng thảo |
| 89 | 113 | Ext | **Hạ Hầu Uy** / Xiahou Wei (夏侯威) | 204–255 | 74 | 79 | 71 | 64 | 73 | **361** | 25 | `10/13/4/5` | 1 (Tào/Hạ Hầu) | Hoằng Nông (13) | Tào Tháo (1) | 6 | Tình báo, Mua chuộc, Lưu ngôn, Cung nỏ, Tu sửa, Hư báo |
| 90 | 114 | Ext | **Hạ Hầu Huệ** / Xiahou Hui (夏侯惠) | 206–245 | 80 | 71 | 80 | 78 | 73 | **382** | 25 | `12/13/4/4` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 7 | Tình báo, Nhân tài, Xúi phản, Cung nỏ, Đồng thảo, Hỗn loạn, Hư báo |
| 91 | 115 | Ext | **Hạ Hầu Hòa** / Xiahou He (夏侯和) | 207–265 | 84 | 67 | 85 | 74 | 73 | **383** | 25 | `10/13/4/4` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 7 | Ngoại giao, Chế tạo, Mua chuộc, Cung nỏ, Đồng thảo, Hỗn loạn, Hư báo |
| 92 | 116 | Ext | **Hạ Hầu Huyền** / Xiahou Xuan (夏侯玄) | 209–254 | 31 | 33 | 75 | 94 | 76 | **309** | 25 | `2/15/6/4` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 7 | Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Hỗn loạn, Liên hoàn, Hư báo |
| 93 | 117 | Ext | **Hạ Hầu Ân** / Xiahou En (夏侯恩) | 167–209 | 52 | 60 | 60 | 51 | 65 | **288** | 26 | `10/8/4/4` | 1 (Tào/Hạ Hầu) | Hứa Xương (19) | Tào Tháo (1) | 2 | Phóng hỏa, Đồng thảo |
| 94 | 118 | Ext | **Hạ Hầu Đức** / Xiahou De (夏侯德) | 187–219 | 55 | 64 | 57 | 52 | 66 | **294** | 24 | `9/11/5/4` | 1 (Tào/Hạ Hầu) | Hán Trung (38) | Tào Tháo (1) | 5 | Điệp báo, Bộ binh, Hỏa kế, Lăn đá, Tu sửa |
| 95 | 119 | Ext | **Lý Điển** / Li Dian (李典) | 161–216 | 70 | 72 | 46 | 38 | 55 | **281** | 22 | `10/9/4/6` | — | Trần Lưu (17) | Tào Tháo (1) | 4 | Phóng hỏa, Cung nỏ, Hỏa kế, Đồng thảo |
| 96 | 120 | Ext | **Nhạc Tiến** / Yue Jin (樂進) | 159–218 | 68 | 79 | 44 | 32 | 75 | **298** | 22 | `5/7/3/4` | — | Trần Lưu (17) | Tào Tháo (1) | 5 | Điệp báo, Cung nỏ, Thủy chiến, Lăn đá, Đồng thảo |
| 97 | 121 | Ext | **Vu Cấm** / Yu Jin (于禁) | 159–221 | 77 | 74 | 51 | 48 | 60 | **310** | 28 | `10/6/5/4` | — | Trần Lưu (17) | Tào Tháo (1) | 5 | Phóng hỏa, Cung nỏ, Thủy chiến, Hỏa kế, Mạ trận |
| 98 | 122 | Ext | **Bàng Đức** / Pang De (龐德) | 179–219 | 82 | 96 | 71 | 35 | 70 | **354** | 35 | `4/11/4/6` | — | Tây Lương (1) | Mã Đằng (71) | 7 | Tình báo, Kỵ binh, Cung nỏ, Lăn đá, Hỗn loạn, Mạ trận, Hư báo |
| 99 | 123 | Ext | **Tuân Du** / Xun You (荀攸) | 157–214 | 60 | 38 | 94 | 91 | 80 | **363** | 27 | `8/11/6/0` | — | Hứa Xương (19) | Tào Tháo (1) | 10 | Ngoại giao, Tình báo, Nhân tài, Xúi phản, Lưu ngôn, Phóng hỏa, Hỏa kế, Đồng thảo, Hỗn loạn, Hư báo |
| 100 | 124 | Ext | **Trình Dục** / Cheng Yu (程昱) | 141–220 | 82 | 25 | 91 | 80 | 74 | **352** | 22 | `12/8/7/3` | — | Hứa Xương (19) | Tào Tháo (1) | 13 | Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Phóng hỏa, Điệp báo, Hỏa kế, Hỗn loạn, Liên hoàn, Tu sửa, Hư báo |
| 101 | 125 | Ext | **Lưu Diệp** / Liu Ye (劉曄) | 171–234 | 56 | 33 | 83 | 76 | 79 | **327** | 27 | `9/13/4/4` | — | Thọ Xuân (23) | Tào Tháo (1) | 8 | Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Điệp báo, Liên hoàn, Tu sửa |
| 102 | 126 | Ext | **Mãn Sủng** / Man Chong (滿寵) | 170–242 | 72 | 37 | 81 | 69 | 92 | **351** | 29 | `8/12/5/2` | — | Hứa Xương (19) | Tào Tháo (1) | 9 | Ngoại giao, Tình báo, Nhân tài, Mua chuộc, Lưu ngôn, Điệp báo, Hỗn loạn, Tu sửa, Hư báo |
| 103 | 127 | Ext | **Mao Giới** / Mao Jie (毛玠) | 161–216 | 48 | 63 | 47 | 78 | 55 | **291** | 30 | `7/8/4/4` | — | Hứa Xương (19) | Tào Tháo (1) | 6 | Tình báo, Nhân tài, Thủy chiến, Hỏa kế, Đồng thảo, Tu sửa |
| 104 | 128 | Ext | **Đổng Chiêu** / Dong Zhao (董昭) | 172–236 | 49 | 52 | 63 | 77 | 60 | **301** | 21 | `4/4/5/3` | — | Hứa Xương (19) | Tào Tháo (1) | 4 | Nhân tài, Lưu ngôn, Điệp báo, Đồng thảo |
| 105 | 129 | Ext | **Hoa Hâm** / Hua Xin (華歆) | 157–231 | 26 | 45 | 66 | 75 | 32 | **244** | 11 | `9/3/3/5` | — | Sài Tang (28) | Tào Tháo (1) | 4 | Ngoại giao, Mua chuộc, Phóng hỏa, Điệp báo |
| 106 | 130 | Ext | **Vương Lãng** / Wang Lang (王朗) | 152–228 | 52 | 41 | 63 | 62 | 63 | **281** | 32 | `11/5/5/4` | — | Cối Kê (27) | — | 5 | Tình báo, Nhân tài, Lưu ngôn, Phóng hỏa, Đồng thảo |
| 107 | 131 | Ext | **Chung Do** / Zhong Yao (鍾繇) | 151–230 | 16 | 15 | 67 | 79 | 31 | **208** | 33 | `9/8/4/1` | — | Trường An (14) | Tào Tháo (1) | 7 | Tình báo, Chế tạo, Mua chuộc, Lưu ngôn, Đồng thảo, Tu sửa, Hư báo |
| 108 | 132 | Ext | **Trần Quần** / Chen Qun (陳群) | 187–236 | 71 | 48 | 91 | 90 | 74 | **374** | 34 | `12/11/5/2` | — | Hứa Xương (19) | Tào Tháo (1) | 8 | Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Lăn đá, Hỗn loạn, Tu sửa, Hư báo |
| 109 | 133 | Ext | **Trần Đăng** / Chen Deng (陳登) | 170–207 | 40 | 26 | 70 | 72 | 75 | **283** | 79 | `3/9/6/3` | — | Hạ Bì (21) | Đào Khiêm (80) | 8 | Ngoại giao, Tình báo, Mua chuộc, Xúi phản, Lưu ngôn, Hỏa kế, Lăn đá, Hư báo |
| 110 | 134 | Ext | **Trần Khuê** / Chen Gui (陳珪) | 132–205 | 28 | 18 | 69 | 77 | 79 | **271** | 79 | `0/12/7/0` | — | Hạ Bì (21) | Đào Khiêm (80) | 7 | Ngoại giao, Nhân tài, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Hư báo |
| 111 | 135 | Ext | **Trần Lâm** / Chen Lin (陳琳) | 160–217 | 53 | 21 | 80 | 67 | 56 | **277** | 38 | `6/9/5/4` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 5 | Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Điệp báo |
| 112 | 136 | Ext | **Tưởng Tế** / Jiang Ji (蔣濟) | 191–249 | 30 | 26 | 82 | 70 | 51 | **259** | 32 | `7/7/6/2` | — | Hứa Xương (19) | Tào Tháo (1) | 7 | Tình báo, Nhân tài, Chế tạo, Mua chuộc, Lưu ngôn, Điệp báo, Đồng thảo |
| 113 | 137 | Ext | **Tưởng Cán** / Jiang Gan (蔣幹) | 175–215 | 31 | 22 | 68 | 26 | 13 | **160** | 15 | `8/1/1/0` | — | Hứa Xương (19) | Tào Tháo (1) | 2 | Tình báo, Lưu ngôn |
| 114 | 138 | Ext | **Giả Quỳ** / Jia Kui (賈逵) | 174–228 | 59 | 54 | 64 | 73 | 69 | **319** | 29 | `7/7/5/4` | — | Thọ Xuân (23) | Tào Tháo (1) | 4 | Nhân tài, Điệp báo, Liên hoàn, Hư báo |
| 115 | 139 | Ext | **Tân Tỉ** / Xin Pi (辛毗) | 171–236 | 40 | 51 | 73 | 80 | 82 | **326** | 17 | `7/7/5/3` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 7 | Ngoại giao, Tình báo, Nhân tài, Xúi phản, Điệp báo, Hỗn loạn, Hư báo |
| 116 | 140 | Ext | **Tân Bình** / Xin Ping (辛評) | 165–204 | 63 | 70 | 67 | 54 | 65 | **319** | 115 | `7/8/3/4` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 5 | Tình báo, Nhân tài, Chế tạo, Điệp báo, Hỗn loạn |
| 117 | 141 | Ext | **Vương Xán** / Wang Can (王粲) | 177–217 | 29 | 26 | 82 | 85 | 69 | **291** | 30 | `3/7/6/2` | — | Hứa Xương (19) | Lưu Biểu (69) | 7 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Điệp báo, Liên hoàn |
| 118 | 142 | Ext | **Lữ Kiền** / Lu Qian (呂虔) | 169–225 | 48 | 72 | 29 | 16 | 57 | **222** | 30 | `10/10/4/4` | — | Từ Châu (18) | Tào Tháo (1) | 2 | Chế tạo, Hỗn loạn |
| 119 | 144 | Ext | **Tang Bá** / Zang Ba (臧霸) | 172–230 | 44 | 77 | 44 | 33 | 72 | **270** | 16 | `6/12/3/6` | — | Từ Châu (18) | Đào Khiêm (80) | 3 | Phóng hỏa, Điệp báo, Bộ binh |
| 120 | 145 | Ext | **Xa Trụ** / Che Zhou (車冑) | 164–199 | 64 | 71 | 64 | 64 | 60 | **323** | 21 | `8/4/4/4` | — | Hứa Xương (19) | Tào Tháo (1) | 3 | Bộ binh, Hỏa kế, Tu sửa |
| 121 | 148 | Ext | **Văn Sính** / Wen Ping (文聘) | 178–230 | 77 | 84 | 23 | 15 | 56 | **255** | 38 | `7/8/5/5` | — | Tương Dương (31) | Lưu Biểu (69) | 5 | Phóng hỏa, Cung nỏ, Thủy chiến, Lăn đá, Mạ trận |
| 122 | 149 | Ext | **Chu Linh** / Zhu Ling (朱靈) | 172–230 | 67 | 75 | 35 | 29 | 40 | **246** | 34 | `9/10/4/5` | — | Bộc Dương (16) | Viên Thiệu (63) | 2 | Phóng hỏa, Hỏa kế |
| 123 | 150 | Ext | **Quách Hoài** / Guo Huai (郭淮) | 187–255 | 79 | 72 | 67 | 65 | 54 | **337** | 15 | `8/6/2/4` | — | Hoằng Nông (13) | Tào Tháo (1) | 8 | Lưu ngôn, Phóng hỏa, Bộ binh, Kỵ binh, Hỏa kế, Lăn đá, Tu sửa, Mạ trận |
| 124 | 151 | Ext | **Hác Chiêu** / Hao Zhao (郝昭) | 172–229 | 87 | 84 | 83 | 80 | 84 | **418** | 23 | `13/15/7/5` | — | An Định (2) | Tào Tháo (1) | 12 | Tình báo, Chế tạo, Mua chuộc, Phóng hỏa, Bộ binh, Cung nỏ, Hỏa kế, Lăn đá, Hỗn loạn, Tu sửa, Mạ trận, Hư báo |
| 125 | 152 | Ext | **Vương Song** / Wang Shuang (王雙) | 180–228 | 72 | 90 | 24 | 23 | 34 | **243** | 24 | `8/10/3/5` | — | Hoằng Nông (13) | Tào Tháo (1) | 4 | Cung nỏ, Lăn đá, Đồng thảo, Mạ trận |
| 126 | 156 | Ext | **Tư Mã Lãng** / Sima Lang (司馬朗) | 171–217 | 24 | 38 | 67 | 86 | 51 | **266** | 26 | `11/12/4/4` | 4 (Tư Mã) | Lạc Dương (15) | Tào Tháo (1) | 5 | Tình báo, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn |
| 127 | 157 | Ext | **Tư Mã Phu** / Sima Fu (司馬孚) | 185–272 | 64 | 35 | 70 | 82 | 80 | **331** | 26 | `3/13/5/2` | 4 (Tư Mã) | Lạc Dương (15) | Tào Tháo (1) | 5 | Ngoại giao, Tình báo, Chế tạo, Điệp báo, Hỗn loạn |
| 128 | 158 | Ext | **Tư Mã Vọng** / Sima Wang (司馬望) | 216–271 | 66 | 50 | 72 | 80 | 65 | **333** | 28 | `12/7/5/3` | 4 (Tư Mã) | Hoằng Nông (13) | Tào Tháo (1) | 7 | Tình báo, Nhân tài, Chế tạo, Điệp báo, Lăn đá, Hỗn loạn, Hư báo |
| 129 | 159 | Ext | **Tư Mã Viêm** / Sima Yan (司馬炎) | 236–290 | 92 | 85 | 74 | 55 | 72 | **378** | 26 | `15/7/4/5` | 4 (Tư Mã) | Lạc Dương (15) | Tào Tháo (1) | 7 | Nhân tài, Mua chuộc, Kỵ binh, Thủy chiến, Lăn đá, Liên hoàn, Hư báo |
| 130 | 160 | Ext | **Trương Hổ** / Zhang Hu (張虎) | 195–245 | 60 | 60 | 57 | 53 | 63 | **293** | 22 | `2/4/3/4` | — | Lạc Dương (15) | Tào Tháo (1) | 2 | Kỵ binh, Hỏa kế |
| 131 | 161 | Ext | **Nhạc Lâm** / Yue Chen (樂綝) | 207–257 | 57 | 62 | 44 | 26 | 30 | **219** | 22 | `6/7/4/5` | — | Lạc Dương (15) | Tào Tháo (1) | 3 | Phóng hỏa, Cung nỏ, Hỏa kế |
| 132 | 164 | Ext | **Tôn Lễ** / Sun Li (孫禮) | 180–250 | 66 | 72 | 69 | 62 | 59 | **328** | 21 | `1/6/4/4` | — | Hứa Xương (19) | Tào Tháo (1) | 4 | Phóng hỏa, Bộ binh, Hỏa kế, Lăn đá |
| 133 | 166 | Ext | **Thân Đam** / Shen Dan (申耽) | 188–230 | 60 | 72 | 55 | 48 | 60 | **295** | 36 | `8/8/3/4` | — | Hán Trung (38) | Trương Lỗ (73) | 2 | Nhân tài, Hỏa kế |
| 134 | 168 | Ext | **Mạnh Đạt** / Meng Da (孟達) | 172–228 | 70 | 72 | 71 | 53 | 47 | **313** | 40 | `7/5/3/5` | — | Vĩnh An (40) | Lưu Chương (70) | 6 | Tình báo, Mua chuộc, Xúi phản, Phóng hỏa, Cung nỏ, Hư báo |
| 135 | 169 | Ext | **Giả Sung** / Jia Chong (賈充) | 217–282 | 53 | 29 | 90 | 81 | 61 | **314** | 22 | `8/6/6/4` | — | Lạc Dương (15) | Tào Tháo (1) | 10 | Tình báo, Nhân tài, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Hỏa kế, Hỗn loạn, Tu sửa, Hư báo |
| 136 | 170 | Ext | **Trần Thái** / Chen Tai (陳泰) | 210–260 | 67 | 80 | 78 | 69 | 69 | **363** | 29 | `6/9/5/4` | — | Lạc Dương (15) | Tào Tháo (1) | 6 | Ngoại giao, Nhân tài, Chế tạo, Kỵ binh, Lăn đá, Tu sửa |
| 137 | 171 | Ext | **Trần Khiên** / Chen Qian (陳騫) | 225–281 | 60 | 74 | 62 | 45 | 55 | **296** | 26 | `7/8/5/4` | — | Lạc Dương (15) | Tào Tháo (1) | 4 | Điệp báo, Bộ binh, Hỏa kế, Tu sửa |
| 138 | 172 | Ext | **Vương Cơ** / Wang Ji (王基) | 195–261 | 75 | 69 | 67 | 45 | 53 | **309** | 28 | `6/8/3/4` | — | Lạc Dương (15) | Tào Tháo (1) | 4 | Lưu ngôn, Kỵ binh, Lăn đá, Hỗn loạn |
| 139 | 173 | Ext | **Vương Sưởng** / Wang Chang (王昶) | 208–259 | 72 | 70 | 56 | 49 | 60 | **307** | 20 | `8/6/4/3` | — | Hứa Xương (19) | Tào Tháo (1) | 3 | Bộ binh, Hỗn loạn, Liên hoàn |
| 140 | 175 | Ext | **Quán Khâu Kiệm** / Wuqiu Jian (毌丘儉) | 202–255 | 75 | 79 | 50 | 47 | 52 | **303** | 39 | `13/3/5/5` | — | Thọ Xuân (23) | Tào Tháo (1) | 4 | Bộ binh, Thủy chiến, Hỗn loạn, Mạ trận |
| 141 | 176 | Ext | **Văn Khâm** / Wen Qin (文欽) | 200–257 | 74 | 81 | 39 | 36 | 55 | **285** | 39 | `12/8/3/5` | — | Thọ Xuân (23) | Tào Tháo (1) | 4 | Cung nỏ, Hỏa kế, Liên hoàn, Mạ trận |
| 142 | 177 | Ext | **Gia Cát Đản** / Zhuge Dan (諸葛誕) | 210–258 | 74 | 82 | 71 | 59 | 84 | **370** | 38 | `13/7/3/6` | 7 (Gia Cát) | Thọ Xuân (23) | Tào Tháo (1) | 7 | Nhân tài, Phóng hỏa, Kỵ binh, Cung nỏ, Đồng thảo, Hỗn loạn, Mạ trận |
| 143 | 178 | Ext | **Vương Kinh** / Wang Jing (王經) | 206–260 | 60 | 48 | 73 | 68 | 71 | **320** | 23 | `6/10/5/3` | — | Thiên Thủy (3) | Tào Tháo (1) | 7 | Ngoại giao, Tình báo, Chế tạo, Mua chuộc, Đồng thảo, Hỗn loạn, Hư báo |
| 144 | 179 | Ext | **Hồ Tuân** / Hu Zun (胡遵) | 208–256 | 67 | 66 | 49 | 48 | 62 | **292** | 24 | `5/7/5/4` | — | Hoằng Nông (13) | Tào Tháo (1) | 2 | Điệp báo, Thủy chiến |
| 145 | 180 | Ext | **Hồ Liệt** / Hu Lie (胡烈) | 216–270 | 60 | 64 | 41 | 24 | 57 | **246** | 27 | `8/7/2/3` | — | Trường An (14) | Tào Tháo (1) | 1 | Hỗn loạn |
| 146 | 181 | Ext | **Hồ Phấn** / Hu Fen (胡奮) | 224–288 | 76 | 65 | 68 | 24 | 61 | **294** | 28 | `10/9/5/3` | — | Trường An (14) | Tào Tháo (1) | 4 | Điệp báo, Kỵ binh, Hỏa kế, Đồng thảo |
| 147 | 182 | Ext | **Điền Tục** / Tian Xu (田續) | 218–270 | 60 | 62 | 50 | 39 | 51 | **262** | 97 | `5/2/2/6` | — | Thành Đô (43) | Tào Tháo (1) | 4 | Phóng hỏa, Hỏa kế, Hỗn loạn, Mạ trận |
| 148 | 183 | Ext | **Sư Toản** / Shi Zuan (師纂) | 221–264 | 71 | 69 | 31 | 45 | 53 | **269** | 24 | `6/7/4/4` | — | Thành Đô (43) | Tào Tháo (1) | 3 | Bộ binh, Lăn đá, Tu sửa |
| 149 | 184 | Ext | **Đặng Trung** / Deng Zhong (鄧忠) | 234–264 | 71 | 78 | 53 | 42 | 60 | **304** | 19 | `7/9/4/4` | — | Hoằng Nông (13) | Tào Tháo (1) | 6 | Tình báo, Cung nỏ, Hỏa kế, Lăn đá, Hỗn loạn, Mạ trận |
| 150 | 186 | Ext | **Dương Hỗ** / Yang Hu (羊祜) | 221–278 | 90 | 73 | 80 | 78 | 85 | **406** | 27 | `11/12/5/6` | — | Tương Dương (31) | Tào Tháo (1) | 10 | Ngoại giao, Mua chuộc, Bộ binh, Cung nỏ, Thủy chiến, Hỗn loạn, Liên hoàn, Tu sửa, Mạ trận, Hư báo |
| 151 | 187 | Ext | **Đỗ Dự** / Du Yu (杜預) | 222–284 | 84 | 86 | 82 | 71 | 79 | **402** | 26 | `10/11/5/6` | — | Tương Dương (31) | Tào Tháo (1) | 10 | Tình báo, Chế tạo, Lưu ngôn, Bộ binh, Kỵ binh, Thủy chiến, Hỏa kế, Liên hoàn, Tu sửa, Hư báo |
| 152 | 188 | Ext | **Vương Tuấn** / Wang Jun (王濬) | 206–286 | 86 | 83 | 79 | 72 | 82 | **402** | 26 | `6/11/5/7` | — | Thành Đô (43) | Tào Tháo (1) | 10 | Ngoại giao, Lưu ngôn, Phóng hỏa, Bộ binh, Kỵ binh, Thủy chiến, Hỏa kế, Đồng thảo, Liên hoàn, Mạ trận |
| 153 | 189 | Ext | **Vương Hồn** / Wang Hun (王渾) | 215–297 | 71 | 41 | 62 | 80 | 55 | **309** | 40 | `5/9/5/3` | — | Hứa Xương (19) | Tào Tháo (1) | 6 | Tình báo, Nhân tài, Chế tạo, Bộ binh, Đồng thảo, Tu sửa |
| 154 | 192 | Ext | **Hoàn Phạm** / Huan Fan (桓範) | 208–249 | 39 | 19 | 81 | 60 | 66 | **265** | 26 | `2/9/5/1` | — | Lạc Dương (15) | Tào Tháo (1) | 7 | Tình báo, Nhân tài, Mua chuộc, Xúi phản, Lưu ngôn, Liên hoàn, Hư báo |
| 155 | 194 | Ext | **Dương Tu** / Yang Xiu (楊修) | 185–219 | 32 | 26 | 93 | 83 | 50 | **284** | 32 | `8/9/5/4` | — | Hứa Xương (19) | Tào Tháo (1) | 8 | Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Điệp báo, Hỏa kế, Đồng thảo, Tu sửa |
| 156 | 195 | Ext | **Hứa Nghi** / Xu Yi (許儀) | 222–263 | 40 | 65 | 52 | 28 | 50 | **235** | 25 | `8/6/1/6` | — | Hứa Xương (19) | Tào Tháo (1) | 3 | Phóng hỏa, Lăn đá, Tu sửa |
| 157 | 199 | Ext | **Điền Trù** / Tian Chou (田疇) | 174–214 | 72 | 73 | 47 | 59 | 76 | **327** | 93 | `8/9/5/4` | — | Hứa Xương (19) | Tào Tháo (1) | 4 | Tình báo, Lăn đá, Hỗn loạn, Liên hoàn |
| 158 | 205 | Ext | **Viên Đàm** / Yuan Tan (袁譚) | 165–205 | 61 | 54 | 44 | 59 | 54 | **272** | 101 | `13/6/4/4` | 6 (Viên) | Bắc Hải (12) | Viên Thiệu (63) | 3 | Điệp báo, Hỏa kế, Tu sửa |
| 159 | 206 | Ext | **Viên Hi** / Yuan Xi (袁熙) | 167–207 | 70 | 54 | 65 | 64 | 53 | **306** | 101 | `6/9/5/4` | 6 (Viên) | Đại Huyện (7) | Viên Thiệu (63) | 4 | Bộ binh, Hỏa kế, Hỗn loạn, Tu sửa |
| 160 | 207 | Ext | **Viên Thượng** / Yuan Shang (袁尚) | 170–207 | 61 | 72 | 46 | 52 | 60 | **291** | 101 | `10/9/4/5` | 6 (Viên) | Nghiệp Thành (10) | Viên Thiệu (63) | 4 | Phóng hỏa, Kỵ binh, Hỏa kế, Mạ trận |
| 161 | 209 | Ext | **Thẩm Phối** / Shen Pei (審配) | 156–204 | 74 | 70 | 69 | 84 | 76 | **373** | 102 | `13/15/5/5` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 7 | Tình báo, Nhân tài, Lưu ngôn, Bộ binh, Lăn đá, Hỗn loạn, Mạ trận |
| 162 | 210 | Ext | **Quách Đồ** / Guo Tu (郭圖) | 155–205 | 39 | 33 | 71 | 82 | 40 | **265** | 105 | `5/6/5/3` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 8 | Tình báo, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Đồng thảo, Hỗn loạn, Hư báo |
| 163 | 211 | Ext | **Phùng Kỷ** / Feng Ji (逢紀) | 153–202 | 65 | 53 | 83 | 65 | 53 | **319** | 104 | `10/4/4/3` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 6 | Tình báo, Mua chuộc, Xúi phản, Lưu ngôn, Đồng thảo, Tu sửa |
| 164 | 212 | Ext | **Hứa Du** / Xu You (許攸) | 155–204 | 50 | 46 | 62 | 77 | 42 | **277** | 11 | `10/5/1/4` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 5 | Tình báo, Mua chuộc, Lưu ngôn, Bộ binh, Hỗn loạn |
| 165 | 213 | Ext | **Thuần Vu Quỳnh** / Chunyu Qiong (淳于瓊) | 146–200 | 65 | 75 | 61 | 48 | 57 | **306** | 96 | `9/8/1/4` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 3 | Bộ binh, Hỏa kế, Mạ trận |
| 166 | 214 | Ext | **Cao Lãm** / Gao Lan (高覽) | 159–205 | 67 | 74 | 50 | 40 | 62 | **293** | 31 | `5/8/4/3` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 2 | Bộ binh, Tu sửa |
| 167 | 216 | Ext | **Tưởng Nghĩa Cừ** / Jiang Yiqu (蔣義渠) | 159–205 | 64 | 71 | 36 | 32 | 60 | **263** | 105 | `5/6/5/4` | — | Nam Bì (9) | Viên Thiệu (63) | 1 | Kỵ binh |
| 168 | 219 | Ext | **Lữ Khoáng** / Lu Kuang (呂曠) | 162–207 | 62 | 72 | 30 | 25 | 52 | **241** | 106 | `0/2/4/5` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 2 | Kỵ binh, Hỏa kế |
| 169 | 220 | Ext | **Lữ Tường** / Lu Xiang (呂翔) | 164–207 | 67 | 77 | 22 | 17 | 42 | **225** | 106 | `9/3/4/4` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 2 | Kỵ binh, Hỏa kế |
| 170 | 222 | Ext | **Hàn Phức** / Han Fu (韓馥) | 149–191 | 58 | 66 | 54 | 41 | 33 | **252** | 139 | `6/8/4/0` | — | Nghiệp Thành (10) | — | 3 | Bộ binh, Hỏa kế, Tu sửa |
| 171 | 224 | Ext | **Phan Phụng** / Pan Feng (潘鳳) | 167–191 | 65 | 79 | 18 | 14 | 23 | **199** | 136 | `1/4/4/5` | — | Nghiệp Thành (10) | Hàn Phức (222) | 2 | Cung nỏ, Hỏa kế |
| 172 | 225 | Ext | **Trương Yên** / Zhang Yan (張燕) | 171–210 | 76 | 69 | 53 | 44 | 76 | **318** | 40 | `6/8/3/3` | — | Hứa Xương (19) | Tào Tháo (1) | 5 | Điệp báo, Bộ binh, Hỗn loạn, Liên hoàn, Tu sửa |
| 173 | 226 | Ext | **Lý Thôi** / Li Jue (李傕) | 148–198 | 47 | 63 | 44 | 40 | 28 | **222** | 1 | `6/0/4/3` | — | Trường An (14) | — | 3 | Tình báo, Kỵ binh, Hỏa kế |
| 174 | 227 | Ext | **Quách Dĩ** / Guo Si (郭汜) | 146–197 | 59 | 64 | 33 | 34 | 39 | **229** | 1 | `9/7/4/4` | — | Hoằng Nông (13) | Đổng Trác (62) | 3 | Bộ binh, Hỏa kế, Tu sửa |
| 175 | 228 | Ext | **Trương Tế** / Zhang Ji (張濟) | 144–196 | 76 | 70 | 58 | 65 | 72 | **341** | 148 | `6/3/2/4` | — | Uyển Thành (29) | Đổng Trác (62) | 3 | Bộ binh, Hỏa kế, Đồng thảo |
| 176 | 229 | Ext | **Phàn Trù** / Fan Chou (樊稠) | 153–195 | 67 | 81 | 25 | 15 | 36 | **224** | 4 | `10/8/4/6` | — | Trường An (14) | Đổng Trác (62) | 5 | Phóng hỏa, Kỵ binh, Lăn đá, Đồng thảo, Mạ trận |
| 177 | 230 | Ext | **Từ Vinh** / Xu Rong (徐榮) | 147–192 | 40 | 54 | 39 | 44 | 40 | **217** | 150 | `7/8/3/4` | — | Trường An (14) | Đổng Trác (62) | 1 | Cung nỏ |
| 178 | 231 | Ext | **Đổng Mân** / Dong Min (董旻) | 149–192 | 45 | 55 | 49 | 33 | 45 | **227** | 1 | `13/6/1/2` | — | Trường An (14) | Đổng Trác (62) | 1 | Tu sửa |
| 179 | 234 | Ext | **Lý Túc** / Li Su (李肅) | 156–192 | 38 | 54 | 67 | 68 | 41 | **268** | 5 | `9/1/1/0` | — | Lạc Dương (15) | Đổng Trác (62) | 4 | Mua chuộc, Xúi phản, Lưu ngôn, Hỏa kế |
| 180 | 235 | Ext | **Vương Doãn** / Wang Yun (王允) | 137–192 | 57 | 39 | 69 | 85 | 67 | **317** | 95 | `5/13/6/2` | — | Trường An (14) | Đổng Trác (62) | 8 | Tình báo, Nhân tài, Mua chuộc, Xúi phản, Lưu ngôn, Đồng thảo, Liên hoàn, Hư báo |
| 181 | 236 | Ext | **Hoàng Phủ Tung** / Huangfu Song (皇甫嵩) | 139–195 | 69 | 69 | 64 | 75 | 76 | **353** | 33 | `3/7/4/4` | — | Lạc Dương (15) | Đổng Trác (62) | 4 | Tình báo, Nhân tài, Kỵ binh, Hỏa kế |
| 182 | 237 | Ext | **Chu Tuấn** / Zhu Jun (朱儁) | 149–195 | 79 | 76 | 60 | 74 | 83 | **372** | 88 | `5/12/5/5` | — | Lạc Dương (15) | Đổng Trác (62) | 7 | Tình báo, Nhân tài, Kỵ binh, Cung nỏ, Hỏa kế, Tu sửa, Hư báo |
| 183 | 238 | Ext | **Lư Thực** / Lu Zhi (盧植) | 139–192 | 86 | 66 | 82 | 70 | 83 | **387** | 87 | `5/10/6/4` | — | Bắc Bình (6) | Viên Thiệu (63) | 9 | Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Phóng hỏa, Kỵ binh, Hỏa kế, Đồng thảo, Hư báo |
| 184 | 239 | Ext | **Thái Ung** / Cai Yong (蔡邕) | 153–192 | 39 | 34 | 84 | 64 | 70 | **291** | 5 | `3/12/6/1` | — | Trường An (14) | Đổng Trác (62) | 5 | Tình báo, Nhân tài, Chế tạo, Điệp báo, Liên hoàn |
| 185 | 244 | Ext | **Đổng Thừa** / Dong Cheng (董承) | 154–200 | 79 | 72 | 56 | 44 | 80 | **331** | 92 | `12/13/4/5` | — | Trường An (14) | Đổng Trác (62) | 5 | Bộ binh, Kỵ binh, Hỗn loạn, Liên hoàn, Tu sửa |
| 186 | 245 | Ext | **Trương Mạo** / Zhang Miao (張邈) | 155–195 | 50 | 58 | 27 | 17 | 36 | **188** | 145 | `8/13/3/2` | — | Trần Lưu (17) | Tào Tháo (1) | 2 | Phóng hỏa, Hỏa kế |
| 187 | 246 | Ext | **Hầu Thành** / Hou Cheng (侯成) | 158–208 | 65 | 68 | 41 | 40 | 42 | **256** | 18 | `4/5/4/3` | — | Hạ Bì (21) | Đổng Trác (62) | 3 | Kỵ binh, Lăn đá, Mạ trận |
| 188 | 247 | Ext | **Ngụy Tục** / Wei Xu (魏續) | 156–200 | 61 | 74 | 44 | 39 | 40 | **258** | 11 | `5/3/4/4` | — | Hạ Bì (21) | Đổng Trác (62) | 3 | Phóng hỏa, Hỏa kế, Hỗn loạn |
| 189 | 248 | Ext | **Tống Hiến** / Song Xian (宋憲) | 157–200 | 50 | 58 | 47 | 48 | 38 | **241** | 14 | `5/2/4/3` | — | Hạ Bì (21) | Đổng Trác (62) | 3 | Cung nỏ, Hỏa kế, Lăn đá |
| 190 | 254 | Ext | **Kỷ Linh** / Ji Ling (紀靈) | 155–199 | 72 | 80 | 34 | 29 | 49 | **264** | 140 | `8/8/4/5` | — | Thọ Xuân (23) | Viên Thuật (72) | 7 | Phóng hỏa, Bộ binh, Kỵ binh, Đồng thảo, Liên hoàn, Tu sửa, Mạ trận |
| 191 | 257 | Ext | **Trương Huân** / Zhang Xun (張勳) | 156–203 | 70 | 64 | 65 | 41 | 61 | **301** | 138 | `8/6/3/5` | — | Thọ Xuân (23) | Viên Thuật (72) | 4 | Tình báo, Điệp báo, Lăn đá, Đồng thảo |
| 192 | 259 | Ext | **Lôi Bạc** / Lei Bo (雷薄) | 160–209 | 57 | 65 | 39 | 27 | 16 | **204** | 138 | `2/1/3/4` | — | Lư Giang (24) | Viên Thuật (72) | 3 | Bộ binh, Lăn đá, Tu sửa |
| 193 | 262 | Ext | **Viên Dận** / Yuan Yin (袁胤) | 163–200 | 27 | 24 | 60 | 63 | 65 | **239** | 140 | `9/6/4/0` | 6 (Viên) | Thọ Xuân (23) | Viên Thuật (72) | 2 | Hỏa kế, Lăn đá |
| 194 | 265 | Ext | **Nghiêm Cương** / Yan Gang (嚴綱) | 163–192 | 55 | 68 | 49 | 36 | 39 | **247** | 66 | `8/7/3/5` | — | Bắc Bình (6) | Công Tôn Toản (68) | 1 | Phóng hỏa |
| 195 | 266 | Ext | **Công Tôn Việt** / Gongsun Yue (公孫越) | 160–191 | 48 | 56 | 47 | 44 | 60 | **255** | 60 | `9/8/4/3` | — | Bắc Bình (6) | Công Tôn Toản (68) | 3 | Ngoại giao, Phóng hỏa, Mạ trận |
| 196 | 274 | Ext | **Công Tôn Khang** / Gongsun Kang (公孫康) | 181–221 | 61 | 70 | 63 | 50 | 71 | **315** | 10 | `14/6/5/4` | — | Tương Bình (5) | Công Tôn Độ (79) | 4 | Điệp báo, Bộ binh, Lăn đá, Tu sửa |
| 197 | 275 | Ext | **Công Tôn Cung** / Gongsun Gong (公孫恭) | 182–238 | 73 | 71 | 70 | 50 | 73 | **337** | 15 | `15/4/3/4` | — | Tương Bình (5) | Công Tôn Độ (79) | 5 | Ngoại giao, Tình báo, Lăn đá, Hỗn loạn, Hư báo |
| 198 | 276 | Ext | **Công Tôn Uyên** / Gongsun Yuan (公孫淵) | 205–238 | 76 | 77 | 64 | 60 | 74 | **351** | 10 | `15/0/4/5` | — | Tương Bình (5) | Tào Tháo (1) | 5 | Bộ binh, Cung nỏ, Lăn đá, Hỗn loạn, Mạ trận |
| 199 | 277 | Ext | **Khoái Lương** / Kuai Liang (蒯良) | 155–205 | 41 | 31 | 85 | 82 | 64 | **303** | 40 | `11/8/5/3` | — | Tương Dương (31) | Lưu Biểu (69) | 10 | Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Điệp báo, Lăn đá, Hỗn loạn, Tu sửa, Hư báo |
| 200 | 278 | Ext | **Khoái Việt** / Kuai Yue (蒯越) | 157–214 | 29 | 31 | 79 | 85 | 63 | **287** | 40 | `7/9/6/2` | — | Tương Dương (31) | Lưu Biểu (69) | 6 | Tình báo, Mua chuộc, Lưu ngôn, Hỗn loạn, Liên hoàn, Hư báo |
| 201 | 279 | Ext | **Lưu Kỳ** / Liu Qi (劉琦) | 180–209 | 47 | 13 | 73 | 61 | 68 | **262** | 45 | `5/9/5/3` | 8 (Lưu Biểu) | Giang Hạ (32) | Lưu Biểu (69) | 5 | Ngoại giao, Tình báo, Chế tạo, Thủy chiến, Tu sửa |
| 202 | 280 | Ext | **Lưu Tông** / Liu Cong (劉琮) | 185–230 | 46 | 56 | 49 | 62 | 51 | **264** | 45 | `6/6/1/3` | 8 (Lưu Biểu) | Tương Dương (31) | Tào Tháo (1) | 2 | Nhân tài, Lăn đá |
| 203 | 282 | Ext | **Hàn Huyền** / Han Xuan (韓玄) | 151–209 | 34 | 52 | 34 | 30 | 19 | **169** | 14 | `3/0/0/2` | — | Trường Sa (34) | — | 2 | Bộ binh, Hỗn loạn |
| 204 | 283 | Ext | **Trương Doãn** / Zhang Yun (張允) | 163–209 | 50 | 58 | 60 | 69 | 45 | **282** | 36 | `7/5/4/4` | — | Tương Dương (31) | Lưu Biểu (69) | 5 | Cung nỏ, Thủy chiến, Hỏa kế, Đồng thảo, Tu sửa |
| 205 | 285 | Ext | **Y Tịch** / Yi Ji (伊籍) | 162–226 | 57 | 22 | 83 | 84 | 72 | **318** | 80 | `10/11/6/1` | — | Tương Dương (31) | Lưu Biểu (69) | 9 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Điệp báo, Lăn đá, Liên hoàn, Tu sửa |
| 206 | 286 | Ext | **Hoắc Tuấn** / Huo Jun (霍峻) | 168–217 | 65 | 67 | 66 | 53 | 70 | **321** | 60 | `4/8/5/4` | — | Tử Đồng (41) | Lưu Biểu (69) | 4 | Điệp báo, Thủy chiến, Lăn đá, Mạ trận |
| 207 | 287 | Ext | **Phó Tốn** / Fu Xun (傅巽) | 156–228 | 35 | 43 | 67 | 74 | 53 | **272** | 38 | `3/5/5/2` | — | Tương Dương (31) | Lưu Biểu (69) | 4 | Tình báo, Chế tạo, Mua chuộc, Điệp báo |
| 208 | 288 | Ext | **Thái Hòa** / Cai He (蔡和) | 180–209 | 40 | 51 | 40 | 36 | 36 | **203** | 36 | `6/5/3/4` | — | Tương Dương (31) | Lưu Biểu (69) | 2 | Phóng hỏa, Tu sửa |
| 209 | 289 | Ext | **Thái Trung** / Cai Zhong (蔡中) | 182–209 | 30 | 49 | 38 | 41 | 35 | **193** | 36 | `6/4/3/4` | — | Tương Dương (31) | Lưu Biểu (69) | 1 | Điệp báo |
| 210 | 292 | Ext | **Tô Phi** / Su Fei (蘇飛) | 172–220 | 64 | 68 | 30 | 16 | 75 | **253** | 50 | `10/9/2/3` | — | Giang Hạ (32) | Lưu Biểu (69) | 3 | Điệp báo, Thủy chiến, Hỏa kế |
| 211 | 293 | Ext | **Kim Toàn** / Jin Xuan (金旋) | 155–209 | 34 | 50 | 26 | 30 | 32 | **172** | 105 | `4/7/3/4` | — | Vũ Lăng (35) | — | 2 | Bộ binh, Hỏa kế |
| 212 | 294 | Ext | **Triệu Phạm** / Zhao Fan (趙範) | 158–212 | 48 | 50 | 53 | 58 | 41 | **250** | 66 | `7/8/4/3` | — | Quế Dương (37) | — | 2 | Bộ binh, Tu sửa |
| 213 | 295 | Ext | **Lưu Độ** / Liu Du (劉度) | 145–212 | 44 | 53 | 55 | 62 | 64 | **278** | 135 | `11/7/4/3` | — | Linh Lăng (36) | — | 3 | Bộ binh, Lăn đá, Tu sửa |
| 214 | 296 | Ext | **Lưu Hiền** / Liu Xian (劉賢) | 170–215 | 47 | 59 | 57 | 64 | 49 | **276** | 135 | `7/6/3/2` | — | Tương Dương (31) | Lưu Biểu (69) | 2 | Hỏa kế, Tu sửa |
| 215 | 297 | Ext | **Hình Đạo Vinh** / Xing Daorong (邢道榮) | 169–209 | 56 | 79 | 30 | 26 | 53 | **244** | 136 | `11/5/4/4` | — | Linh Lăng (36) | Lưu Biểu (69) | 1 | Mạ trận |
| 216 | 298 | Ext | **Củng Chí** / Gong Zhi (鞏志) | 158–220 | 43 | 46 | 65 | 59 | 50 | **263** | 92 | `4/5/5/3` | — | Tương Dương (31) | Lưu Biểu (69) | 3 | Cung nỏ, Hỏa kế, Tu sửa |
| 217 | 300 | Ext | **Bào Long** / Bao Long (鮑隆) | 170–209 | 61 | 70 | 39 | 27 | 45 | **242** | 56 | `11/8/4/5` | — | Tương Dương (31) | Lưu Biểu (69) | 1 | Cung nỏ |
| 218 | 302 | Ext | **Lưu Phong** / Liu Feng (劉封) | 190–220 | 60 | 67 | 57 | 51 | 60 | **295** | 75 | `1/9/5/5` | 2 (Lưu/Quan/Trương) | Tương Dương (31) | Lưu Bị (21) | 5 | Phóng hỏa, Cung nỏ, Hỏa kế, Lăn đá, Tu sửa |
| 219 | 303 | Ext | **Mi Trúc** / Mi Zhu (糜竺) | 165–221 | 35 | 40 | 65 | 78 | 80 | **298** | 79 | `6/12/6/1` | — | Từ Châu (18) | Đào Khiêm (80) | 6 | Tình báo, Nhân tài, Xúi phản, Điệp báo, Hỏa kế, Tu sửa |
| 220 | 304 | Ext | **Mi Phương** / Mi Fang (糜芳) | 169–230 | 60 | 66 | 24 | 19 | 22 | **191** | 82 | `7/1/3/5` | — | Từ Châu (18) | Đào Khiêm (80) | 5 | Kỵ binh, Thủy chiến, Hỏa kế, Đồng thảo, Mạ trận |
| 221 | 305 | Ext | **Tôn Càn** / Sun Qian (孫乾) | 165–215 | 33 | 41 | 70 | 74 | 90 | **308** | 77 | `9/12/6/2` | — | Từ Châu (18) | Đào Khiêm (80) | 6 | Ngoại giao, Tình báo, Nhân tài, Lưu ngôn, Điệp báo, Tu sửa |
| 222 | 306 | Ext | **Giản Ung** / Jian Yong (簡雍) | 172–222 | 39 | 39 | 70 | 76 | 77 | **301** | 74 | `9/11/4/5` | — | Bình Nguyên (11) | Lưu Bị (21) | 6 | Ngoại giao, Nhân tài, Chế tạo, Xúi phản, Điệp báo, Tu sửa |
| 223 | 307 | Ext | **Chu Thương** / Zhou Cang (周倉) | 164–219 | 63 | 85 | 29 | 36 | 59 | **272** | 73 | `11/14/4/5` | — | Tương Dương (31) | Lưu Bị (21) | 3 | Thủy chiến, Lăn đá, Mạ trận |
| 224 | 308 | Ext | **Liêu Hóa** / Liao Hua (廖化) | 181–264 | 61 | 63 | 60 | 47 | 65 | **296** | 80 | `7/10/4/4` | — | Tương Dương (31) | Lưu Bị (21) | 6 | Chế tạo, Phóng hỏa, Bộ binh, Cung nỏ, Hỏa kế, Mạ trận |
| 225 | 309 | Ext | **Mã Lương** / Ma Liang (馬良) | 187–222 | 72 | 41 | 85 | 94 | 87 | **379** | 77 | `9/11/5/5` | — | Tương Dương (31) | Lưu Bị (21) | 11 | Ngoại giao, Tình báo, Nhân tài, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Hỏa kế, Đồng thảo, Liên hoàn, Tu sửa |
| 226 | 310 | Ext | **Mã Tốc** / Ma Su (馬謖) | 190–228 | 72 | 69 | 85 | 68 | 69 | **363** | 80 | `15/8/4/6` | — | Tương Dương (31) | Lưu Bị (21) | 12 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Bộ binh, Liên hoàn, Tu sửa, Hư báo |
| 227 | 312 | Ext | **Tưởng Uyển** / Jiang Wan (蔣琬) | 175–246 | 74 | 61 | 85 | 93 | 83 | **396** | 77 | `8/12/4/4` | — | Vũ Lăng (35) | Lưu Bị (21) | 10 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Điệp báo, Bộ binh, Lăn đá, Liên hoàn, Tu sửa |
| 228 | 313 | Ext | **Phí Vĩ** / Fei Yi (費禕) | 193–253 | 38 | 17 | 75 | 88 | 82 | **300** | 70 | `7/11/5/3` | — | Giang Hạ (32) | Lưu Bị (21) | 8 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Điệp báo, Hỗn loạn, Tu sửa |
| 229 | 314 | Ext | **Đổng Doãn** / Dong Yun (董允) | 174–246 | 67 | 18 | 85 | 87 | 70 | **327** | 81 | `5/7/4/4` | — | Thành Đô (43) | Lưu Bị (21) | 6 | Tình báo, Nhân tài, Chế tạo, Xúi phản, Hỗn loạn, Tu sửa |
| 230 | 315 | Ext | **Đổng Hòa** / Dong He (董和) | 168–221 | 52 | 70 | 56 | 70 | 53 | **301** | 68 | `1/9/4/3` | — | Thành Đô (43) | Lưu Chương (70) | 3 | Tình báo, Chế tạo, Tu sửa |
| 231 | 317 | Ext | **Hướng Sủng** / Xiang Chong (向寵) | 176–240 | 82 | 40 | 84 | 75 | 79 | **360** | 79 | `10/11/4/5` | — | Tương Dương (31) | Lưu Bị (21) | 5 | Tình báo, Nhân tài, Bộ binh, Liên hoàn, Tu sửa |
| 232 | 318 | Ext | **Vương Bình** / Wang Ping (王平) | 182–248 | 80 | 75 | 67 | 55 | 78 | **355** | 68 | `10/10/5/4` | — | Hán Trung (38) | Trương Lỗ (73) | 7 | Tình báo, Điệp báo, Bộ binh, Hỏa kế, Lăn đá, Hỗn loạn, Mạ trận |
| 233 | 319 | Ext | **Mã Đại** / Ma Dai (馬岱) | 177–240 | 77 | 83 | 47 | 39 | 73 | **319** | 71 | `7/11/4/6` | 5 (Mã) | Tây Lương (1) | Mã Đằng (71) | 7 | Phóng hỏa, Điệp báo, Kỵ binh, Cung nỏ, Hỏa kế, Lăn đá, Mạ trận |
| 234 | 320 | Ext | **Trương Dực** / Zhang Yi (張翼) | 188–264 | 79 | 73 | 61 | 55 | 69 | **337** | 68 | `6/8/4/5` | — | Thành Đô (43) | Lưu Chương (70) | 7 | Mua chuộc, Phóng hỏa, Điệp báo, Bộ binh, Cung nỏ, Hỏa kế, Tu sửa |
| 235 | 321 | Ext | **Trương Nghi** / Zhang Ni (張嶷) | 190–254 | 59 | 73 | 67 | 72 | 77 | **348** | 65 | `6/12/5/4` | — | Giang Châu (42) | Lưu Bị (21) | 10 | Tình báo, Nhân tài, Lưu ngôn, Phóng hỏa, Kỵ binh, Hỏa kế, Lăn đá, Đồng thảo, Liên hoàn, Hư báo |
| 236 | 322 | Ext | **Ngô Ý** / Wu Yi (吳懿) | 166–237 | 79 | 76 | 74 | 79 | 75 | **383** | 60 | `9/11/4/5` | — | Thành Đô (43) | Lưu Chương (70) | 8 | Tình báo, Nhân tài, Mua chuộc, Bộ binh, Lăn đá, Đồng thảo, Liên hoàn, Tu sửa |
| 237 | 323 | Ext | **Ngô Ban** / Wu Ban (吳班) | 171–240 | 70 | 75 | 47 | 42 | 63 | **297** | 70 | `7/10/5/4` | — | Thành Đô (43) | Lưu Chương (70) | 3 | Bộ binh, Hỏa kế, Tu sửa |
| 238 | 324 | Ext | **Phùng Tập** / Feng Xi (馮習) | 191–222 | 61 | 60 | 40 | 41 | 51 | **253** | 71 | `6/6/3/5` | — | Vĩnh An (40) | Lưu Bị (21) | 1 | Hỗn loạn |
| 239 | 325 | Ext | **Trương Nam** / Zhang Nan (張南) | 168–222 | 46 | 56 | 46 | 43 | 52 | **243** | 106 | `8/6/3/4` | — | Vĩnh An (40) | Lưu Bị (21) | 1 | Thủy chiến |
| 240 | 326 | Ext | **Phó Dung** / Fu Rong (傅肜) | 168–222 | 62 | 70 | 66 | 60 | 69 | **327** | 70 | `5/12/4/4` | — | Vĩnh An (40) | Lưu Bị (21) | 2 | Kỵ binh, Lăn đá |
| 241 | 327 | Ext | **Phó Thiêm** / Fu Qian (傅僉) | 226–263 | 68 | 81 | 45 | 46 | 62 | **302** | 70 | `6/12/4/6` | — | Hán Trung (38) | Lưu Bị (21) | 4 | Kỵ binh, Hỏa kế, Lăn đá, Mạ trận |
| 242 | 329 | Ext | **Sa Ma Kha** / Shamo Ke (沙摩柯) | 167–222 | 70 | 91 | 23 | 17 | 43 | **244** | 67 | `2/7/4/5` | — | Vũ Lăng (35) | Lưu Bị (21) | 4 | Phóng hỏa, Bộ binh, Cung nỏ, Mạ trận |
| 243 | 330 | Ext | **Hoàng Quyền** / Huang Quan (黃權) | 167–240 | 71 | 45 | 84 | 71 | 66 | **337** | 57 | `7/8/4/4` | — | Thành Đô (43) | Lưu Chương (70) | 8 | Ngoại giao, Điệp báo, Bộ binh, Thủy chiến, Lăn đá, Đồng thảo, Hỗn loạn, Tu sửa |
| 244 | 331 | Ext | **Lý Khôi** / Li Hui (李恢) | 175–231 | 73 | 60 | 86 | 77 | 79 | **375** | 65 | `7/10/5/3` | — | Giang Châu (42) | Lưu Chương (70) | 4 | Ngoại giao, Nhân tài, Lăn đá, Hư báo |
| 245 | 332 | Ext | **Lý Nghiêm** / Li Yan (李嚴) | 185–234 | 76 | 86 | 80 | 44 | 72 | **358** | 69 | `12/9/4/4` | — | Vĩnh An (40) | Lưu Biểu (69) | 6 | Tình báo, Chế tạo, Phóng hỏa, Bộ binh, Lăn đá, Hư báo |
| 246 | 333 | Ext | **Lý Phong** / Li Feng (李豐) | 206–245 | 61 | 62 | 50 | 63 | 59 | **295** | 60 | `5/7/5/3` | — | Tương Dương (31) | Lưu Bị (21) | 5 | Tình báo, Chế tạo, Phóng hỏa, Đồng thảo, Tu sửa |
| 247 | 334 | Ext | **Lưu Ba** / Liu Ba (劉巴) | 175–222 | 51 | 55 | 70 | 63 | 49 | **288** | 66 | `6/10/3/3` | — | Thành Đô (43) | Lưu Bị (21) | 5 | Ngoại giao, Tình báo, Chế tạo, Lăn đá, Tu sửa |
| 248 | 335 | Ext | **Tần Mật** / Qin Mi (秦宓) | 182–226 | 38 | 31 | 71 | 65 | 67 | **272** | 69 | `5/13/7/5` | — | Thành Đô (43) | Lưu Chương (70) | 4 | Ngoại giao, Mua chuộc, Lưu ngôn, Điệp báo |
| 249 | 336 | Ext | **Hứa Tĩnh** / Xu Jing (許靖) | 169–222 | 35 | 21 | 76 | 77 | 56 | **265** | 70 | `5/6/4/3` | — | Thành Đô (43) | Lưu Chương (70) | 6 | Tình báo, Nhân tài, Xúi phản, Điệp báo, Hỗn loạn, Hư báo |
| 250 | 338 | Ext | **Dương Nghi** / Yang Yi (楊儀) | 183–235 | 72 | 61 | 70 | 72 | 56 | **331** | 71 | `8/8/4/2` | — | Tương Dương (31) | Tào Tháo (1) | 7 | Tình báo, Mua chuộc, Xúi phản, Phóng hỏa, Hỗn loạn, Tu sửa, Hư báo |
| 251 | 339 | Ext | **Đặng Chi** / Deng Zhi (鄧芝) | 182–251 | 69 | 51 | 84 | 78 | 93 | **375** | 73 | `8/12/6/5` | — | Thành Đô (43) | Lưu Chương (70) | 8 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Điệp báo, Liên hoàn, Tu sửa, Hư báo |
| 252 | 341 | Ext | **Cao Tường** / Gao Xiang (高翔) | 194–240 | 67 | 64 | 48 | 39 | 60 | **278** | 73 | `8/9/5/4` | — | Hán Trung (38) | Lưu Bị (21) | 4 | Phóng hỏa, Bộ binh, Hỏa kế, Tu sửa |
| 253 | 342 | Ext | **Tông Dự** / Zong Yu (宗預) | 211–264 | 33 | 36 | 72 | 40 | 73 | **254** | 70 | `4/10/5/2` | — | Tương Dương (31) | Lưu Bị (21) | 5 | Ngoại giao, Chế tạo, Lưu ngôn, Điệp báo, Hư báo |
| 254 | 344 | Ext | **Hoắc Dặc** / Huo Yi (霍弋) | 203–270 | 69 | 71 | 65 | 52 | 65 | **322** | 75 | `11/12/4/5` | — | Giang Châu (42) | Lưu Bị (21) | 5 | Bộ binh, Hỏa kế, Lăn đá, Tu sửa, Mạ trận |
| 255 | 346 | Ext | **Mã Trung** / Ma Zhong (Shu) (馬忠) | 203–249 | 78 | 69 | 52 | 31 | 60 | **290** | 73 | `7/12/5/4` | — | Giang Châu (42) | Lưu Chương (70) | 3 | Bộ binh, Đồng thảo, Mạ trận |
| 256 | 347 | Ext | **Triệu Thống** / Zhao Tong (趙統) | 209–250 | 63 | 70 | 67 | 52 | 69 | **321** | 75 | `5/11/4/4` | — | Thành Đô (43) | Lưu Bị (21) | 2 | Cung nỏ, Hỏa kế |
| 257 | 348 | Ext | **Triệu Quảng** / Zhao Guang (趙廣) | 210–263 | 68 | 73 | 65 | 53 | 69 | **328** | 75 | `5/9/4/4` | — | Hán Trung (38) | Lưu Bị (21) | 2 | Kỵ binh, Tu sửa |
| 258 | 349 | Ext | **Quan Sách** / Guan Suo (關索) | 194–240 | 78 | 85 | 68 | 57 | 70 | **358** | 75 | `11/12/4/5` | 2 (Lưu/Quan/Trương) | Thành Đô (43) | Lưu Bị (21) | 6 | Phóng hỏa, Bộ binh, Kỵ binh, Thủy chiến, Đồng thảo, Mạ trận |
| 259 | 350 | Ext | **Lưu Vĩnh** / Liu Yong (劉永) | 216–270 | 46 | 53 | 64 | 69 | 60 | **292** | 75 | `6/11/4/5` | 2 (Lưu/Quan/Trương) | Thành Đô (43) | Lưu Bị (21) | 3 | Tình báo, Chế tạo, Hỏa kế |
| 260 | 351 | Ext | **Lưu Thầm** / Liu Chen (劉諶) | 227–263 | 67 | 64 | 61 | 68 | 80 | **340** | 75 | `9/15/4/7` | 2 (Lưu/Quan/Trương) | Thành Đô (43) | Lưu Bị (21) | 3 | Điệp báo, Tu sửa, Mạ trận |
| 261 | 352 | Ext | **Gia Cát Chiêm** / Zhuge Zhan (諸葛瞻) | 227–263 | 74 | 60 | 72 | 60 | 80 | **346** | 75 | `5/14/4/5` | 7 (Gia Cát) | Thành Đô (43) | Lưu Bị (21) | 6 | Chế tạo, Xúi phản, Bộ binh, Hỏa kế, Tu sửa, Mạ trận |
| 262 | 353 | Ext | **Hoàng Hạo** / Huang Hao (黃皓) | 228–264 | 38 | 16 | 49 | 71 | 19 | **193** | 75 | `11/0/6/0` | — | Tương Dương (31) | Lưu Bị (21) | 4 | Tình báo, Lưu ngôn, Điệp báo, Hư báo |
| 263 | 354 | Ext | **Tiều Chu** / Qiao Zhou (譙周) | 193–270 | 23 | 21 | 76 | 63 | 64 | **247** | 66 | `0/9/6/2` | — | Thành Đô (43) | Lưu Bị (21) | 6 | Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Điệp báo, Tu sửa |
| 264 | 356 | Ext | **Khước Chính** / Xi Zheng (郤正) | 224–278 | 45 | 23 | 74 | 66 | 71 | **279** | 75 | `7/8/4/1` | — | Thành Đô (43) | Lưu Bị (21) | 5 | Ngoại giao, Tình báo, Nhân tài, Lưu ngôn, Tu sửa |
| 265 | 357 | Ext | **Tưởng Thư** / Jiang Shu (蔣舒) | 231–265 | 58 | 57 | 48 | 44 | 39 | **246** | 66 | `9/6/4/3` | — | Tương Dương (31) | Lưu Bị (21) | 2 | Phóng hỏa, Lăn đá |
| 266 | 358 | Ext | **Mã Mạc** / Ma Miao (馬邈) | 232–265 | 54 | 33 | 32 | 49 | 26 | **194** | 58 | `6/3/5/1` | — | Tương Dương (31) | Lưu Bị (21) | 2 | Lưu ngôn, Phóng hỏa |
| 267 | 359 | Ext | **Đổng Quyết** / Dong Jue (董厥) | 204–270 | 68 | 60 | 70 | 71 | 63 | **332** | 77 | `7/10/4/3` | — | Tương Dương (31) | Lưu Bị (21) | 5 | Ngoại giao, Tình báo, Chế tạo, Cung nỏ, Lăn đá |
| 268 | 360 | Ext | **Phàn Kiến** / Fan Jian (樊建) | 207–270 | 54 | 31 | 68 | 64 | 65 | **282** | 70 | `2/9/6/2` | — | Tương Dương (31) | Lưu Bị (21) | 4 | Tình báo, Nhân tài, Lưu ngôn, Điệp báo |
| 269 | 361 | Ext | **Diêm Vũ** / Yan Yu (Shu) (閻宇) | 230–265 | 60 | 57 | 20 | 46 | 36 | **219** | 55 | `10/2/2/2` | — | Tương Dương (31) | Lưu Bị (21) | 2 | Hỏa kế, Hư báo |
| 270 | 362 | Ext | **Mạnh Ưu** / Meng You (孟優) | 190–238 | 70 | 82 | 19 | 14 | 28 | **213** | 52 | `9/4/4/5` | — | Giang Châu (42) | — | 4 | Phóng hỏa, Kỵ binh, Hỏa kế, Mạ trận |
| 271 | 363 | Ext | **Chúc Dung** / Lady Zhu Rong (祝融) | 197–240 | 63 | 79 | 16 | 13 | 36 | **207** | 52 | `4/4/2/6` | — | Giang Châu (42) | — | 4 | Bộ binh, Kỵ binh, Hỏa kế, Mạ trận |
| 272 | 364 | Ext | **Ngột Đột Cốt** / Wutu Gu (兀突骨) | 186–225 | 71 | 84 | 13 | 9 | 24 | **201** | 40 | `6/5/0/7` | — | Giang Châu (42) | — | 3 | Bộ binh, Hỗn loạn, Mạ trận |
| 273 | 365 | Ext | **Mộc Lộc đại vương** / Mu Lu (木鹿) | 187–225 | 61 | 79 | 27 | 31 | 43 | **241** | 41 | `5/3/0/7` | — | Giang Châu (42) | — | 5 | Phóng hỏa, Bộ binh, Kỵ binh, Hỏa kế, Phong biến |
| 274 | 366 | Ext | **Đóa Tư đại vương** / Duo Si (朵思) | 175–225 | 77 | 85 | 31 | 35 | 42 | **270** | 48 | `8/4/0/5` | — | Giang Châu (42) | — | 3 | Kỵ binh, Hỏa kế, Mạ trận |
| 275 | 367 | Ext | **A Hội Nam** / Ahui Nan (阿會喃) | 188–225 | 60 | 79 | 26 | 33 | 19 | **217** | 56 | `1/10/3/5` | — | Giang Châu (42) | — | 3 | Bộ binh, Hỏa kế, Mạ trận |
| 276 | 368 | Ext | **Kim Hoàn Tam Kết** / Jinhuan Sanjie (金環三結) | 196–225 | 54 | 80 | 15 | 18 | 18 | **185** | 50 | `0/3/3/4` | — | Giang Châu (42) | — | 3 | Bộ binh, Hỏa kế, Tu sửa |
| 277 | 369 | Ext | **Đổng Trà Na** / Dongtu Na (董荼那) | 185–225 | 61 | 71 | 28 | 20 | 22 | **202** | 56 | `6/7/3/4` | — | Giang Châu (42) | — | 3 | Kỵ binh, Hỏa kế, Mạ trận |
| 278 | 370 | Ext | **Ung Khải** / Yong Kai (雍闓) | 169–225 | 55 | 74 | 42 | 30 | 51 | **252** | 60 | `14/5/4/4` | — | Giang Châu (42) | — | 4 | Phóng hỏa, Điệp báo, Hỏa kế, Lăn đá |
| 279 | 371 | Ext | **Cao Định** / Gao Ding (高定) | 173–227 | 62 | 67 | 24 | 22 | 41 | **216** | 50 | `6/7/3/4` | — | Giang Châu (42) | — | 3 | Kỵ binh, Lăn đá, Mạ trận |
| 280 | 374 | Ext | **Lữ Khải** / Lu Kai (Shu) (呂凱) | 174–225 | 30 | 43 | 67 | 75 | 70 | **285** | 70 | `6/10/4/3` | — | Giang Châu (42) | Lưu Chương (70) | 4 | Tình báo, Mua chuộc, Điệp báo, Lăn đá |
| 281 | 375 | Ext | **Trương Tùng** / Zhang Song (張松) | 170–212 | 32 | 35 | 85 | 92 | 77 | **321** | 70 | `13/9/4/3` | — | Thành Đô (43) | Lưu Chương (70) | 8 | Ngoại giao, Tình báo, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Đồng thảo |
| 282 | 377 | Ext | **Vương Lũy** / Wang Lei (王累) | 173–211 | 25 | 27 | 82 | 91 | 77 | **302** | 55 | `10/15/4/3` | — | Thành Đô (43) | Lưu Chương (70) | 6 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Đồng thảo |
| 283 | 379 | Ext | **Đặng Hiền** / Deng Xian (鄧賢) | 173–213 | 64 | 69 | 66 | 70 | 61 | **330** | 51 | `8/11/4/4` | — | Thành Đô (43) | Lưu Chương (70) | 3 | Nhân tài, Mua chuộc, Kỵ binh |
| 284 | 381 | Ext | **Ngô Lan** / Wu Lan (吳蘭) | 170–218 | 82 | 88 | 44 | 43 | 55 | **312** | 65 | `7/8/4/5` | — | Tử Đồng (41) | Lưu Chương (70) | 4 | Kỵ binh, Hỏa kế, Lăn đá, Đồng thảo |
| 285 | 382 | Ext | **Lôi Đồng** / Lei Tong (雷銅) | 172–218 | 78 | 86 | 45 | 32 | 54 | **295** | 68 | `6/8/3/4` | — | Tử Đồng (41) | Lưu Chương (70) | 5 | Phóng hỏa, Kỵ binh, Cung nỏ, Lăn đá, Mạ trận |
| 286 | 383 | Ext | **Dương Hoài** / Yang Huai (楊懷) | 167–212 | 63 | 76 | 45 | 31 | 58 | **273** | 53 | `7/9/3/5` | — | Tử Đồng (41) | Lưu Chương (70) | 2 | Điệp báo, Cung nỏ |
| 287 | 384 | Ext | **Cao Bái** / Gao Pei (高沛) | 170–212 | 56 | 57 | 44 | 41 | 50 | **248** | 82 | `7/8/3/4` | — | Tử Đồng (41) | Lưu Chương (70) | 2 | Chế tạo, Hỗn loạn |
| 288 | 385 | Ext | **Lưu Tuần** / Liu Xun (劉循) | 190–225 | 72 | 58 | 51 | 45 | 60 | **286** | 55 | `3/10/3/5` | — | Thành Đô (43) | Lưu Chương (70) | 5 | Tình báo, Kỵ binh, Hỏa kế, Lăn đá, Tu sửa |
| 289 | 388 | Ext | **Trác Ưng** / Zhuo Ying (卓膺) | 173–222 | 50 | 64 | 51 | 38 | 59 | **262** | 60 | `11/8/2/4` | — | Thành Đô (43) | Lưu Chương (70) | 2 | Hỗn loạn, Liên hoàn |
| 290 | 389 | Ext | **Trương Vệ** / Zhang Wei (張衛) | 165–215 | 62 | 71 | 35 | 31 | 65 | **264** | 8 | `9/10/3/4` | — | Hán Trung (38) | Trương Lỗ (73) | 3 | Kỵ binh, Hỏa kế, Mạ trận |
| 291 | 390 | Ext | **Diêm Phố** / Yan Pu (閻圃) | 163–225 | 33 | 32 | 80 | 77 | 55 | **277** | 5 | `9/9/5/3` | — | Hán Trung (38) | Trương Lỗ (73) | 8 | Tình báo, Nhân tài, Mua chuộc, Xúi phản, Điệp báo, Lăn đá, Tu sửa, Hư báo |
| 292 | 393 | Ext | **Dương Tùng** / Yang Song (楊松) | 167–215 | 32 | 45 | 57 | 39 | 37 | **210** | 12 | `5/2/3/3` | — | Hán Trung (38) | Trương Lỗ (73) | 4 | Tình báo, Chế tạo, Lưu ngôn, Hỏa kế |
| 293 | 395 | Ext | **Hàn Toại** / Han Sui (韓遂) | 172–215 | 71 | 69 | 63 | 66 | 75 | **344** | 70 | `2/7/5/3` | — | Tây Lương (1) | Mã Đằng (71) | 6 | Nhân tài, Lưu ngôn, Kỵ binh, Lăn đá, Đồng thảo, Hỗn loạn |
| 294 | 396 | Ext | **Mã Hưu** / Ma Xiu (馬休) | 178–211 | 48 | 56 | 48 | 36 | 51 | **239** | 70 | `6/9/2/4` | 5 (Mã) | Tây Lương (1) | Mã Đằng (71) | 2 | Kỵ binh, Hỏa kế |
| 295 | 397 | Ext | **Mã Thiết** / Ma Tie (馬鐵) | 180–211 | 58 | 63 | 36 | 29 | 54 | **240** | 70 | `5/10/2/3` | 5 (Mã) | Tây Lương (1) | Mã Đằng (71) | 2 | Kỵ binh, Mạ trận |
| 296 | 398 | Ext | **Thành Nghi** / Cheng Yi (成宜) | 175–211 | 57 | 61 | 36 | 30 | 49 | **233** | 70 | `7/8/3/5` | — | Tây Lương (1) | Mã Đằng (71) | 2 | Kỵ binh, Mạ trận |
| 297 | 399 | Ext | **Trình Ngân** / Cheng Yin (程銀) | 173–216 | 63 | 68 | 35 | 31 | 45 | **242** | 72 | `8/11/4/4` | — | Tây Lương (1) | Mã Đằng (71) | 2 | Bộ binh, Hỏa kế |
| 298 | 402 | Ext | **Lương Hưng** / Liang Xing (梁興) | 173–212 | 59 | 71 | 18 | 22 | 68 | **238** | 68 | `5/4/2/4` | — | Tây Lương (1) | Mã Đằng (71) | 2 | Mua chuộc, Đồng thảo |
| 299 | 403 | Ext | **Mã Ngoạn** / Ma Wan (馬玩) | 174–211 | 52 | 60 | 42 | 18 | 25 | **197** | 68 | `2/0/3/3` | — | Tây Lương (1) | Mã Đằng (71) | 3 | Kỵ binh, Hỏa kế, Tu sửa |
| 300 | 404 | Ext | **Dương Thu** / Yang Qiu (楊秋) | 174–225 | 58 | 66 | 17 | 12 | 34 | **187** | 68 | `0/2/4/2` | — | Tây Lương (1) | Mã Đằng (71) | 2 | Kỵ binh, Hỏa kế |
| 301 | 405 | Ext | **Trương Hoành** / Zhang Heng (張橫) | 178–211 | 56 | 71 | 31 | 27 | 29 | **214** | 68 | `5/7/4/3` | — | Tây Lương (1) | Mã Đằng (71) | 2 | Phóng hỏa, Điệp báo |
| 302 | 407 | Ext | **Triệt Lý Cát** / Che Liji (徹里吉) | 179–245 | 62 | 78 | 35 | 29 | 40 | **244** | 29 | `7/5/2/5` | — | Lạc Dương (15) | — | 3 | Kỵ binh, Cung nỏ, Mạ trận |
| 303 | 408 | Ext | **Nhã Đan** / Ya Dan (雅丹) | 193–245 | 59 | 78 | 36 | 43 | 20 | **236** | 22 | `7/4/3/4` | — | Lạc Dương (15) | — | 3 | Kỵ binh, Hỏa kế, Mạ trận |
| 304 | 409 | Ext | **Việt Cát** / Yue Ji (越吉) | 190–238 | 62 | 73 | 21 | 16 | 31 | **203** | 20 | `6/4/1/6` | — | Lạc Dương (15) | — | 2 | Bộ binh, Mạ trận |
| 305 | 410 | Ext | **Tào Báo** / Cao Bao (曹豹) | 145–196 | 17 | 67 | 15 | 16 | 13 | **128** | 84 | `2/1/3/5` | — | Từ Châu (18) | Đào Khiêm (80) | 2 | Bộ binh, Mạ trận |
| 306 | 412 | Ext | **Trách Dung** / Ze Rong (笮融) | 175–195 | 46 | 44 | 60 | 61 | 39 | **250** | 107 | `5/6/3/3` | — | Từ Châu (18) | Đào Khiêm (80) | 2 | Đồng thảo, Tu sửa |
| 307 | 413 | Ext | **Vũ An Quốc** / Wu Anguo (武安國) | 158–200 | 55 | 69 | 21 | 18 | 21 | **184** | 18 | `4/4/1/5` | — | Bắc Hải (12) | Khổng Dung (81) | 1 | Bộ binh |
| 308 | 415 | Ext | **Vương Tu** / Wang Xiu (王修) | 171–218 | 41 | 40 | 66 | 67 | 69 | **283** | 148 | `5/9/5/4` | — | Bắc Hải (12) | Khổng Dung (81) | 5 | Tình báo, Nhân tài, Điệp báo, Liên hoàn, Tu sửa |
| 309 | 420 | Ext | **Lưu Đại** / Liu Dai (劉岱) | 156–192 | 58 | 63 | 44 | 30 | 19 | **214** | 36 | `8/2/4/5` | — | Lạc Dương (15) | — | 3 | Lưu ngôn, Kỵ binh, Hỏa kế |
| 310 | 421 | Ext | **Khổng Trụ** / Kong Zhou (孔伷) | 151–190 | 55 | 67 | 68 | 41 | 47 | **278** | 39 | `9/9/4/3` | — | Tiêu Huyện (20) | — | 4 | Tình báo, Lăn đá, Liên hoàn, Tu sửa |
| 311 | 424 | Ext | **Lưu Do** / Liu Yao (劉繇) | 151–198 | 19 | 15 | 40 | 54 | 23 | **151** | 105 | `3/2/5/2` | — | Kiến Nghiệp (25) | — | 3 | Xúi phản, Lăn đá, Mạ trận |
| 312 | 425 | Ext | **Trương Anh** / Zhang Ying (張英) | 154–195 | 59 | 71 | 47 | 42 | 55 | **274** | 105 | `7/7/4/4` | — | Kiến Nghiệp (25) | Lưu Do (424) | 2 | Bộ binh, Hỗn loạn |
| 313 | 429 | Ext | **Nghiêm Bạch Hổ** / Yan Baihu (嚴白虎) | 150–200 | 71 | 76 | 51 | 47 | 56 | **301** | 40 | `12/8/4/4` | — | Ngô Quận (26) | — | 3 | Thủy chiến, Lăn đá, Mạ trận |
| 314 | 430 | Ext | **Nghiêm Dư** / Yan Yu (Yan) (嚴輿) | 152–196 | 45 | 72 | 47 | 48 | 45 | **257** | 40 | `8/7/3/3` | — | Ngô Quận (26) | Nghiêm Bạch Hổ (429) | 3 | Cung nỏ, Hỏa kế, Lăn đá |
| 315 | 431 | Ext | **Trình Phổ** / Cheng Pu (程普) | 154–215 | 85 | 68 | 82 | 72 | 86 | **393** | 123 | `11/12/6/5` | — | Kiến Nghiệp (25) | Tôn Kiên (41) | 7 | Tình báo, Lưu ngôn, Bộ binh, Thủy chiến, Đồng thảo, Liên hoàn, Tu sửa |
| 316 | 432 | Ext | **Hàn Đương** / Han Dang (韓當) | 156–227 | 71 | 69 | 65 | 48 | 60 | **313** | 130 | `10/11/5/2` | — | Kiến Nghiệp (25) | Tôn Kiên (41) | 6 | Phóng hỏa, Kỵ binh, Cung nỏ, Thủy chiến, Đồng thảo, Tu sửa |
| 317 | 433 | Ext | **Tổ Mậu** / Zu Mao (祖茂) | 155–191 | 60 | 70 | 62 | 58 | 83 | **333** | 127 | `7/14/5/5` | — | Kiến Nghiệp (25) | Tôn Kiên (41) | 5 | Điệp báo, Kỵ binh, Thủy chiến, Hỏa kế, Liên hoàn |
| 318 | 434 | Ext | **Chu Trị** / Zhu Zhi (朱治) | 155–224 | 42 | 57 | 47 | 33 | 48 | **227** | 121 | `9/9/5/3` | — | Ngô Quận (26) | Tôn Kiên (41) | 4 | Điệp báo, Bộ binh, Thủy chiến, Tu sửa |
| 319 | 435 | Ext | **Tôn Tĩnh** / Sun Jing (孫靜) | 155–205 | 62 | 61 | 62 | 59 | 63 | **307** | 125 | `0/9/5/0` | 3 (Tôn) | Ngô Quận (26) | Tôn Kiên (41) | 1 | Hỏa kế |
| 320 | 439 | Ext | **Tôn Dực** / Sun Yi (Wu) (孫翊) | 184–204 | 72 | 79 | 44 | 35 | 45 | **275** | 125 | `9/11/4/6` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 5 | Cung nỏ, Thủy chiến, Hỏa kế, Liên hoàn, Mạ trận |
| 321 | 440 | Ext | **Tôn Du** / Sun Yu (孫瑜) | 177–215 | 72 | 65 | 54 | 55 | 72 | **318** | 125 | `9/11/5/4` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Sách (42) | 9 | Tình báo, Lưu ngôn, Bộ binh, Thủy chiến, Hỏa kế, Hỗn loạn, Liên hoàn, Tu sửa, Mạ trận |
| 322 | 442 | Ext | **Tôn Hoàn** / Sun Huan (孫桓) | 186–223 | 75 | 71 | 60 | 52 | 73 | **331** | 127 | `9/10/4/4` | 3 (Tôn) | Giang Lăng (33) | Tôn Quyền (43) | 6 | Chế tạo, Cung nỏ, Thủy chiến, Đồng thảo, Liên hoàn, Hư báo |
| 323 | 443 | Ext | **Tôn Thiều** / Sun Shao (孫韶) | 184–241 | 72 | 72 | 33 | 22 | 70 | **269** | 124 | `8/7/4/5` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 2 | Thủy chiến, Hỗn loạn |
| 324 | 445 | Ext | **Trương Hoành** / Zhang Hong (張紘) | 150–212 | 27 | 19 | 87 | 96 | 84 | **313** | 122 | `11/12/7/7` | — | Kiến Nghiệp (25) | Tôn Sách (42) | 9 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Phóng hỏa, Hỗn loạn, Liên hoàn, Tu sửa |
| 325 | 446 | Ext | **Gia Cát Cẩn** / Zhuge Jin (諸葛瑾) | 174–241 | 56 | 47 | 89 | 90 | 94 | **376** | 122 | `10/14/4/3` | 7 (Gia Cát) | Kiến Nghiệp (25) | Tôn Quyền (43) | 8 | Ngoại giao, Tình báo, Nhân tài, Điệp báo, Thủy chiến, Hỏa kế, Liên hoàn, Tu sửa |
| 326 | 447 | Ext | **Cố Ung** / Gu Yong (顧雍) | 166–243 | 22 | 16 | 72 | 76 | 75 | **261** | 127 | `3/9/4/3` | — | Ngô Quận (26) | Tôn Quyền (43) | 6 | Tình báo, Nhân tài, Chế tạo, Xúi phản, Liên hoàn, Tu sửa |
| 327 | 448 | Ext | **Hám Trạch** / Kan Ze (闞澤) | 174–243 | 65 | 44 | 78 | 83 | 72 | **342** | 132 | `7/8/4/3` | — | Cối Kê (27) | Tôn Quyền (43) | 9 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Liên hoàn |
| 328 | 449 | Ext | **Bộ Chất** / Bu Zhi (步騭) | 180–247 | 25 | 20 | 84 | 71 | 72 | **272** | 120 | `9/10/3/4` | — | Sài Tang (28) | Tôn Quyền (43) | 8 | Ngoại giao, Nhân tài, Chế tạo, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Tu sửa |
| 329 | 451 | Ext | **Lục Tích** / Lu Ji (陸績) | 170–219 | 30 | 22 | 67 | 53 | 64 | **236** | 120 | `8/9/4/4` | — | Ngô Quận (26) | Tôn Quyền (43) | 3 | Nhân tài, Lưu ngôn, Thủy chiến |
| 330 | 452 | Ext | **Tiết Tông** / Xue Zong (薛綜) | 173–243 | 30 | 34 | 63 | 73 | 66 | **266** | 135 | `8/10/4/4` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 4 | Tình báo, Hỏa kế, Đồng thảo, Tu sửa |
| 331 | 453 | Ext | **Ngu Phiên** / Yu Fan (虞翻) | 164–233 | 30 | 44 | 77 | 81 | 74 | **306** | 131 | `9/11/5/1` | — | Cối Kê (27) | Vương Lãng (130) | 6 | Tình báo, Nhân tài, Xúi phản, Lưu ngôn, Điệp báo, Lăn đá |
| 332 | 454 | Ext | **Lạc Thống** / Luo Tong (駱統) | 193–228 | 31 | 42 | 66 | 73 | 28 | **240** | 130 | `1/8/3/0` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 3 | Ngoại giao, Tình báo, Hỏa kế |
| 333 | 455 | Ext | **Trương Ôn** / Zhang Wen (張溫) | 189–230 | 26 | 20 | 59 | 69 | 60 | **234** | 120 | `2/7/4/5` | — | Ngô Quận (26) | Tôn Quyền (43) | 4 | Ngoại giao, Chế tạo, Mua chuộc, Tu sửa |
| 334 | 456 | Ext | **Tưởng Khâm** / Jiang Qin (蔣欽) | 168–220 | 70 | 79 | 68 | 50 | 67 | **334** | 126 | `7/9/2/4` | — | Kiến Nghiệp (25) | Tôn Sách (42) | 5 | Lưu ngôn, Điệp báo, Cung nỏ, Thủy chiến, Hỏa kế |
| 335 | 457 | Ext | **Trần Vũ** / Chen Wu (陳武) | 165–215 | 56 | 71 | 56 | 49 | 39 | **271** | 120 | `6/6/4/5` | — | Lư Giang (24) | Tôn Sách (42) | 1 | Thủy chiến |
| 336 | 458 | Ext | **Đổng Tập** / Dong Xi (董襲) | 169–217 | 64 | 70 | 37 | 36 | 51 | **258** | 126 | `7/8/3/3` | — | Cối Kê (27) | Tôn Sách (42) | 3 | Phóng hỏa, Thủy chiến, Hỏa kế |
| 337 | 459 | Ext | **Lăng Thao** / Ling Cao (凌操) | 165–203 | 72 | 83 | 23 | 14 | 50 | **242** | 120 | `7/8/3/5` | — | Kiến Nghiệp (25) | Tôn Sách (42) | 3 | Thủy chiến, Hỏa kế, Mạ trận |
| 338 | 460 | Ext | **Lăng Thống** / Ling Tong (凌統) | 189–237 | 70 | 81 | 58 | 56 | 62 | **327** | 120 | `10/12/3/5` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 5 | Kỵ binh, Thủy chiến, Hỏa kế, Liên hoàn, Mạ trận |
| 339 | 461 | Ext | **Phan Chương** / Pan Zhang (潘璋) | 171–234 | 69 | 78 | 39 | 28 | 54 | **268** | 115 | `8/9/4/4` | — | Ngô Quận (26) | Tôn Quyền (43) | 3 | Phóng hỏa, Kỵ binh, Thủy chiến |
| 340 | 462 | Ext | **Từ Thịnh** / Xu Sheng (徐盛) | 177–228 | 83 | 80 | 83 | 70 | 78 | **394** | 122 | `9/10/5/4` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 14 | Tình báo, Mua chuộc, Xúi phản, Phóng hỏa, Điệp báo, Bộ binh, Cung nỏ, Thủy chiến, Hỏa kế, Đồng thảo, Hỗn loạn, Tu sửa, Mạ trận, Hư báo |
| 341 | 463 | Ext | **Chu Hoàn** / Zhu Huan (朱桓) | 178–238 | 81 | 83 | 77 | 67 | 81 | **389** | 120 | `12/12/4/5` | — | Lư Giang (24) | Tôn Quyền (43) | 10 | Ngoại giao, Mua chuộc, Xúi phản, Điệp báo, Kỵ binh, Thủy chiến, Hỏa kế, Đồng thảo, Liên hoàn, Mạ trận |
| 342 | 464 | Ext | **Chu Nhiên** / Zhu Ran (朱然) | 182–249 | 67 | 76 | 38 | 24 | 56 | **261** | 121 | `10/10/3/4` | — | Giang Lăng (33) | Tôn Quyền (43) | 3 | Thủy chiến, Hỏa kế, Liên hoàn |
| 343 | 465 | Ext | **Chu Dị** / Zhu Yi (朱異) | 208–257 | 47 | 50 | 39 | 44 | 31 | **211** | 126 | `4/6/3/3` | — | Lư Giang (24) | Tôn Quyền (43) | 2 | Thủy chiến, Tu sửa |
| 344 | 468 | Ext | **Toàn Tông** / Quan Cong (全琮) | 183–249 | 72 | 82 | 68 | 36 | 73 | **331** | 131 | `5/9/2/4` | — | Ngô Quận (26) | Tôn Quyền (43) | 4 | Kỵ binh, Thủy chiến, Liên hoàn, Tu sửa |
| 345 | 469 | Ext | **Lữ Phạm** / Lu Fan (呂範) | 169–228 | 26 | 30 | 71 | 76 | 74 | **277** | 118 | `6/7/3/4` | — | Kiến Nghiệp (25) | Tôn Sách (42) | 3 | Tình báo, Điệp báo, Đồng thảo |
| 346 | 471 | Ext | **Chu Phường** / Zhou Fang (周魴) | 176–240 | 50 | 58 | 72 | 79 | 60 | **319** | 120 | `9/11/4/4` | — | Sài Tang (28) | Tôn Quyền (43) | 8 | Ngoại giao, Nhân tài, Mua chuộc, Lưu ngôn, Thủy chiến, Đồng thảo, Hỗn loạn, Hư báo |
| 347 | 476 | Ext | **Gia Cát Khác** / Zhuge Ke (諸葛恪) | 203–253 | 68 | 50 | 91 | 83 | 76 | **368** | 122 | `13/10/5/4` | 7 (Gia Cát) | Kiến Nghiệp (25) | Tôn Quyền (43) | 11 | Ngoại giao, Tình báo, Mua chuộc, Xúi phản, Lưu ngôn, Điệp báo, Thủy chiến, Đồng thảo, Liên hoàn, Mạ trận, Hư báo |
| 348 | 477 | Ext | **Tôn Đăng** / Sun Deng (孫登) | 209–241 | 34 | 32 | 51 | 56 | 78 | **251** | 125 | `13/12/4/3` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 2 | Thủy chiến, Hỗn loạn |
| 349 | 478 | Ext | **Tôn Tuấn** / Sun Jun (孫峻) | 219–256 | 60 | 69 | 61 | 59 | 46 | **295** | 125 | `6/4/1/5` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 2 | Thủy chiến, Mạ trận |
| 350 | 479 | Ext | **Đằng Dận** / Teng Yin (滕胤) | 203–256 | 42 | 14 | 68 | 79 | 66 | **269** | 123 | `10/9/4/3` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 4 | Tình báo, Nhân tài, Lưu ngôn, Tu sửa |
| 351 | 482 | Ext | **Lục Khải** / Lu Kai (Wu) (陸凱) | 233–269 | 51 | 30 | 71 | 85 | 74 | **311** | 126 | `3/9/4/4` | — | Ngô Quận (26) | Tôn Quyền (43) | 5 | Tình báo, Chế tạo, Mua chuộc, Thủy chiến, Liên hoàn |
| 352 | 484 | Ext | **Đường Tư** / Tang Zi (唐咨) | 213–265 | 55 | 62 | 49 | 45 | 52 | **263** | 144 | `4/3/3/3` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 1 | Thủy chiến |
| 353 | 496 | Ext | **Kha Tỉ Năng** / Ke Bineng (軻比能) | 190–237 | 61 | 80 | 19 | 15 | 23 | **198** | 51 | `6/7/2/5` | — | Lạc Dương (15) | — | 3 | Kỵ binh, Hỏa kế, Mạ trận |
| 354 | 497 | Ext | **Đạp Đốn** / Ta Dun (蹋頓) | 162–207 | 57 | 69 | 37 | 34 | 42 | **239** | 96 | `6/6/2/3` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 2 | Bộ binh, Lăn đá |
| 355 | 499 | Ext | **Thạch Bao** / Shi Bao (石苞) | 225–273 | 70 | 59 | 56 | 60 | 63 | **308** | 28 | `10/11/4/4` | — | Thọ Xuân (23) | Tào Tháo (1) | 3 | Bộ binh, Thủy chiến, Hỗn loạn |
| 356 | 500 | Ext | **Chu Chỉ** / Zhou Zhi (周旨) | 236–285 | 59 | 81 | 49 | 31 | 49 | **269** | 20 | `9/6/3/7` | — | Hứa Xương (19) | Tào Tháo (1) | 5 | Phóng hỏa, Cung nỏ, Thủy chiến, Hỗn loạn, Liên hoàn |
| 357 | 501 | Ext | **Doãn Mặc** / Yin Mo (尹默) | 165–239 | 23 | 20 | 72 | 90 | 36 | **241** | 81 | `4/8/4/2` | — | Tử Đồng (41) | Lưu Chương (70) | 7 | Tình báo, Nhân tài, Xúi phản, Lưu ngôn, Đồng thảo, Liên hoàn, Tu sửa |
| 358 | 502 | Ext | **Vương Phủ** / Wang Fu (王甫) | 169–222 | 70 | 52 | 73 | 68 | 81 | **344** | 74 | `4/14/7/3` | — | Thành Đô (43) | Lưu Chương (70) | 7 | Ngoại giao, Nhân tài, Chế tạo, Mua chuộc, Phóng hỏa, Điệp báo, Hỏa kế |
| 359 | 503 | Ext | **Hàn Tung** / Han Song (韓嵩) | 154–216 | 28 | 37 | 70 | 86 | 55 | **276** | 40 | `10/7/4/5` | — | Tương Dương (31) | Lưu Biểu (69) | 6 | Ngoại giao, Chế tạo, Lưu ngôn, Điệp báo, Đồng thảo, Hỗn loạn |
| 360 | 504 | Ext | **Hàn Xiêm** / Han Xian (韓暹) | 159–197 | 52 | 56 | 40 | 29 | 47 | **224** | 10 | `5/2/2/3` | — | Lạc Dương (15) | — | 2 | Phóng hỏa, Hỏa kế |
| 361 | 505 | Ext | **Kiều Mạo** / Qiao Mao (喬瑁) | 150–191 | 50 | 61 | 58 | 38 | 35 | **242** | 120 | `9/6/4/3` | — | Bộc Dương (16) | — | 2 | Hỏa kế, Tu sửa |
| 362 | 506 | Ext | **Chu Hân** / Zhou Xin (周昕) | 159–196 | 55 | 73 | 40 | 29 | 34 | **231** | 33 | `4/5/3/5` | — | Cối Kê (27) | Vương Lãng (130) | 2 | Cung nỏ, Mạ trận |
| 363 | 507 | Ext | **Triệu Lũy** / Zhao Lei (趙累) | 167–219 | 51 | 56 | 70 | 64 | 74 | **315** | 77 | `7/10/4/4` | — | Tương Dương (31) | Lưu Bị (21) | 4 | Tình báo, Nhân tài, Chế tạo, Tu sửa |
| 364 | 508 | Ext | **Trần Hoành** / Chen Heng (陳橫) | 161–195 | 52 | 62 | 49 | 38 | 55 | **256** | 102 | `6/8/3/4` | — | Kiến Nghiệp (25) | Lưu Do (424) | 2 | Điệp báo, Hỏa kế |
| 365 | 509 | Ext | **Trần Kiểu** / Chen Jiao (陳矯) | 170–237 | 22 | 16 | 67 | 79 | 70 | **254** | 29 | `6/7/5/4` | — | Hứa Xương (19) | Tào Tháo (1) | 4 | Tình báo, Nhân tài, Xúi phản, Điệp báo |
| 366 | 510 | Ext | **Trần Chấn** / Chen Zhen (陳震) | 170–235 | 34 | 36 | 66 | 77 | 43 | **256** | 89 | `6/8/4/3` | — | Tương Dương (31) | Viên Thiệu (63) | 5 | Ngoại giao, Tình báo, Lưu ngôn, Điệp báo, Liên hoàn |
| 367 | 511 | Ext | **Phó Cán** / Fu Gan (傅幹) | 173–220 | 40 | 44 | 65 | 79 | 60 | **288** | 30 | `5/8/4/3` | — | Hứa Xương (19) | Tào Tháo (1) | 3 | Tình báo, Nhân tài, Tu sửa |
| 368 | 512 | Ext | **Dương Bưu** / Yang Biao (楊彪) | 142–225 | 41 | 57 | 62 | 71 | 72 | **303** | 8 | `3/12/4/1` | — | Trường An (14) | Đổng Trác (62) | 3 | Tình báo, Nhân tài, Chế tạo |
| 369 | 513 | Ext | **Lý Dị** / Li Yi (李異) | 165–222 | 66 | 81 | 24 | 18 | 32 | **221** | 128 | `14/9/4/5` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 4 | Kỵ binh, Lăn đá, Hỗn loạn, Mạ trận |
| 370 | 514 | Ext | **Lưu Yên** / Liu Yan (劉焉) | 137–194 | 36 | 42 | 72 | 82 | 84 | **316** | 55 | `5/12/4/3` | — | Thành Đô (43) | — | 2 | Nhân tài, Chế tạo |
| 371 | 515 | Ext | **Phí Thi** / Fei Shi (費詩) | 169–230 | 18 | 30 | 54 | 64 | 56 | **222** | 68 | `7/8/4/3` | — | Thành Đô (43) | Lưu Chương (70) | 4 | Tình báo, Mua chuộc, Lưu ngôn, Điệp báo |
| 372 | 516 | Ext | **Ngưu Kim** / Niu Jin (牛金) | 172–238 | 70 | 82 | 36 | 25 | 59 | **272** | 29 | `9/9/3/4` | — | Hứa Xương (19) | Tào Tháo (1) | 3 | Lăn đá, Đồng thảo, Mạ trận |
| 373 | 517 | Ext | **Đàm Hùng** / Tan Xiong (譚雄) | 170–222 | 66 | 80 | 22 | 20 | 26 | **214** | 127 | `3/4/3/4` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 3 | Cung nỏ, Hỏa kế, Hỗn loạn |
| 374 | 518 | Ext | **Trình Bỉnh** / Cheng Bing (程秉) | 172–226 | 21 | 17 | 68 | 69 | 78 | **253** | 118 | `7/10/4/3` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 5 | Ngoại giao, Nhân tài, Chế tạo, Mua chuộc, Điệp báo |
| 375 | 519 | Ext | **Đổng Hành** / Dong Heng (董衡) | 169–219 | 75 | 70 | 44 | 37 | 74 | **300** | 29 | `9/10/5/4` | — | Hứa Xương (19) | Tào Tháo (1) | 2 | Phóng hỏa, Lăn đá |
| 376 | 520 | Ext | **Lữ Nghệ** / Lu Yi (呂乂) | 172–251 | 71 | 78 | 70 | 52 | 56 | **327** | 69 | `6/10/3/4` | — | Thành Đô (43) | Lưu Chương (70) | 5 | Ngoại giao, Tình báo, Chế tạo, Xúi phản, Lăn đá |
| 377 | 521 | Ext | **Tả Hiền Vương** / King Zuoxian (左賢王) | 160–230 | 80 | 65 | 78 | 67 | 59 | **349** | 31 | `6/8/4/4` | — | Lạc Dương (15) | — | 8 | Ngoại giao, Tình báo, Mua chuộc, Bộ binh, Hỏa kế, Lăn đá, Hỗn loạn, Hư báo |
| 378 | 522 | Ext | **Phó Anh** / Fu Ying (傅嬰) | 177–230 | 74 | 68 | 58 | 44 | 63 | **307** | 126 | `8/9/3/4` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 4 | Điệp báo, Thủy chiến, Lăn đá, Đồng thảo |
| 379 | 523 | Ext | **Bàng Hi** / Pang Xi (龐羲) | 174–221 | 31 | 29 | 60 | 73 | 68 | **261** | 67 | `6/10/4/3` | — | Thành Đô (43) | Lưu Chương (70) | 3 | Tình báo, Nhân tài, Lăn đá |
| 380 | 524 | Ext | **Lữ Uy Hoàng** / Lu Weihuang (呂威璜) | 176–200 | 55 | 66 | 51 | 40 | 44 | **256** | 94 | `7/8/2/4` | — | Nghiệp Thành (10) | Viên Thiệu (63) | 2 | Bộ binh, Mạ trận |
| 381 | 525 | Ext | **Tạ Tinh** / Xie Jing (謝旌) | 178–222 | 71 | 73 | 24 | 27 | 30 | **225** | 130 | `1/5/4/5` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 2 | Lăn đá, Đồng thảo |
| 382 | 526 | Ext | **Hồ Ban** / Hu Ban (胡班) | 179–225 | 61 | 64 | 63 | 50 | 61 | **299** | 60 | `6/11/4/5` | — | Hứa Xương (19) | Tào Tháo (1) | 2 | Nhân tài, Tu sửa |
| 383 | 527 | Ext | **Quách Du Chi** / Guo Youzhi (郭攸之) | 180–234 | 40 | 32 | 74 | 85 | 70 | **301** | 80 | `7/10/4/3` | — | Tương Dương (31) | Lưu Bị (21) | 4 | Nhân tài, Chế tạo, Lưu ngôn, Tu sửa |
| 384 | 528 | Ext | **Tôn Lãng** / Sun Lang (孫朗) | 187–230 | 44 | 55 | 54 | 61 | 54 | **268** | 125 | `9/11/5/4` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 4 | Tình báo, Chế tạo, Thủy chiến, Tu sửa |
| 385 | 529 | Ext | **Tôn Khuông** / Sun Kuang (孫匡) | 186–210 | 57 | 45 | 57 | 66 | 51 | **276** | 125 | `8/10/4/3` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 1 | Hỏa kế |
| 386 | 530 | Ext | **Tào Hùng** / Cao Xiong (曹熊) | 195–220 | 52 | 64 | 59 | 66 | 47 | **288** | 25 | `5/10/5/2` | 1 (Tào/Hạ Hầu) | Hứa Xương (19) | Tào Tháo (1) | 2 | Tình báo, Chế tạo |
| 387 | 531 | Ext | **Đỗ Quỳnh** / Du Qiong (杜瓊) | 194–250 | 21 | 19 | 67 | 51 | 48 | **206** | 74 | `9/8/4/3` | — | Thành Đô (43) | Lưu Chương (70) | 2 | Hỏa kế, Lăn đá |
| 388 | 532 | Ext | **Trương Thiệu** / Zhang Shao (張紹) | 195–270 | 64 | 46 | 72 | 66 | 64 | **312** | 75 | `2/10/6/2` | 2 (Lưu/Quan/Trương) | Thành Đô (43) | Lưu Bị (21) | 5 | Ngoại giao, Tình báo, Chế tạo, Điệp báo, Lăn đá |
| 389 | 533 | Ext | **Ngô Chất** / Wu Zhi (吳質) | 197–230 | 37 | 34 | 63 | 78 | 63 | **275** | 29 | `1/9/4/2` | — | Hứa Xương (19) | Tào Tháo (1) | 7 | Ngoại giao, Tình báo, Mua chuộc, Lưu ngôn, Đồng thảo, Liên hoàn, Hư báo |
| 390 | 534 | Ext | **Giả Phạm** / Jia Fan (賈範) | 197–237 | 60 | 68 | 64 | 45 | 79 | **316** | 7 | `6/9/5/4` | — | Hứa Xương (19) | Tào Tháo (1) | 3 | Phóng hỏa, Đồng thảo, Hỗn loạn |
| 391 | 535 | Ext | **Ti Diễn** / Bei Yan (卑衍) | 196–238 | 72 | 71 | 56 | 50 | 65 | **314** | 12 | `6/6/2/5` | — | Tương Bình (5) | Công Tôn Độ (79) | 2 | Lăn đá, Liên hoàn |
| 392 | 536 | Ext | **Quách Dịch** / Guo Yi (郭奕) | 201–235 | 36 | 28 | 69 | 83 | 47 | **263** | 25 | `9/7/4/4` | — | Hứa Xương (19) | Tào Tháo (1) | 6 | Tình báo, Lưu ngôn, Phóng hỏa, Đồng thảo, Hỗn loạn, Liên hoàn |
| 393 | 537 | Ext | **Luân Trực** / Lun Zhi (倫直) | 197–237 | 41 | 57 | 66 | 60 | 64 | **288** | 15 | `3/12/3/4` | — | Tương Bình (5) | Tào Tháo (1) | 4 | Nhân tài, Chế tạo, Lưu ngôn, Phóng hỏa |
| 394 | 538 | Ext | **Mã Tuân** / Ma Zun (馬遵) | 196–240 | 48 | 67 | 62 | 57 | 67 | **301** | 22 | `9/11/4/3` | — | Hứa Xương (19) | Tào Tháo (1) | 2 | Điệp báo, Hỗn loạn |
| 395 | 539 | Ext | **Vu Thuyên** / Yu Quan (于詮) | 199–258 | 60 | 56 | 44 | 52 | 61 | **273** | 121 | `6/9/3/4` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 2 | Phóng hỏa, Thủy chiến |
| 396 | 540 | Ext | **Trình Vũ** / Cheng Wu (程武) | 201–240 | 58 | 44 | 80 | 66 | 71 | **319** | 22 | `10/12/5/2` | — | Hứa Xương (19) | Tào Tháo (1) | 5 | Tình báo, Lưu ngôn, Hỏa kế, Đồng thảo, Hư báo |
| 397 | 541 | Ext | **Dương Tộ** / Yang Zuo (楊祚) | 197–238 | 72 | 63 | 45 | 39 | 40 | **259** | 9 | `4/6/2/2` | — | Hứa Xương (19) | Tào Tháo (1) | 2 | Hỏa kế, Đồng thảo |
| 398 | 542 | Ext | **Mê Đương đại vương** / Mi Dang (迷當大王) | 202–260 | 62 | 79 | 34 | 19 | 41 | **235** | 63 | `7/6/0/3` | — | Lạc Dương (15) | — | 3 | Kỵ binh, Hỗn loạn, Mạ trận |
| 399 | 543 | Ext | **Trương Hưu** / Zhang Xiu (Wu) (張休) | 205–245 | 45 | 32 | 71 | 81 | 74 | **303** | 122 | `8/10/4/4` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 7 | Ngoại giao, Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Hỗn loạn, Tu sửa |
| 400 | 544 | Ext | **Hề Nê** / Xi Ni (奚泥) | 186–225 | 61 | 79 | 26 | 10 | 16 | **192** | 40 | `6/5/1/5` | — | Giang Châu (42) | — | 2 | Bộ binh, Mạ trận |
| 401 | 545 | Ext | **Dương Phong** / Yang Feng (楊鋒) | 175–230 | 62 | 67 | 23 | 21 | 27 | **200** | 9 | `3/1/0/3` | — | Giang Châu (42) | — | 3 | Tình báo, Bộ binh, Hỏa kế |
| 402 | 546 | Ext | **Thổ An** / Tu An (土安) | 184–225 | 57 | 72 | 14 | 19 | 17 | **179** | 40 | `5/1/1/4` | — | Giang Châu (42) | — | 1 | Bộ binh |
| 403 | 547 | Ext | **Mang Nha Trường** / Mangya Chang (忙牙長) | 190–225 | 61 | 69 | 14 | 20 | 18 | **182** | 49 | `6/2/2/5` | — | Giang Châu (42) | — | 1 | Bộ binh |
| 404 | 548 | Ext | **Đới Lai động chủ** / Dailai (帶來洞主) | 199–240 | 52 | 69 | 13 | 11 | 14 | **159** | 51 | `4/1/3/4` | — | Giang Châu (42) | — | 1 | Bộ binh |
| 405 | 549 | Ext | **Vương Chân** / Wang Zhen (王真) | 207–256 | 49 | 69 | 50 | 47 | 51 | **266** | 27 | `8/4/1/6` | — | Hứa Xương (19) | Tào Tháo (1) | 5 | Mua chuộc, Lưu ngôn, Phóng hỏa, Hỏa kế, Tu sửa |
| 406 | 550 | Ext | **Châu Thái** / Zhou Tai (Wei) (州泰) | 207–261 | 58 | 69 | 61 | 49 | 58 | **295** | 21 | `7/4/4/4` | — | Hứa Xương (19) | Tào Tháo (1) | 1 | Hỏa kế |
| 407 | 551 | Ext | **Lưu Lược** / Liu Lue (留略) | 210–256 | 59 | 67 | 61 | 42 | 55 | **284** | 121 | `8/9/4/4` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 1 | Thủy chiến |
| 408 | 552 | Ext | **Lý Bằng** / Li Peng (李鵬) | 209–256 | 46 | 70 | 39 | 41 | 47 | **243** | 23 | `5/5/2/4` | — | Hứa Xương (19) | Tào Tháo (1) | 3 | Phóng hỏa, Hỏa kế, Đồng thảo |
| 409 | 553 | Ext | **Nga Hà Thiêu Qua** / Ehe Shaoge (俄何燒戈) | 208–255 | 61 | 72 | 17 | 11 | 15 | **176** | 62 | `6/6/0/5` | — | Lạc Dương (15) | — | 2 | Bộ binh, Mạ trận |
| 410 | 554 | Ext | **Doãn Đại Mục** / Yin Damu (尹大目) | 211–260 | 50 | 61 | 72 | 65 | 40 | **288** | 33 | `6/7/5/2` | — | Hứa Xương (19) | Tào Tháo (1) | 5 | Ngoại giao, Mua chuộc, Phóng hỏa, Đồng thảo, Tu sửa |
| 411 | 555 | Ext | **Toàn Đoan** / Quan Duan (全端) | 212–265 | 66 | 79 | 65 | 36 | 63 | **309** | 144 | `3/5/5/2` | — | Ngô Quận (26) | Tôn Quyền (43) | 2 | Thủy chiến, Liên hoàn |
| 412 | 556 | Ext | **Trương Tiết** / Zhang Jie (張節) | 212–265 | 49 | 42 | 41 | 62 | 71 | **265** | 25 | `0/13/6/5` | — | Hứa Xương (19) | Tào Tháo (1) | 3 | Nhân tài, Lưu ngôn, Điệp báo |
| 413 | 557 | Ext | **Từ Chất** / Xu Zhi (徐質) | 212–254 | 66 | 71 | 40 | 48 | 60 | **285** | 23 | `5/3/2/5` | — | Hoằng Nông (13) | Tào Tháo (1) | 4 | Bộ binh, Hỏa kế, Tu sửa, Mạ trận |
| 414 | 558 | Ext | **Toàn Dịch** / Quan Yi (Duan) (全懌) | 214–265 | 69 | 77 | 66 | 40 | 63 | **315** | 143 | `8/8/4/3` | — | Ngô Quận (26) | Tôn Quyền (43) | 3 | Thủy chiến, Hỏa kế, Hỗn loạn |
| 415 | 559 | Ext | **Lưu Lý** / Liu Li (劉理) | 217–244 | 43 | 48 | 61 | 67 | 68 | **287** | 75 | `3/11/4/3` | 2 (Lưu/Quan/Trương) | Tương Dương (31) | Lưu Bị (21) | 2 | Tình báo, Chế tạo |
| 416 | 560 | Ext | **Vương Kỳ** / Wang Qi (王頎) | 217–270 | 70 | 61 | 45 | 30 | 45 | **251** | 20 | `6/6/4/5` | — | Hứa Xương (19) | Tào Tháo (1) | 2 | Kỵ binh, Mạ trận |
| 417 | 561 | Ext | **Tào Hi** / Cao Xi (曹羲) | 217–249 | 53 | 67 | 48 | 41 | 60 | **269** | 27 | `11/9/5/4` | 1 (Tào/Hạ Hầu) | Hứa Xương (19) | Tào Tháo (1) | 1 | Hỏa kế |
| 418 | 562 | Ext | **Tào Vũ** / Cao Yu (曹宇) | 219–278 | 62 | 69 | 67 | 71 | 75 | **344** | 25 | `1/13/6/0` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 2 | Tình báo, Nhân tài |
| 419 | 563 | Ext | **Ngô Cương** / Wu Gang (吳綱) | 216–265 | 50 | 33 | 60 | 69 | 78 | **290** | 4 | `3/3/5/0` | — | Hứa Xương (19) | Tào Tháo (1) | 5 | Ngoại giao, Nhân tài, Lưu ngôn, Điệp báo, Tu sửa |
| 420 | 564 | Ext | **Tào Huấn** / Cao Xun (曹訓) | 219–249 | 75 | 69 | 56 | 52 | 69 | **321** | 27 | `10/11/5/4` | 1 (Tào/Hạ Hầu) | Hứa Xương (19) | Tào Tháo (1) | 2 | Hỏa kế, Lăn đá |
| 421 | 565 | Ext | **Khiên Hoằng** / Qian Hong (牽弘) | 218–271 | 71 | 67 | 52 | 53 | 68 | **311** | 26 | `6/8/4/4` | — | Hứa Xương (19) | Tào Tháo (1) | 3 | Điệp báo, Bộ binh, Đồng thảo |
| 422 | 566 | Ext | **Đảng Quân** / Dang Jun (党均) | 222–265 | 51 | 49 | 60 | 41 | 44 | **245** | 30 | `4/0/2/3` | — | Hứa Xương (19) | Tào Tháo (1) | 3 | Tình báo, Lưu ngôn, Tu sửa |
| 423 | 567 | Ext | **Tào Phương** / Cao Fang (曹芳) | 232–274 | 45 | 53 | 47 | 55 | 55 | **255** | 25 | `14/8/4/3` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 2 | Hỏa kế, Mạ trận |
| 424 | 568 | Ext | **Tôn Lâm** / Sun Chen (孫綝) | 221–258 | 63 | 74 | 23 | 25 | 29 | **214** | 126 | `12/5/0/5` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 3 | Hỏa kế, Đồng thảo, Hỗn loạn |
| 425 | 569 | Ext | **Tôn Hòa** / Sun He (孫和) | 224–253 | 37 | 36 | 48 | 51 | 77 | **249** | 125 | `14/12/5/2` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 2 | Thủy chiến, Đồng thảo |
| 426 | 570 | Ext | **Trương Bố** / Zhang Bu (張布) | 225–264 | 67 | 72 | 54 | 50 | 56 | **299** | 123 | `8/10/5/4` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 2 | Phóng hỏa, Điệp báo |
| 427 | 571 | Ext | **Bùi Tú** / Pei Xiu (裴秀) | 225–271 | 41 | 68 | 63 | 67 | 60 | **299** | 36 | `9/7/3/4` | — | Hứa Xương (19) | Tào Tháo (1) | 4 | Mua chuộc, Phóng hỏa, Hỏa kế, Lăn đá |
| 428 | 572 | Ext | **Vạn Úc** / Wan Yu (萬彧) | 225–272 | 53 | 47 | 60 | 60 | 61 | **281** | 131 | `9/10/5/5` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 5 | Nhân tài, Xúi phản, Lưu ngôn, Thủy chiến, Hư báo |
| 429 | 573 | Ext | **Quan Di** / Guan Yi (關彝) | 226–264 | 51 | 63 | 60 | 36 | 60 | **270** | 75 | `2/9/3/3` | 2 (Lưu/Quan/Trương) | Tương Dương (31) | Lưu Bị (21) | 2 | Kỵ binh, Hỏa kế |
| 430 | 574 | Ext | **Gia Cát Tự** / Zhuge Xu (諸葛緒) | 230–280 | 49 | 57 | 29 | 33 | 40 | **208** | 26 | `4/6/1/4` | 7 (Gia Cát) | Hứa Xương (19) | Tào Tháo (1) | 2 | Bộ binh, Mạ trận |
| 431 | 575 | Ext | **Toàn Y** / Quan Yi (Wei) (全禕) | 230–265 | 67 | 76 | 61 | 37 | 61 | **302** | 141 | `2/6/5/2` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 3 | Thủy chiến, Hỏa kế, Hỗn loạn |
| 432 | 576 | Ext | **Bộc Dương Hưng** / Puyang Xing (濮陽興) | 231–264 | 63 | 57 | 71 | 83 | 65 | **339** | 126 | `7/12/5/6` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 8 | Tình báo, Nhân tài, Chế tạo, Lưu ngôn, Thủy chiến, Hỏa kế, Hỗn loạn, Hư báo |
| 433 | 577 | Ext | **Tôn Ký** / Sun Ji (孫冀) | 233–280 | 70 | 63 | 70 | 52 | 69 | **324** | 128 | `10/8/1/3` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 5 | Tình báo, Chế tạo, Lưu ngôn, Thủy chiến, Liên hoàn |
| 434 | 578 | Ext | **Trương Hoa** / Zhang Hua (張華) | 231–300 | 51 | 24 | 76 | 71 | 67 | **289** | 25 | `5/10/6/3` | — | Hứa Xương (19) | Tào Tháo (1) | 5 | Tình báo, Mua chuộc, Phóng hỏa, Điệp báo, Tu sửa |
| 435 | 579 | Ext | **Trương Đễ** / Zhang Ti (張悌) | 236–280 | 77 | 47 | 71 | 76 | 74 | **345** | 126 | `11/14/5/5` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 6 | Tình báo, Chế tạo, Điệp báo, Bộ binh, Hỏa kế, Liên hoàn |
| 436 | 580 | Ext | **Hoa Hạch** / Hua He (華覈) | 233–278 | 52 | 21 | 79 | 52 | 71 | **275** | 120 | `1/10/7/1` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 6 | Ngoại giao, Mua chuộc, Phóng hỏa, Điệp báo, Hỏa kế, Đồng thảo |
| 437 | 581 | Ext | **Tôn Lượng** / Sun Liang (孫亮) | 243–260 | 29 | 27 | 80 | 64 | 88 | **288** | 125 | `12/12/5/2` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 4 | Tình báo, Nhân tài, Thủy chiến, Liên hoàn |
| 438 | 582 | Ext | **Ngô Ngạn** / Wu Yan (吾彥) | 235–290 | 66 | 62 | 45 | 27 | 68 | **268** | 126 | `8/13/6/5` | — | Giang Lăng (33) | Tôn Quyền (43) | 5 | Điệp báo, Cung nỏ, Thủy chiến, Lăn đá, Tu sửa |
| 439 | 583 | Ext | **Tào Mao** / Cao Mao (曹髦) | 241–260 | 43 | 63 | 35 | 30 | 39 | **210** | 25 | `14/6/4/3` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 1 | Hỗn loạn |
| 440 | 584 | Ext | **Tôn Tú** / Sun Xiu (Jin) (孫秀) | 235–301 | 67 | 72 | 41 | 60 | 61 | **301** | 136 | `10/9/1/6` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 5 | Phóng hỏa, Cung nỏ, Thủy chiến, Lăn đá, Đồng thảo |
| 441 | 585 | Ext | **Tôn Hưu** / Sun Xiu (Emperor) (孫休) | 235–264 | 50 | 38 | 69 | 64 | 66 | **287** | 124 | `13/11/2/2` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 4 | Tình báo, Nhân tài, Xúi phản, Thủy chiến |
| 442 | 586 | Ext | **Tôn Dị** / Sun Yi (Shao) (孫異) | 236–280 | 78 | 65 | 58 | 47 | 70 | **318** | 122 | `9/9/3/4` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 3 | Bộ binh, Thủy chiến, Liên hoàn |
| 443 | 587 | Ext | **Dương Tế** / Yang Ji (楊濟) | 240–291 | 61 | 57 | 60 | 63 | 60 | **301** | 20 | `9/10/4/3` | — | Hứa Xương (19) | Tào Tháo (1) | 5 | Tình báo, Điệp báo, Thủy chiến, Hỏa kế, Đồng thảo |
| 444 | 588 | Ext | **Tư Mã Du** / Sima You (司馬攸) | 238–283 | 73 | 55 | 79 | 70 | 71 | **348** | 26 | `3/9/6/2` | 4 (Tư Mã) | Hứa Xương (19) | Tào Tháo (1) | 5 | Tình báo, Nhân tài, Đồng thảo, Liên hoàn, Tu sửa |
| 445 | 589 | Ext | **Vương Nhung** / Wang Rong (王戎) | 239–305 | 69 | 43 | 81 | 62 | 63 | **318** | 40 | `2/8/5/3` | — | Hứa Xương (19) | Tào Tháo (1) | 6 | Ngoại giao, Chế tạo, Mua chuộc, Xúi phản, Bộ binh, Hư báo |
| 446 | 590 | Ext | **Thẩm Oánh** / Shen Ying (沈瑩) | 243–280 | 58 | 76 | 51 | 38 | 59 | **282** | 135 | `8/11/4/5` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 2 | Thủy chiến, Tu sửa |
| 447 | 591 | Ext | **Tào Hoán** / Cao Huan (曹奐) | 245–302 | 40 | 28 | 38 | 39 | 60 | **205** | 25 | `13/6/4/2` | 1 (Tào/Hạ Hầu) | Lạc Dương (15) | Tào Tháo (1) | 1 | Chế tạo |
| 448 | 592 | Ext | **Đào Tuấn** / Tao Jun (陶濬) | 241–290 | 67 | 61 | 50 | 32 | 42 | **252** | 120 | `8/8/4/5` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 5 | Chế tạo, Phóng hỏa, Thủy chiến, Hỏa kế, Hỗn loạn |
| 449 | 593 | Ext | **Tôn Hạo** / Sun Hao (孫皓) | 242–284 | 67 | 75 | 64 | 25 | 47 | **278** | 125 | `14/7/0/5` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 3 | Thủy chiến, Liên hoàn, Mạ trận |
| 450 | 594 | Ext | **Gia Cát Tịnh** / Zhuge Jing (諸葛靚) | 246–290 | 61 | 71 | 68 | 49 | 67 | **316** | 145 | `5/2/6/2` | 7 (Gia Cát) | Kiến Nghiệp (25) | Tôn Quyền (43) | 6 | Xúi phản, Phóng hỏa, Cung nỏ, Thủy chiến, Hỏa kế, Lăn đá |
| 451 | 595 | Ext | **Gia Cát Thượng** / Zhuge Shang (諸葛尚) | 245–263 | 60 | 77 | 71 | 50 | 61 | **319** | 75 | `12/13/1/6` | 7 (Gia Cát) | Thành Đô (43) | Lưu Bị (21) | 5 | Chế tạo, Mua chuộc, Kỵ binh, Đồng thảo, Mạ trận |
| 452 | 596 | Ext | **Tôn Hâm** / Sun Xin (孫歆) | 247–290 | 50 | 68 | 41 | 33 | 47 | **239** | 115 | `8/9/2/5` | 3 (Tôn) | Kiến Nghiệp (25) | Tôn Quyền (43) | 1 | Thủy chiến |
| 453 | 597 | Ext | **Sầm Hôn** / Cen Hun (岑昏) | 249–280 | 40 | 19 | 48 | 72 | 19 | **198** | 125 | `13/0/6/0` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 3 | Tình báo, Lưu ngôn, Hư báo |
| 454 | 598 | Ext | **Trương Tượng** / Zhang Xiang (張象) | 248–290 | 53 | 57 | 26 | 48 | 40 | **224** | 145 | `5/1/1/3` | — | Kiến Nghiệp (25) | Tôn Quyền (43) | 3 | Thủy chiến, Hỗn loạn, Tu sửa |
| 455 | 599 | Ext | **Mã Trung** / Ma Zhong (Wu) (馬忠) | 171–222 | 54 | 58 | 51 | 44 | 47 | **254** | 130 | `11/4/3/3` | — | Ngô Quận (26) | Tôn Quyền (43) | 3 | Cung nỏ, Hỏa kế, Lăn đá |

## 3. Tứ Đại Ngoại Tộc & 24 Tướng Ngoại Tộc (`SAN004s` pp. 102, 179, 192, 220)

### 3.1. Bảng 4 Ngoại Tộc & Phạm Vi Hoạt Động `[SAN004s p.192]` `[SAN004 p.112]`

| Ngoại tộc | Thời kỳ hoạt động | Tướng thủ lĩnh | Các thành mục tiêu (ID) | Luật đặc thù |
|---|---|---|---|---|
| **Ô Hoàn** (烏丸 / Wuhuan) | **189 – 207** *(ngừng sau 207)* | 3 tướng (Tả Hiền Vương, Đạp Đốn, Kha Tỉ Năng) | Tương Bình (5), Bắc Bình (6), Đại Huyện (7), Tấn Dương (8), Nam Bì (9), Bình Nguyên (11) | Không bao giờ chiếm thành, không thể tiêu diệt tận gốc |
| **Khương** (羌 / Qiang) | **189 trở đi** | 5 tướng (Triệt Lý Cát, Nhã Đan, Mê Đương, Việt Cát, Nga Hà Thiêu Qua) | Trường An (14), An Định (2), Thiên Thủy (3), Tây Lương (1), Hạ Biện (4), Hán Trung (38), Hoằng Nông (13) | Kỵ binh mạnh; tặng lễ (`進物`) giảm thù địch rồi mới mời đánh (`要請`) |
| **Sơn Việt** (山越 / Shanyue) | **189 trở đi** | **0 tướng có tên** *(chỉ dùng tướng vô danh)* | Quế Dương (37), Ngô Quận (26), Cối Kê (27), Lư Giang (24), Sài Tang (28), Kiến Nghiệp (25), Trường Sa (34), Thọ Xuân (23), Giang Hạ (32) | Không thể bắt tướng có tên từ Sơn Việt `[SAN004s p.102]` |
| **Nam Man** (南蛮 / Nanman) | **208 trở đi** | 16 tướng (Mạnh Hoạch, Đóa Tư, Sa Ma Kha, Mộc Lộc, Chúc Dung, Ngột Đột Cốt...) | Vũ Lăng (35), Linh Lăng (36), Thành Đô (43), Vĩnh An (40), Giang Châu (42), Tử Đồng (41), Giang Lăng (33) | Nghênh chiến đánh bại có **~20% tỉ lệ bắt sống** tướng thủ lĩnh; bỏ mặc bị cướp 1/2 vàng & lương `[SAN004s p.102, 179]` |

### 3.2. Toàn Bộ 24 Tướng Ngoại Tộc Xếp Hạng Theo Tổng Chỉ Số (`#1..#24`) `[SAN004s p.220]`

| Hạng | ID | Ngoại tộc | Tên Việt / Anh / Hán | Sinh–Mất | Thống | Võ | Trí | Chính | Mị | Tổng | Kỹ năng |
|---:|---:|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 8001 | Ô Hoàn (烏丸) | **Tả Hiền Vương** / King Zuoxian (左賢王) | 160–230 | 80 | 65 | 78 | 67 | 59 | **349** | Kỵ binh, Cung nỏ, Ngoại giao, Hỏa kế |
| 2 | 8002 | Nam Man (南蛮) | **Mạnh Hoạch** / Meng Huo (孟獲) | 187–250 | 81 | 90 | 42 | 24 | 57 | **294** | Bộ binh, Kỵ binh, Mạ trận |
| 3 | 8003 | Nam Man (南蛮) | **Đóa Tư Đại Vương** / King Duosi (朵思大王) | 175–225 | 77 | 85 | 31 | 35 | 42 | **270** | Bộ binh, Lăn đá |
| 4 | 8004 | Nam Man (南蛮) | **Sa Ma Kha** / Shamoke (沙摩柯) | 167–222 | 70 | 91 | 23 | 17 | 43 | **244** | Bộ binh, Cung nỏ, Lăn đá |
| 5 | 8005 | Khương (羌) | **Triệt Lý Cát** / Cheli Ji (徹里吉) | 179–245 | 62 | 78 | 35 | 29 | 40 | **244** | Kỵ binh, Cung nỏ |
| 6 | 8006 | Nam Man (南蛮) | **Mộc Lộc Đại Vương** / King Mulu (木鹿大王) | 187–225 | 61 | 79 | 27 | 31 | 43 | **241** | Bộ binh, Phong biến, Hỏa kế |
| 7 | 8007 | Ô Hoàn (烏丸) | **Đạp Đốn** / Tadun (蹋頓) | 162–207 | 57 | 69 | 37 | 34 | 42 | **239** | Kỵ binh, Cung nỏ |
| 8 | 8008 | Khương (羌) | **Nhã Đan** / Yadan (雅丹) | 193–245 | 59 | 78 | 36 | 43 | 20 | **236** | Kỵ binh, Hỗn loạn |
| 9 | 8009 | Khương (羌) | **Mê Đương Đại Vương** / King Midang (迷當大王) | 202–260 | 62 | 79 | 34 | 19 | 41 | **235** | Kỵ binh, Lăn đá |
| 10 | 8010 | Nam Man (南蛮) | **A Hội Nam** / Ahuinan (阿會喃) | 188–225 | 60 | 79 | 26 | 33 | 19 | **217** | Bộ binh |
| 11 | 8011 | Nam Man (南蛮) | **Cao Định** / Gao Ding (高定) | 173–227 | 62 | 67 | 24 | 22 | 41 | **216** | Bộ binh, Cung nỏ |
| 12 | 8012 | Nam Man (南蛮) | **Mạnh Ưu** / Meng You (孟優) | 190–238 | 70 | 82 | 19 | 14 | 28 | **213** | Bộ binh, Mạ trận |
| 13 | 8013 | Nam Man (南蛮) | **Chúc Dung Phu Nhân** / Lady Zhurong (祝融夫人) | 197–240 | 63 | 79 | 16 | 13 | 36 | **207** | Kỵ binh, Cung nỏ, Hỏa kế |
| 14 | 8014 | Khương (羌) | **Việt Cát** / Yueji (越吉) | 190–238 | 62 | 73 | 21 | 16 | 31 | **203** | Kỵ binh |
| 15 | 8015 | Nam Man (南蛮) | **Đổng Trà Na** / Dongtuna (董荼那) | 185–225 | 61 | 71 | 28 | 20 | 22 | **202** | Bộ binh |
| 16 | 8016 | Nam Man (南蛮) | **Ngột Đột Cốt** / Wutugu (兀突骨) | 186–225 | 71 | 84 | 13 | 9 | 24 | **201** | Bộ binh, Đồng thảo |
| 17 | 8017 | Nam Man (南蛮) | **Dương Phong** / Yang Feng (楊鋒) | 175–230 | 62 | 67 | 23 | 21 | 27 | **200** | Bộ binh |
| 18 | 8018 | Ô Hoàn (烏丸) | **Kha Tỉ Năng** / Kebineng (軻比能) | 190–237 | 61 | 80 | 19 | 15 | 23 | **198** | Kỵ binh |
| 19 | 8019 | Nam Man (南蛮) | **Hề Nê** / Xini (奚泥) | 186–225 | 61 | 79 | 26 | 10 | 16 | **192** | Bộ binh |
| 20 | 8020 | Nam Man (南蛮) | **Kim Hoàn Tam Kết** / Jinhuansanjie (金環三結) | 196–225 | 54 | 80 | 15 | 18 | 18 | **185** | Bộ binh |
| 21 | 8021 | Nam Man (南蛮) | **Mang Nha Trường** / Mangyachang (忙牙長) | 190–225 | 61 | 69 | 14 | 20 | 18 | **182** | Bộ binh |
| 22 | 8022 | Nam Man (南蛮) | **Thổ An** / Tu'an (土安) | 184–225 | 57 | 72 | 14 | 19 | 17 | **179** | Bộ binh |
| 23 | 8023 | Khương (羌) | **Nga Hà Thiêu Qua** / Eheshaoge (俄何燒戈) | 208–255 | 61 | 72 | 17 | 11 | 15 | **176** | Kỵ binh |
| 24 | 8024 | Nam Man (南蛮) | **Đới Lai Động Chủ** / Dailai Dongzhu (帶來洞主) | 199–240 | 52 | 69 | 13 | 11 | 14 | **159** | Bộ binh |

## 4. Tám Người Lữ Khách (`旅人 / Travelers`) `[SAN004s pp.214–216]` `[SAN004 p.111]`

8 vị ẩn sĩ/kỳ nhân di chuyển ngẫu nhiên giữa các thành mỗi tháng. Dùng lệnh **Bái Phỏng (`訪問 / Visit`)** tối đa **1 lần/tháng** khi họ ở thành ta `[SAN004s p.185]`.
- **Điều kiện nhận sách quý:** Bắt buộc **Quân chủ đích thân bái phỏng** `[SAN004s p.216]`.
- **Lời tiên tri ẩn (Coded warnings `[SAN004 p.111]`):** Lữ khách còn giúp vạch trần **bảo vật giả**, cảnh báo **nội gián (`埋伏`) / tướng bị mua chuộc (`作敵`)**, khen ngợi tướng tài, hoặc ám chỉ một nhân vật sắp qua đời (lời nhắc chọn người kế vị / lời chào bất thường). Ngoài ra bái phỏng cũng có thể cho tình báo thành địch tương đương 1 tháng Do thám.

| # | Tên Việt / Anh | Hán tự | Vai trò | Tác dụng chính khi Bái Phỏng (`訪問`) |
|---:|---|---|---|---|
| 1 | **Tư Mã Huy (Thủy Kính tiên sinh) / Sima Hui** | 司馬徽 | Danh sĩ ẩn cư | Dạy 1 kỹ năng ngẫu nhiên (tỉ lệ **~10%** mỗi lần thăm `[SAN004s p.190]` `[ROM/Data]`), soi đồ giả & nội gián. |
| 2 | **Hứa Thiệu (Tử Tương) / Xu Shao** | 許劭 | Nhà bình phẩm nhân vật | Dạy 1 kỹ năng ngẫu nhiên (tỉ lệ **~10%** mỗi lần thăm `[SAN004s p.190]` `[ROM/Data]`), soi đồ giả & đánh giá tướng. |
| 3 | **Hoa Đà / Hua Tuo** | 華佗 | Thần y | Chữa bệnh/thương tích cho tướng, dập dịch bệnh, và tặng **Thanh Nang Thư (`青嚢書`)** nếu Quân chủ đích thân thăm `[SAN004s p.214–216]`. |
| 4 | **Vu Cát / Gan Ji (Yu Ji)** | 于吉 | Đạo sĩ | Chữa bệnh/thương tích cho tướng và tặng **Thái Bình Thanh Lĩnh Đạo (`太平清領道`)** nếu Quân chủ đích thân thăm `[SAN004s p.214–216]`. |
| 5 | **Tả Từ / Zuo Ci** | 左慈 | Kỳ nhân phương sĩ | Tặng **Độn Giáp Thiên Thư (`遁甲天書`)** (Trí +2, dạy Thiên Biến) nếu Quân chủ đích thân thăm `[SAN004s p.214–216]`. |
| 6 | **Quản Lộ / Guan Lu** | 管輅 | Thần toán chiêm tinh | Kéo dài tuổi thọ (giảm nguy cơ chết già) cho Quân chủ/tướng và đưa lời tiên tri `[SAN004s p.215]`. |
| 7 | **Phổ Tịnh / Pu Jing** | 普淨 | Cao tăng | Kéo dài tuổi thọ, giải hạn và xuất hiện trong kết thúc đặc biệt `[SAN004s p.215]`. |
| 8 | **Mã Quân / Ma Jun** | 馬鈞 | Kỳ tài công nghệ | Tăng chỉ số **Kỹ thuật (`技術`)** của thành được thăm (ước lượng +25 trong bản remaster) `[SAN004s p.215]`. |

## 5. Toàn Bộ 24 Bảo Vật Chính Thức + Ngọc Tỷ Giả (`宝物`) `[SAN004s pp.216–219]`

- **Quy tắc cộng dồn:** Trong cùng một loại/chỉ số, **chỉ tính duy nhất món có giá trị cao nhất** `[US-Manual]` `[SAN004s p.216]`.
- **Định giá ngoại giao (`SAN004s pp.74–75`):** Ngọc Tỷ & 2 sách thuốc = **9.000 vàng**; các bảo vật khác = **Điểm tăng trung thành × 300 vàng**.
- **Bảo vật giả (`偽物 / Fake Items` `[SAN004s p.15, 75, 191]` `[ROM/Data]`):** Có thể tìm thấy qua lệnh Tìm kiếm (`捜索`). Đồ giả **không tăng chỉ số hay kỹ năng**, nhưng khi ban thưởng vẫn tăng trung thành như đồ thật, khi tịch thu vẫn trừ trung thành, và khi đem tặng ngoại giao vẫn tính nguyên giá vàng (kể cả Ngọc Tỷ giả = 9.000 vàng!). Chỉ **Ngọc Tỷ thật** mới kích hoạt được sự kiện Xưng Đế.

| # | Loại | Tên Việt / Anh | Hán tự | Hiệu ứng chính thức (`SAN004s`) | Trung thành khi ban | Giá trị ngoại giao | Chủ sở hữu lịch sử ưu tiên |
|---:|---|---|---|---|---:|---:|---|
| 1 | Vũ khí | **Ỷ Thiên Kiếm** / Sword of Trust | 倚天剣 | Võ lực +10 | +15 | 4,500 vàng | 曹操 → 曹丕 → 曹叡 |
| 2 | Vũ khí | **Thanh Công Kiếm** / Luminous Sword | 青釭剣 | Võ lực +9 | +14 | 4,200 vàng | 夏侯恩 → 趙雲 |
| 3 | Vũ khí | **Thất Tinh Kiếm** / Sword of Seven Stars | 七星剣 | Võ lực +8 | +13 | 3,900 vàng | 董卓 → 王允 |
| 4 | Vũ khí | **Phương Thiên Họa Kích** / Lunar Spear | 方天画戟 | Võ lực +7 | +10 | 3,000 vàng | 呂布 |
| 5 | Vũ khí | **Thanh Long Yển Nguyệt Đao** / Black Dragon | 青龍偃月刀 | Võ lực +6 | +8 | 2,400 vàng | 關羽 → 潘璋 → 關興 |
| 6 | Vũ khí | **Trượng Bát Xà Mâu** / Cobra | 丈八蛇矛 | Võ lực +5 | +7 | 2,100 vàng | 張飛 → 張苞 |
| 7 | Vũ khí | **Đại Phủ** / Giant Axe | 大斧 | Võ lực +4 | +7 | 2,100 vàng | 徐晃 |
| 8 | Vũ khí | **Song Thiết Kích** / Spear of the Eclipse | 双鉄戟 | Võ lực +4 | +7 | 2,100 vàng | 典韋 |
| 9 | Vũ khí | **Cổ Đĩnh Đao** / Ancestral Sword | 古錠刀 | Võ lực +3 | +7 | 2,100 vàng | 孫堅 → 孫策 → 孫權 |
| 10 | Vũ khí | **Thiết Tích Xà Mâu** / Serpent Spear | 鉄脊蛇矛 | Võ lực +3 | +7 | 2,100 vàng | 程普 |
| 11 | Vũ khí | **Tam Tiêm Lưỡng Nhận Đao** / Spear of Evil | 三尖両刃刀 | Võ lực +3 | +7 | 2,100 vàng | 紀靈 |
| 12 | Vũ khí | **Thiết Tật Lê Cốt Đóa** / Spear of Mortal Thorns | 鉄蒺藜骨朶 | Võ lực +3 | +7 | 2,100 vàng | 沙摩柯 |
| 13 | Vũ khí | **Lưu Tinh Chùy** / Shooting Star | 流星鎚 | Võ lực +3 | +7 | 2,100 vàng | 王雙 |
| 14 | Vũ khí | **Song Kiếm Thư Hùng** / Sword of Fate | 雌雄一対剣 | Võ lực +2 | +9 | 2,700 vàng | 劉備 |
| 15 | Sách | **Tôn Tử Binh Pháp** / War Manual of Sun Tzu | 孫子兵法 | Trí lực +5, Chính trị +8 | +10 | 3,000 vàng | *(Tìm kiếm / Lữ khách tặng)* |
| 16 | Sách | **Mạnh Đức Tân Thư** / New Treatise of Meng De | 孟徳新書 | Trí lực +3, Chính trị +5 | +8 | 2,400 vàng | 曹操 → 曹丕 → 曹叡 |
| 17 | Sách | **Thái Bình Yếu Thuật** / Way of Peace | 太平要術 | Trí lực +2, dạy **Phong biến (`風変`)** | +15 | 4,500 vàng | *(Tìm kiếm / Lữ khách tặng)* |
| 18 | Sách | **Độn Giáp Thiên Thư** / Book of Magic | 遁甲天書 | Trí lực +2, dạy **Thiên biến (`天変`)** | +15 | 4,500 vàng | *(Tìm kiếm / Lữ khách tặng)* |
| 19 | Sách | **Thái Bình Thanh Lĩnh Đạo** / Secret Books of Healing | 太平清領道 | Chữa bệnh/thương cho tướng tại thành Quân chủ trong 1 tháng *(chỉ Quân chủ dùng)* | *(Chỉ Quân chủ)* | 9.000 vàng | *(Tìm kiếm / Lữ khách tặng)* |
| 20 | Sách | **Thanh Nang Thư** / Medical Book of Hua Tuo | 青嚢書 | Chữa bệnh/thương cho tướng tại thành Quân chủ trong 1 tháng *(chỉ Quân chủ dùng)* | *(Chỉ Quân chủ)* | 9.000 vàng | *(Tìm kiếm / Lữ khách tặng)* |
| 21 | Chiến mã | **Xích Thố Mã** / Red Hare | 赤兎馬 | Đảm bảo rút lui an toàn khỏi trận chiến & đơn đấu | +15 | 4,500 vàng | 呂布 → 關羽 |
| 22 | Chiến mã | **Đích Lư Mã** / Stallion of Fierce Winds | 的盧 | Đảm bảo rút lui an toàn khỏi trận chiến & đơn đấu | +10 | 3,000 vàng | 劉備 |
| 23 | Chiến mã | **Trảo Hoàng Phi Điện** / Grey Lightning | 爪黄飛電 | Đảm bảo rút lui an toàn khỏi trận chiến & đơn đấu | +10 | 3,000 vàng | 曹操 → 曹丕 |
| 24 | Ngọc Tỷ | **Ngọc Tỷ Truyền Quốc** / Hereditary Seal | 玉璽 | Đặt **Thống soái = 100, Mị lực = 100**; điều kiện Xưng Đế *(chỉ Quân chủ dùng)* | *(Chỉ Quân chủ)* | 9.000 vàng | 袁術 → 曹操 → 曹丕 → 曹叡 |
| 25 | **Đồ giả** | **Ngọc Tỷ Giả** / Counterfeit Jade Seal | 偽玉璽 | `+0` chỉ số, **không thể Xưng Đế**; vẫn tăng trung thành khi ban & định giá ngoại giao như thật `[SAN004s p.15, 75]` | Như đồ thật | **9.000 vàng** | *(Tìm kiếm `捜索`)* |

## 6. Sáu Phẩm Hàm Triều Đình (`身分`) & 15 Tước Hiệu Tướng Quân (`命名`) `[US-Manual]` `[SAN004s]`

### 6.1. Sáu Phẩm Hàm Chính Thức (`身分`)

| # | Phẩm hàm (Việt / Anh / Nhật) | Điều kiện bổ nhiệm | Bổng lộc tháng 1 | Quyền hạn & Luật đặc thù |
|---:|---|---|---:|---|
| 1 | **Quân Chủ** (Ruler · 君主) | 1 người / thế lực | — | Được dùng **mọi lệnh đòi kỹ năng** dù bản thân không có kỹ năng đó; tự động làm Tổng đại tướng khi xuất chinh; chết không có người nối ngôi = Game Over `[US-Manual]` |
| 2 | **Thái Thú** (Governor · 太守) | Không yêu cầu chỉ số (1 người/thuộc địa) | 30 vàng | Cai quản thành thuộc địa (có thể Ủy thác `委任`); Mị lực cao tăng thuế; tự động làm Tổng đại tướng nếu xuất chinh `[US-Manual]` `[SAN004s]` |
| 3 | **Quân Sư** (Advisor · 軍師) | **Trí lực > 90** và **Chính trị > 80** `[US-Manual]` | 30 vàng | Đưa lời khuyên (`助言`), cho phép phe thủ **đặt bẫy (2–5 hố + 7 bó rơm)** & phe công **dò bẫy** trong dã chiến `[US-Manual]` `[SAN004s p.61]` |
| 4 | **Thị Trung** (Civil Officer · 侍中) | **Chính trị > 85** `[US-Manual]` *(YoungPhoenix: ~80)* | 25 vàng | Cố vấn nội chính ở thành thuộc địa; có thể có Thủ tịch Quân sư / Thủ tịch Thị trung nếu nhiều người cùng thành `[US-Manual]` |
| 5 | **Tướng Quân** (Marshal · 将軍) | **Thống soái + Võ lực ≥ 150** `[US-Manual]` | 25 vàng | Được phong 1 trong 15 Tước hiệu (`命名`); **hồi 10 thể lực/ngày** trong trận (tướng thường chỉ hồi 5) `[SAN004s p.186]` |
| 6 | **Tướng Thường** (Ordinary Officer · 一般) | Mặc định (gộp quan văn/võ của ROTK III) | 15 vàng | Bổ nhiệm lên chức tăng trung thành mạnh hơn thưởng 100 vàng; giáng chức (`処分`) hoặc tịch thu bảo vật trừ trung thành `[SAN004s p.66]` |

### 6.2. Mười Lăm Tước Hiệu Tướng Quân Hán–Ngụy (`命名 / General Titles`) `[Windows/PC/WPK]` `[ROM/Data]`

| # | Hán tự | Tiếng Việt | Tiếng Anh |
|---:|---|---|---|
| 1 | 驃騎將軍 | **Phiêu Kỵ Tướng Quân** | General of Agile Cavalry |
| 2 | 車騎將軍 | **Xa Kỵ Tướng Quân** | General of Chariots and Cavalry |
| 3 | 衛將軍 | **Vệ Tướng Quân** | General of the Guards |
| 4 | 征東將軍 | **Chinh Đông Tướng Quân** | General Who Conquers the East |
| 5 | 征西將軍 | **Chinh Tây Tướng Quân** | General Who Conquers the West |
| 6 | 征南將軍 | **Chinh Nam Tướng Quân** | General Who Conquers the South |
| 7 | 征北將軍 | **Chinh Bắc Tướng Quân** | General Who Conquers the North |
| 8 | 鎮東將軍 | **Trấn Đông Tướng Quân** | General Who Guards the East |
| 9 | 鎮西將軍 | **Trấn Tây Tướng Quân** | General Who Guards the West |
| 10 | 鎮南將軍 | **Trấn Nam Tướng Quân** | General Who Guards the South |
| 11 | 鎮北將軍 | **Trấn Bắc Tướng Quân** | General Who Guards the North |
| 12 | 前將軍 | **Tiền Tướng Quân** | General of the Vanguard |
| 13 | 後將軍 | **Hậu Tướng Quân** | General of the Rear |
| 14 | 左將軍 | **Tả Tướng Quân** | General of the Left |
| 15 | 右將軍 | **Hữu Tướng Quân** | General of the Right |
