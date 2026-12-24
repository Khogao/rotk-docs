# 00 · KOEI *Romance of the Three Kingdoms IV: Wall of Fire* (三國志IV) — Master Bible (1994–1995)

> [!IMPORTANT] **Mục tiêu & Quy ước nhãn nguồn (Zero-Omission Encyclopedia)**
> Tài liệu này tổng hợp **100% luật chơi, công thức, thông số, vòng lặp, giao diện, âm thanh và khác biệt đa nền tảng** của *三國志IV* (*Romance of the Three Kingdoms IV: Wall of Fire*, KOEI 1994–1995), không lược bỏ bất kỳ chi tiết nào.
> - **Nhãn nguồn bắt buộc:**
>   - `[Windows/PC/WPK]`: Bản PC-98 / DOS / Windows 95 & sổ tay *with Power-Up Kit* (`San4WPK.pdf`, Steam).
>   - `[SNES/SFC]`: Bản Super Famicom (JP, 9/12/1994) & Super Nintendo (US, 7/1995), tài liệu Nintendo Wii Virtual Console (`vc_sg4`).
>   - `[PS1/Saturn]`: Bản Sega Saturn (28/4/1995) & PlayStation (29/9/1995), sổ tay US Saturn & tư liệu PS1.
>   - `[SAN004s]`: Sách hướng dẫn chính thức bản Console *《三國志IV 超級攻略集》* (tháng 5/1995, KOEI giám sát).
>   - `[SAN004]`: Sách hướng dẫn chính thức bản PC *《三國志IV 攻略集》* (tháng 12/1994, KOEI giám sát).
>   - `[US-Manual]`: Sổ tay chính thức bản Mỹ (SNES USA / Saturn USA).
>   - `[ROM/Data]`: Dữ liệu giải mã trực tiếp từ băng ROM/RAM SNES (`darkmoon2321`, `eirik020189`, `GreenWithEnvy`), `hima.json`, `AudioManager.swift`.
> - **Tài liệu liên kết trong bộ Obsidian:**
>   - [[01_43_Thanh_Tri_Va_45_Chien_Truong]] — Toàn bộ 43 thành × 6 kịch bản, 15 quy tắc thành trì, 78 tuyến đường, 45 bản đồ dã chiến (`G1..G16`, `H1..H29`), 7 cửa ải, 3 thủy chiến.
>   - [[02_Toan_Bo_455_Nhan_Vat_Bao_Vat_Ngoai_Toc]] — Toàn bộ 455 tướng lịch sử (`76 Core + 379 Extended`), 24 tướng ngoại tộc, 8 lữ khách, 24 bảo vật + Ngọc Tỷ giả, 6 phẩm hàm, 15 tước hiệu Tướng quân.
>   - [[ROTK4_KOEI_Master_Knowledge.canvas]] — Sơ đồ tri thức Obsidian Canvas v1.0 phủ 8 miền luật.

---

## 1. Lịch Sử Phát Hành & Ma Trận So Sánh Nền Tảng (Windows/PC vs SNES/SFC vs PS1/Saturn)

### 1.1. Mốc phát hành chính thức
- **PC-9801 (Bản gốc):** 13/02/1994 (Nhật) `[Windows/PC/WPK]`.
- **FM Towns:** 02/06/1994 (Nhật) `[Windows/PC/WPK]`.
- **Super Famicom (SFC):** 09/12/1994 (Nhật, băng 24 Mbit = 3.145.728 bytes, 2 bản Rev 0 & Rev 1, board `SHVC-1J5M-20`, SRAM 256 kbit, không chip phụ) `[SNES/SFC]` `[ROM/Data]`.
- **3DO:** 24–26/03/1995 (Nhật) `[PS1/Saturn]`.
- **Sega Saturn:** 28/04/1995 (Nhật) / cuối 1995 (Bắc Mỹ) `[PS1/Saturn]`.
- **Super 32X:** 28/07/1995 (Nhật, Sega phát triển — có bí mật buff đơn đấu cho Tào Báo) `[PS1/Saturn]`.
- **SNES (Bắc Mỹ — *Wall of Fire*):** Tháng 07/1995 (`SNS-AS4E-USA`) `[SNES/SFC]` `[US-Manual]`.
- **PlayStation (PS1):** 29/09/1995 (Nhật) / Tháng 03/1996 (Bắc Mỹ) `[PS1/Saturn]`.
- **MS-DOS / Windows 3.1 (US):** Tháng 11–12/1995 (bản US PC cuối cùng đến tận ROTK XI) `[Windows/PC/WPK]`.
- **PS1 / Saturn *with Power-Up Kit*:** 11/09/1997 (Nhật) `[PS1/Saturn]`.
- **Windows 95 *with Power-Up Kit* (Digicube):** 28/11/2001 (Nhật) `[Windows/PC/WPK]`.
- **GBA (*Sangokushi*):** 30/11/2001 (dựa trên nền IV) `[SNES/SFC]`.
- **Wii VC / Wii U VC / Steam PUK / Nintendo Switch Online SFC:** 20/02/2007 · 24/07/2013 · 22/03/2017 · 28/03/2025 `[Windows/PC/WPK]` `[SNES/SFC]`.

### 1.2. Ma Trận So Sánh Windows/PC/WPK vs SNES/SFC vs PS1/Saturn

| Hạng mục | Windows / PC / WPK `[Windows/PC/WPK]` | SNES / Super Famicom `[SNES/SFC]` | PlayStation / Sega Saturn `[PS1/Saturn]` |
|---|---|---|---|
| **Điều khiển** | Thuần chuột (mouse-first); chuột phải hiện danh sách thành với ký hiệu `○` (chưa làm), `△` (đang làm), `×` (xong hết); không auto-save `[Windows/PC/WPK]` | Tay cầm SNES (D-pad, A chọn, B hủy/hết lượt, X đổi thuộc địa/đội, Y trợ giúp lệnh, L/R lật trang, START sắp xếp, SELECT tùy chọn); không hỗ trợ SNES Mouse `[US-Manual]` `[SNES/SFC]` | Tay cầm (Saturn: C chọn, B hủy, X lấy lại thành ủy thác, Y trợ giúp, Z đổi thành/đội, L/R lật trang); PS1 **không hỗ trợ PlayStation Mouse** `[PS1/Saturn]` |
| **Bản đồ chiến lược** | Bản đồ phẳng cuộn được + Mini-map cố định bên phải + 4 lớp phủ (`ARMY / PEOPLE / OFFICER / OFF`) với mã màu Đỏ/Cam/Xanh `[Windows/PC/WPK]` | **Bản đồ nghiêng phối cảnh Mode 7** (ý tưởng riêng của đội đồ họa SFC), đổi màu 4 mùa (tuyết từ tháng 10); bản đồ tổng thể bằng da rách `[SNES/SFC]` `[SAN004s p.225]` | Giống phong cách console SFC/32X; Saturn/PS1 có thêm video live-action khi xuất quân, chiêu mộ, ngoại giao `[PS1/Saturn]` |
| **Hàng lệnh & Bảng thành** | 6 lệnh chung (`INFO, RULER, GAME, REST, HOME, VSSL`) + 7 nhóm lệnh thành (`ARMY, STAFF, FRGN, CITY, MRKT, PLOT, ADVICE`); 5 tab thành (`VIEW/CITY/ARMY/INCOME/OFFICER` · `城/内/軍/財/将`) `[Windows/PC/WPK]` | **SFC-JP:** 10 nút cùng lúc (`軍事 人事 内政 商人 計略 外交 君主 情報 助言 地図`), 3 trang thành. **SNES-US:** 5 nút cuộn ngang, 4 trang thành (`Stats / Personnel / Possessions / Budget`) `[SNES/SFC]` `[US-Manual]` | Thanh lệnh dưới đáy tương tự SNES; PS1 thêm mục **Bách khoa tướng (`三國英雄列伝`)** và **Nghe nhạc (Soundware)** ở menu chính `[PS1/Saturn]` |
| **Lưới 24 kỹ năng** | **4 cột × 6 hàng** (đọc trái→phải, trên→dưới); dùng tên `Confuse`, `Snoop`, `Bolt` `[Windows/PC/WPK]` | **SFC-JP:** **6 cột × 4 hàng** ngay trên thẻ tướng (tím = có). **SNES-US:** trang riêng **3 cột × 8 hàng** có dấu tích `✓`; dùng tên `Chaos`, `Snoop`, `Bolt` `[SNES/SFC]` | **PS1-EN:** **6 cột × 4 hàng**; dùng tên `Study` (=Snoop), `Chaos`, `Thunder` (=Bolt), `Mind` (=Intelligence). **Saturn-US:** **3 cột × 8 hàng** có dấu tích `[PS1/Saturn]` |
| **Ô lưu (Save Slots)** | **10 ô lưu**, không auto-save `[Windows/PC/WPK]` | **1 ô lưu** trên băng (`256 kbit SRAM`) `[US-Manual]` `[ROM/Data]` | Saturn: 1 ô bộ nhớ máy + 9 ô trên Backup Cartridge `[PS1/Saturn]` |
| **Kịch bản & PUK** | 6 kịch bản gốc; **Power-Up Kit** thêm 3 kịch bản (6/189, 5/190, 1/225 chơi Ngoại tộc), Trình sửa tướng/thành, Duel Mode, Sound Mode, quân chủ Thủy Hử/Nobunaga `[Windows/PC/WPK]` | Chỉ có **6 kịch bản gốc** (189–235), không có PUK `[SNES/SFC]` | Bản 1995 gốc có 6 kịch bản; bản *with PUK* (1997 JP) gộp thêm nội dung PUK `[PS1/Saturn]` |
| **Giao diện Trận đánh** | Thanh trên luôn hiện tổng quân/lương/vàng 2 bên; ô đi vòng tròn đỏ; 3 cỡ icon đội theo quân số (`0–10k / 10k–20k / 20k–30k`) `[Windows/PC/WPK]` | Ô **16×16 px xếp so le nửa ô (mỗi ô giáp 6 ô)**; thanh trên chỉ hiện ngày/địa điểm/thời tiết/gió + thanh cuộn ngang cam; ô đi tô hồng cá hồi; tổng quân mở ở dải riêng `[SNES/SFC]` | Tương tự console; PS1 có các đoạn phim cắt cảnh FMV live-action chèn vào cửa sổ lệnh `[PS1/Saturn]` |
| **Thanh máu Đơn đấu** | **1 thanh chung** chia đôi (Xanh từ trái, Đỏ từ phải) `[Windows/PC/WPK]` | **2 thanh thể lực riêng biệt** (1 Đỏ, 1 Xanh), mỗi thanh tự tụt `[SNES/SFC]` | 2 thanh thể lực; **PS1 có tiếng hét chiến trận** (`でやぁぁぁぁっ！`, mọi tướng dùng chung 1 giọng) `[PS1/Saturn]` |
| **Ngưỡng thể lực mưu trận** | Bản gốc: **80**; bản Windows/PUK hạ xuống **60** `[Windows/PC/WPK]` | **> 80 thể lực** cho Lăn đá, Thiên biến, Phong biến, Lạc lôi `[US-Manual]` `[SAN004s]` | 80 thể lực `[PS1/Saturn]` |
| **Độ bền cổng Lạc Dương** | Bảng PC Hàn Quốc: **150** `[Windows/PC/WPK]` | Sách KOEI Console: **130** (`Hổ Lao 200 + Lạc Dương 130 = 330`) `[SAN004s p.116]` | 130 `[SAN004s]` |
| **Công nghệ Âm thanh & Giọng nói** | PC-98: chip FM `YM2608` (24 bài đủ giai điệu); DOS: AdLib OPL; Win95: CD giao hưởng (ghép medley, SFX WAV); FM Towns: CD giao hưởng `[Windows/PC/WPK]` | Chip lấy mẫu SPC700 (driver `DBOOT 1.0.0`), giai điệu trận ngắn gọn hơn PC-98; **0 giọng nói / 0 tiếng hét đơn đấu**; chỉ chọn Stereo/Mono `[SNES/SFC]` `[ROM/Data]` | Saturn: nhạc trình tự chip âm thanh (bản PUK dùng video cho Opening/Điêu Thuyền/Ending); PS1: nhạc trình tự trong game + track CD synth trên đĩa + **tiếng hét đơn đấu** + tiếng chém/rên `[PS1/Saturn]` |
| **Tầm bắn Phát thạch xa** | Wiki Hàn (PC): 4–8 ô `[Windows/PC/WPK]` | Sách KOEI Console: **3–6 ô** `[SAN004s pp.184, 232]` | 3–6 ô `[SAN004s]` |
| **Điểm Famitsu** | — | **22/40** (6/4/6/6); US GamePro 4/5, NextGen 3/5 `[SNES/SFC]` | Saturn **28/40** · 32X **27/40** · PS1 **25/40** `[PS1/Saturn]` |

---

## 2. Vòng Lặp Thời Gian, Mùa Vụ, Thuế Khóa & Sự Kiện Định Kỳ

- **Đơn vị thời gian:** **1 lượt = 1 tháng** (12 lượt/năm). Mỗi quân chủ nhận 1 pha ra lệnh/tháng; kết thúc lượt bằng lệnh `Rest` (`休養`) trên PC hoặc bấm `B → YES` trên SNES `[Windows/PC/WPK]` `[US-Manual]`.
- **Bốn mùa (`[US-Manual]` `[SNES/SFC]`):**
  - **Xuân:** Tháng 1–3 (bản đồ xanh vàng sáng).
  - **Hè:** Tháng 4–6 (bản đồ xanh đậm; mùa mưa, lụt, bão).
  - **Thu:** Tháng 7–9 (bản đồ ô liu nhạt; mùa thu hoạch lương).
  - **Đông:** Tháng 10–12 (bản đồ phủ tuyết trắng từ tháng 10; nhiều ngày quang).
- **Lịch tài chính bắt buộc:**
  - **Tháng 1 (Đầu năm):** Thu **thuế Vàng** (phụ thuộc: cỡ icon thành, Thương nghiệp, Dân tâm, Mị lực Thái thú, giá thị trường) và chi trả **bổng lộc Vàng** cho toàn bộ tướng (kể cả tướng rảnh rỗi) và quân sĩ `[US-Manual]` `[SAN004s p.176]`.
  - **Tháng 7 (Đầu thu):** Thu **thuế Lương** (phụ thuộc: cỡ thành, Khai khẩn, Trị thủy) và chi trả **lương bổng** cho tướng và quân sĩ. Thiếu vàng/lương khiến tướng giảm trung thành và quân sĩ đào ngũ `[US-Manual]` `[SAN004s p.176]`.
- **Nghị sự đầu năm (`評定 / Consultation`, Tháng 1):** Xảy ra với xác suất **~30%** (dễ xảy ra hơn khi tình hình ổn định) `[SAN004s p.187]`. Một thuộc hạ dâng kế (nội chính, quân sự, hoặc ngoại giao):
  - **Chấp nhận (`Accept`):** Lệnh tự động thi hành (không thể hủy), trung thành tăng `[SAN004 p.40]`.
  - **Bác bỏ (`Reject`):** Trung thành giảm `[US-Manual]`.
  - **Hỏi quần thần (`Consult`):** Mở phòng nghị sự cho 5 tướng lần lượt trình bày ý kiến để Quân chủ chọn 1 `[SNES/SFC]` `[Windows/PC/WPK]`.
- **Thiên tai & Mùa màng (Tính vào các tháng giao mùa 3, 6, 9, 12 `[ROM/Data]`):**
  - **Được mùa (`Rich Harvest`):** Sách `SAN004s p.188` ghi nhân **1,5×** thu hoạch lương; sổ tay Mỹ `[US-Manual]` ghi **gấp đôi (2×)** *(mâu thuẫn giữa 2 nguồn chính thức)*.
  - **Mất mùa (`Scarce Harvest`):** Chia đôi (**0,5×**) thu hoạch lương `[SAN004s p.188]` `[US-Manual]`.
  - **Lụt (`Flood` — thành ven sông) & Bão (`Typhoon` — thành ven biển):** Chỉ xảy ra vào **Mùa Hè (Tháng 4–6)**; gây hại Nông nghiệp, Đê, Kỹ thuật, Thương mại, Quân và Dân số. Đây là 2 thiên tai **duy nhất phòng ngừa được** bằng cách giữ Trị thủy ≥ 60 ở vùng Hoàng Hà & Trường Giang `[SAN004 p.41]` `[SAN004s p.188]`. Hồi phục sau lụt mất ~1 năm `[SAN004s p.58]`.
  - **Châu chấu (`Locusts`):** Xảy ra từ Xuân đến Thu; hạ Nông nghiệp, Dân tâm và Lương `[SAN004s p.188]`.
  - **Dịch bệnh (`Plague`):** Xảy ra mọi mùa; hạ Dân số, Quân, Giá chợ, Dân tâm `[US-Manual]`.
  - **Dân biến (`Revolt`):** Kiểm tra vào Tháng 1/4/7/10 `[Windows/PC/WPK]`. Rất dễ nổ ra khi Dân tâm **< 60** (`[SAN004s p.58]` khuyên giữ ≥ 70; `[SAN004 p.41]` đặt ngưỡng nguy hiểm 50, an toàn 60). Gây mất quân, dân, nông nghiệp, dân tâm.
  - **Thái thú phản loạn (`Rebellion`):** Thái thú trung thành thấp lập thế lực mới (nhận ID quân chủ mới) `[ROM/Data]`.
- **Hành động song song & Lệnh dài hạn:**
  - Mỗi tướng thực hiện **1 lệnh/tháng**; có thể kiêm nhiệm 1 lệnh **Nội chính (`内政`)** cùng 1 lệnh khác (kể cả lệnh dài hạn), nhưng hiệu quả Nội chính bị **giảm xuống dưới một nửa (<50%)** `[US-Manual]` `[Windows/PC/WPK]` `[SAN004s p.68]`.
  - Không thể giữ 2 việc Nội chính cùng lúc `[SAN004 p.44]`.
  - **4 Lệnh dài hạn (`Long-term`):** Huấn luyện (`訓練`), Chế tạo (`製造`), Do thám (`密偵`), Tìm kiếm (`捜索`). Chạy liên tục nhiều tháng cho tới khi xong hoặc hết tiền `[Windows/PC/WPK]`.

---

## 3. Cây Lệnh Đầy Đủ & Quy Tắc Nội Chính · Kinh Tế · Thương Nhân

### 3.1. Chỉ số quyết định của từng nhóm lệnh `[SAN004s p.59]`
- **Chiến tranh (`戦争`) & Huấn luyện (`訓練`):** Thống soái (`統率`) + Võ lực (`武力`).
- **4 lệnh Nội chính (`開発 / 治水 / 商業 / 技術`):** Chính trị (`政治`).
- **Chế tạo (`製造`), Do thám (`密偵`), Tìm kiếm (`捜索`), Ngoại giao (`外交`):** Chính trị (`政治`) + Kỹ năng tương ứng.
- **Chiêu mộ (`登用`):** Mị lực (`魅力`) trước tiên, sau đó Võ/Trí/Chính + Tương hợp giữa sứ giả và mục tiêu `[SAN004 p.49]`.
- **Ban thưởng (`褒美`) & Cứu tế (`施し`):** Mị lực (`魅力`).
- **Mai phục (`埋伏`):** Trung thành của chính tướng đi nằm vùng (yêu cầu **> 95**) `[US-Manual]` `[SAN004 p.64]`.
- **Mua chuộc (`作敵`), Xúi phản (`駆虎`), Lưu ngôn (`流言`):** Trí lực (`知力`) + Mị lực (`魅力`).
- **Phóng hỏa (`焼討`):** Võ lực (`武力`) + Trí lực (`知力`).
- **Điệp báo (`諜報`):** Trí lực (`知力`) + Chính trị (`政治`).
- **Đặc quyền Quân chủ:** Quân chủ dùng được **mọi lệnh đòi kỹ năng** dù không sở hữu kỹ năng đó `[Windows/PC/WPK]` `[US-Manual]`.

### 3.2. Trần chỉ số Thành & Hiệu suất Nội chính
- **Trần tối đa (`[US-Manual]`):** Dân số `3.000.000` · Nông nghiệp `200` · Thương nghiệp `200` · Kỹ thuật `200` · Trị thủy `100` · Dân tâm `100` · Vàng `50.000` · Lương `50.000` · Quân `9.999` (đơn vị 100 = 999.900 lính) · Ngựa `9.999` (×100) · Xung xa `100` · Phát thạch xa `100`.
- **Thử nghiệm thực chứng Nội chính (`SAN004s pp.68–69, 233`):**
  - 2 tướng Chính trị `93 + 79` làm Thương nghiệp: từ `73 → 76` tháng đầu chỉ tốn **80 vàng** (~27 vàng/điểm), đạt `94` sau 7 tháng.
  - 2 tướng Chính trị `44 + 40`: từ `73 → 75` tốn **179 vàng** (~90 vàng/điểm), đạt `94` sau 12 tháng → **Tướng giỏi vừa nhanh hơn vừa rẻ hơn ~3 lần**.
  - **Hiệu suất giảm dần theo mốc cao:** Nông nghiệp từ `33` (Chính trị `83 + 76`, nạp 1.000 vàng) tăng `+6, +5, +5, +4, +4` qua 5 tháng (đạt 57, tốn 408 vàng ≈ 82 vàng/tháng).
  - Cặp tướng hợp tính (`相性` gần nhau) tốn ít vàng hơn; kinh nghiệm nội chính ẩn giúp tăng hiệu quả; nên nạp sẵn ~1.000 vàng để tránh đứt quãng `[SAN004s p.68]` `[SAN004 p.44]`.
- **Cứu tế (`施し / Give`):** Tối đa 1.000 lương/lượt; **không thể nâng Dân tâm vượt quá 80** — từ 80 lên 100 chỉ tăng nhờ Nội chính `[SAN004s p.171]`.
- **Điệp báo (`諜報 / Snoop`):** Không tốn vàng; sao chép chỉ số từ thành địch cao hơn. Trần sao chép: **100** cho Nông/Thương/Kỹ, **50** cho Trị thủy `[SAN004s pp.174, 232–233]`. Ví dụ chính thức: tướng có `Chính trị + Thống soái = 75` không bao giờ thành công.
- **Tăng trưởng dân số tự nhiên:** Thử nghiệm Hoằng Nông 13 tháng ủy thác nội chính (không thiên tai): `129.000 → 138.100` (~+7%, tức ~0,5%/tháng) `[SAN004s p.229]`.

### 3.3. Thương Nhân (`商人 / Market`) & Bảng Giá `[SAN004s p.59]` `[SAN004 pp.45, 111–112]`
- **Giá lương tính bằng số đơn vị lương đổi 1 vàng:**
  - **Bán lương (`米売`):** dao động **9 – 17** (số càng thấp càng lợi cho người bán!).
  - **Mua lương (`米買`):** dao động **1 – 9** (số càng cao càng lợi cho người mua!).
  - ⇒ **Mức giá 9 là tỉ giá tốt nhất cho cả hai chiều mua và bán** `[SAN004s p.59]`.
- **Giá khí giới & ngựa:** Nỏ `20–30` vàng · Nỏ mạnh `30–40` vàng · Ngựa `10–30` vàng `[Windows/PC/WPK]` `[SAN004 pp.111–112]`. **Liên nỏ, Xung xa, Phát thạch xa KHÔNG bán ngoài chợ**, chỉ tự chế tạo (`製造`) `[US-Manual]`.
- **Thương cảng lớn:** **Nam Bì, Tương Dương, Kiến Nghiệp, Thành Đô** có thương nhân thường xuyên; các thành khác có khi cả năm mới ghé 1 lần. **Lạc Dương & Trường An** không giới hạn số lượng mua; **Tây Lương** không giới hạn mua ngựa `[SAN004 pp.111–112]`.

---

## 4. Nhân Sự, 24 Kỹ Năng, Tính Cách Ẩn & Học Kỹ Năng

### 4.1. Năm chỉ số gốc & Quy tắc hiển thị
- **5 chỉ số (`統率 / 武力 / 知力 / 政治 / 魅力`):** Cố định suốt đời, **không tăng theo kinh nghiệm** `[SAN004s p.190]`, chỉ tăng nhờ Bảo vật (hiển thị có thể vượt 100, VD Tào Tháo Chính trị 102, Quan Vũ/Trương Phi Võ lực 104) `[SNES/SFC]` `[Windows/PC/WPK]` `[PS1/Saturn]`.
- **Cố vấn (`軍師`):** Khi khuyên "sẽ thành công" nghĩa là xác suất vượt một ngưỡng định sẵn, **vẫn có thể thất bại kể cả khi Trí lực = 100** (khác ROTK II) `[SAN004s pp.66, 170]` `[SAN004 p.110]`.
- **Trung thành (`忠誠`):** Từ **80 trở lên** là an toàn, ít phản; dưới 80 có thể bỏ đi hoặc biến mất khi đi Do thám/Tìm kiếm/Điệp báo `[SAN004s pp.59, 189]`. Phong chức tăng trung thành nhiều hơn thưởng 100 vàng (nhưng tăng bổng tháng 1) `[SAN004s p.66]`. Tướng bị bãi chức (`Fire`) rồi chiêu lại tăng trung thành nhanh hơn `[SAN004s p.189]`.
- **Học kỹ năng (`Learning` `[ROM/Data]` `[SAN004s p.190]`):**
  - Kỹ năng dân sự: tích lũy điểm ẩn khi làm nội chính; đạt **250 điểm** có **30% cơ hội/tháng** học được 1 kỹ năng rồi reset.
  - Kỹ năng chiến đấu: tích **1–3 điểm ẩn/lượt** khi tấn công/xung kích/dùng mưu; đạt **250 điểm** được xét ngẫu nhiên mỗi lượt chiến đấu.
  - Bái phỏng **Tư Mã Huy / Hứa Thiệu:** tỉ lệ dạy kỹ năng phẳng **~10%/lần thăm** `[SAN004s p.190]` `[ROM/Data]`.
  - **Lạc Lôi (`落雷`):** Tỉ lệ học cực thấp và **0 tướng có sẵn** khi mở màn `[SAN004s p.228]`.
- **Thương tích & Hồi phục (`SAN004s pp.185–186, 217`):**
  - Bị thương làm giảm Thống soái, Võ lực, Thể lực (không giảm Chính trị). Nghỉ ngơi tự khỏi tối đa trong **7 tháng**.
  - Nếu Quân chủ giữ **Thanh Nang Thư (`青嚢書`)** hoặc **Thái Bình Thanh Lĩnh Đạo (`太平清領道`)**, tướng bị thương cùng thành Quân chủ khỏi ngay / trong 1 tháng.
  - Trong trận đánh, **Tướng Quân (`将軍`) hồi 10 thể lực/ngày**, tướng thường hồi **5 thể lực/ngày** `[SAN004s p.186]`.
- **Tự tạo tướng (`新武将 / Create New Officers`):**
  - Tối đa **108 nhân vật** (8 quân chủ + 100 tướng; tối đa 3 quân chủ mới trong 1 kịch bản `[ROM/Data]`), phân bổ **70 điểm thưởng** `[US-Manual]` `[SNES/SFC]`.
  - Quan hệ cha–con cách nhau **16–40 tuổi** (hỗ trợ sinh đôi & 4 thế hệ); tướng cùng huyết thống không bao giờ phản bội `[SAN004s p.234]`.
  - Xác suất **1/1.000** ra "Siêu tướng" (chỉ số rất cao, tối đa 12 kỹ năng; bình thường quân chủ mới tối đa 5, tướng mới tối đa 8) `[SAN004s p.228]`. Đổi ngày sinh sẽ roll lại kỹ năng `[SAN004 p.109]`. Đặt tên `"主人公"` trên Saturn/PC cho 99 điểm thưởng `[PS1/Saturn]`.

### 4.2. Toàn bộ 24 Kỹ Năng Đặc Biệt (`特殊能力`) theo đúng thứ tự chuẩn 1–24 `[US-Manual]` `[SAN004s]`

| # | EN (Win/SNES) | PS1 khác | Nhật (JP) | Nhóm | Hiệu ứng & Quy tắc chính thức |
|---:|---|---|---|---|---|
| 1 | Foreign | — | 外交 | Hành chính | Mở toàn bộ lệnh Ngoại giao & mời Ngoại tộc đánh phá `[US-Manual]` |
| 2 | Spy | — | 情報 | Hành chính | Mở Do thám (`密偵`, 6 tháng) & Mai phục (`埋伏`, trung thành >95) `[US-Manual]` |
| 3 | Recruit | — | 人材 | Hành chính | Mở Tìm kiếm (`捜索`) & Chiêu mộ (`登用`) `[US-Manual]` |
| 4 | Build | — | 製造 | Hành chính | Mở Chế tạo khí giới; tướng có kỹ năng này được **nhân đôi Chính trị** khi tính chi phí chế tạo `[SAN004s p.157]` |
| 5 | Bribe | — | 作敵 | Mưu lược | Mua chuộc tướng địch trở cờ trong trận (hết hạn sau 3 tháng không đánh; cần mục tiêu trung thành ≤70, sứ giả Mị lực ≥90) `[SAN004s p.156]` |
| 6 | Rebel | — | 駆虎 | Mưu lược | Xúi Thái thú địch dựng cờ tự lập vào tháng chuyển mùa (cần trung thành ≤70, Mị lực ≥90) `[SAN004s p.156]` |
| 7 | Gossip | — | 流言 | Mưu lược | Tung tin đồn: chọn hạ trung thành tướng địch HOẶC hạ Dân tâm + Thương nghiệp `[US-Manual]` |
| 8 | Arson | — | 焼討 | Mưu lược | Đốt kho lương, kho khí giới, hoặc cả hai (cả hai thì mỗi thứ chỉ hại nửa); không đốt được Liên nỏ / Phát thạch xa `[SAN004 p.65]` |
| 9 | Snoop | Study | 諜報 | Mưu lược | Sao chép phát triển của thành địch cao hơn (trần 100 Nông/Thương/Kỹ, 50 Đê) `[SAN004s p.174]` |
| 10 | Infantry | — | 歩兵 | Binh chủng | Tăng **+50%** sức đánh khi cầm Bộ binh (nhiều tướng cùng đội có kỹ năng sẽ nhân chồng) `[SAN004s pp.114, 160]` |
| 11 | Cavalry | — | 騎兵 | Binh chủng | Tăng **+50%** sức đánh khi cầm Kỵ binh `[SAN004s p.160]` |
| 12 | Archery | — | 弓兵 | Binh chủng | Tăng **+50%** sức đánh khi cầm Nỏ / Nỏ mạnh / Liên nỏ `[SAN004s p.160]` |
| 13 | Naval | — | 海戦 | Binh chủng | Tăng sức chiến đấu thủy chiến lên tới **300%** `[SAN004s p.160]` |
| 14 | Fire | — | 火計 | Mưu trận | Đốt ô địa hình; phụ thuộc chênh lệch Trí lực, huấn luyện, sĩ khí, địa hình, thời tiết; **cấm dùng khi mưa** `[SAN004s p.162]` |
| 15 | Boulder | — | 落石 | Mưu trận | Lăn đá từ tường/núi; cần **>80 thể lực & ≥1.000 quân**, tốn **50 thể lực**; sát thương ~1/6 (tối đa **5.000 quân**) + hạ sĩ khí; đường lăn ngẫu nhiên, có thể trúng quân mình `[SAN004s p.163]` |
| 16 | Provoke | — | 同討 | Mưu trận | Khiến 2 đội địch kề nhau tự đánh nhau (chỉ Dã chiến) `[US-Manual]` `[SAN004s p.161]` |
| 17 | Weather | — | 天変 | Mưu trận | Đổi thời tiết (Quang/Mây/Mưa phùn/Mưa/Bão); cần >80 thể lực, tốn 50 thể lực `[US-Manual]` `[SAN004s p.165]` |
| 18 | Wind | — | 風変 | Mưu trận | Đổi hướng gió (N/NE/NW/S/SE/SW/Lặng) & tăng sức gió; cần >80 thể lực, tốn 50 (tr.165) hoặc 80 (tr.58) thể lực `[SAN004s]` |
| 19 | Confuse / Chaos | Chaos | 混乱 | Mưu trận | Làm 1 đội địch đứng yên nhiều lượt (`?`); chỉ Dã chiến (không dùng trong Công thành) `[US-Manual]` |
| 20 | Chain | — | 連環 | Mưu trận | Chỉ Thủy chiến; khóa cứng 2 thuyền địch kề nhau `[US-Manual]` `[SAN004s p.161]` |
| 21 | Bolt | Thunder | 落雷 | Mưu trận | Chỉ Dã chiến khi **Mưa bão**; tốn 50 thể lực; diệt **~90% quân** + làm tướng bị thương; tỉ lệ trúng **70% địch / 30% quân mình** (trọng số `7×địch : 3×ta`) `[SAN004s p.165]` |
| 22 | Repair | — | 修復 | Mưu trận | Chỉ Bộ binh phe thủ khi Công thành; vá độ bền cổng, không tốn thể lực, không giới hạn số lần nhưng tỉ lệ thành công thấp (PC: 1–5%) `[US-Manual]` `[SAN004s p.168]` |
| 23 | Taunt | — | 罵声 | Mưu trận | Chỉ Công thành (`[US-Manual]`); tỉ lệ **50–50**: thành công hạ sĩ khí địch, thất bại **tăng sĩ khí địch** `[SAN004s p.166]` |
| 24 | Lies | — | 虚報 | Mưu trận | Chỉ Công thành (`[US-Manual]`, PC cho phép rộng hơn); lừa viện binh/liên quân địch rút lui; tỉ lệ rất thấp `[SAN004s p.166]` |

### 4.3. Vòng Tròn Tương Hợp 150 Độ (`相性 0..149`) `[SAN004s p.67]` `[SAN004 p.49]`
- Đổng Trác / Lý Thôi: `0–4` · Trương Lỗ: `9` · Lữ Bố: `12–14` · Hàn Huyền: `15` · Khổng Dung: `20` · **Họ Tào: `25–30`** · Vương Lãng: `33` · Khổng Trụ: `38` · Nghiêm Bạch Hổ: `41` · Lưu Biểu: `45` · Lưu Yên / Lưu Chương: `50–53` · Công Tôn Toản: `57` · Triệu Phạm: `63` · Mã Đằng: `69` · **Lưu Bị / Lưu Thiện: `75`** · Đào Khiêm: `83` · **Viên Thiệu: `101`** · Lưu Do: `104` · Kim Toàn: `107` · Kiều Mạo: `120` · **Họ Tôn: `125`** · Lưu Độ: `137` · Hàn Phức: `140` · Viên Thuật: `144` · Lý Nho: `149`.

---

## 5. Quân Sự, Binh Chủng, Khí Giới & Tổ Chức Đạo Quân

### 5.1. Chiêu binh, Huấn luyện & Ngưỡng màu Bản đồ PC
- **Chiêu binh (`徴兵 / Draft`):** Thành phải có **≥ 50.000 dân**; chiêu theo bội số 100 lính; tối đa 1 lần/thành/tháng; tốn **10 vàng + 10 lương / 100 lính** (`[SNES/SFC]` FAQ YuFan; sổ tay Mỹ viết mơ hồ "per soldier"); làm giảm Dân số, Dân tâm, Huấn luyện và Sĩ khí sẵn có `[US-Manual]` `[SAN004 p.41]`.
- **Huấn luyện (`訓練 / Train`):** Lệnh dài hạn, tối đa **10 tướng** cùng luyện; tăng Huấn luyện (max 100) và Sĩ khí (max 100) `[SAN004s p.176]`.
- **Mã màu bản đồ phủ (`ARMY / PEOPLE / OFFICER` `[Windows/PC/WPK]`):**
  - Quân (×100): Đỏ `0–149` · Cam `150–299` · Xanh `300+`.
  - Huấn luyện: Đỏ `0–59` · Cam `60–79` · Xanh `80+`.
  - Sĩ khí: Đỏ `0–39` · Cam `40–69` · Xanh `70+`.
  - Dân tâm: Đỏ `0–59` · Cam `60–79` · Xanh `80+`.
  - Tướng hiện dịch: Đỏ `0–5` · Cam `6–9` · Xanh `10+`.

### 5.2. Bảng 8 Binh Chủng & Mốc Kỹ Thuật `[US-Manual]` `[Windows/PC/WPK]` `[SAN004s]`

| Binh chủng | Nhật | Yêu cầu kho / Kỹ thuật | Tầm đi (Điểm) | Đặc điểm & Luật chính thức |
|---|---|---|---:|---|
| **Bộ binh** | 歩兵 | Chỉ cần quân | **5–12** *(theo Huấn+Sĩ khí)* | Leo thang, sửa cổng (`修復`), giữ cầu |
| **Kỵ binh** | 騎兵 | 1 ngựa / 1 lính | **15** *(cố định)* | Không leo thang; **phe thủ không được dùng trong Công thành**; hạn chế vào núi `[US-Manual]` |
| **Cung nỏ** | 弩兵 | 1 nỏ / 1 lính · **Kỹ thuật 20** | **5–12** | Tầm bắn **3 ô**; bắn thường không giới hạn đạn `[SAN004s p.183]` |
| **Nỏ mạnh** | 強弩 | 1 nỏ mạnh / 1 lính · **Kỹ thuật 40** *(SAN004s tr.177 in 80 — nghi in nhầm)* | **5–12** | Tầm bắn **4 ô**; sát thương **~1,5×** nỏ thường `[SNES/SFC]` |
| **Liên nỏ** | 連弩 | 1 liên nỏ / 1 lính · **Kỹ thuật 60** | **5–12** | Tầm bắn **3 ô**; sát thương **~2×** (1,84× đo thực tế), chi phí làm ~1,5×; **chỉ tự chế tạo** `[SAN004s p.177]` |
| **Xung xa** | 衝車 | 1 xe / đội (max 100) · **Kỹ thuật 80** | **6** *(cố định)* | Chỉ Công thành; phá cổng **3–4×** đòn thường; không đánh được quân; vỡ cùng đội `[US-Manual]` |
| **Phát thạch xa** | 発石車 | 1 xe / đội (max 100) · **Kỹ thuật 100** | **6** *(cố định)* | Chỉ Công thành; tầm **3–6 ô** `[SAN004s]` *(PC: 4–8)*; phá cổng 3–4× & đánh quân từ xa; không bắn được ô kề `[US-Manual]` |
| **Thuyền** | 船 | Tự động khi Thủy chiến | **12** *(cố định)* | Mọi đội đều biến thành thuyền `[US-Manual]` `[SAN004s p.61]` |

### 5.3. Tổ chức Đạo quân & Lương thực Xuất chinh
- **Cỡ đội (`部隊`):** Tối đa **30.000 lính** (`300` đơn vị hiển thị), gồm **1 Chủ tướng + 0–2 Phó tướng (`副将`)**. Trí lực của đội = **Trí lực cao nhất trong 3 tướng** `[Windows/PC/WPK]`.
- **Cỡ đạo quân (`軍団`):** **1–5 đội chính quy** (tối đa **10 tướng**) + **1–3 đội viện binh / liên quân** (tối đa **5 tướng**). Tối đa lý thuyết phe công: **330.000 lính** (`5×30k + 3×30k + 3×30k`) `[US-Manual]` `[Windows/PC/WPK]`.
- **Tổng đại tướng (`総大将`):** Quân chủ hoặc Thái thú ra trận tự động làm Tổng đại tướng (không thể làm viện binh) `[US-Manual]`.
- **Định mức lương trận chiến (`SAN004s p.59`):** **10 đơn vị lương / 100 lính cho 30 ngày** (tức 10.000 lính cần **1.000 lương** cho 1 tháng đánh; 30.000 lính cần 3.000 lương). Do 1 **Đội giữ lương (`兵糧部隊`)** mang theo; đội này tan thì mất sạch lương, sĩ khí tụt và quân đào ngũ mỗi ngày `[SAN004s p.70]`.

---

## 6. Ngoại Giao, Thù Địch, Gián Điệp & Lưu Vong (`放浪`)

### 6.1. Bảng Quy Đổi Giá Trị Vàng Khi Đàm Phán `[SAN004s pp.74–75]`
- **1 Lương** = `0,2 vàng` (1/5) · **1 Nỏ** = `15 vàng` · **1 Nỏ mạnh** = `25 vàng` · **1 Liên nỏ** = `35 vàng` · **1 Ngựa** = `20 vàng` · **1 Xung xa** = `2.500 vàng` · **1 Phát thạch xa** = `3.500 vàng`.
- **Ngọc Tỷ (thật & giả) / 2 Sách thuốc** = `9.000 vàng` · **Bảo vật khác** = `Điểm trung thành × 300 vàng`.
- Tặng quà chia nhỏ làm nhiều lần hiệu quả giảm thù địch tốt hơn tặng gộp 1 lần `[SAN004s p.155]`.

### 6.2. Bảng Biến Thiên Thù Địch (`敵對心 0..100`) `[SAN004 p.55]` `[Windows/PC/WPK]`
*Lưu ý: Game chỉ hiển thị mức thù địch của đối phương đối với ta, không hiển thị chiều ngược lại.*

| Hành động | Khi CHƯA đồng minh *(Ta / Đối phương)* | Khi ĐANG đồng minh |
|---|---|---|
| Ký đồng minh (`同盟`, 1–5 năm) thành công | **−20 / −20** | — |
| Xin đồng minh bị từ chối / Tặng quà thất bại | **+5 / 0** | — |
| Khuyên hàng (`勧告`) thất bại | **+5 / +15** | **+5** và `+(100 − Thù địch)/2` |
| Hủy ước (`破棄`) hoặc Tấn công đồng minh | — | **+20** *(chỉ +10 nếu thù địch đã ≥60)*; giảm Dân tâm & Trung thành |
| Liên quân (`共同`, 3 tháng): Đồng ý / Từ chối / Hủy | — | Đồng ý **−5** · Từ chối **+5** · Hủy **+3** (bên kia) |
| Gửi viện binh đúng hẹn / Thất hứa không gửi | — | Gửi **−5** · Thất hứa **+15** |
| Đổi tù binh (`捕虜`): Đồng ý / Từ chối | **−5 / −5** · Từ chối **+5 / 0** | — |
| Xử lý mỗi tù binh: Chém / Giam / Chiêu hàng | Chém **+6** · Giam **+4** · Chiêu **+2** | — |
| Mời Ngoại tộc (`要請`): Thành công / Thất bại | Thành **0 / −3** · Hỏng **0 / +5** | — |
| Phóng hỏa (`焼討`) / Điệp báo (`諜報`) bị lộ | Phóng hỏa **+4..+10** · Điệp báo **+4..+8** | — |
| Lưu vong xin viện trợ (`援助`): Được / Từ chối | Được **−5 / 0** · Từ chối **+5 / 0** | — |

### 6.3. Tình Báo (`密偵`) & Mai Phục (`埋伏`)
- **Do thám (`密偵`):** Tối đa 6 tháng theo 1 trong 8 vùng. Chính trị 96 thấy đủ tin ngay tháng 1; Chính trị 36 tới tháng 6 mới thấy đủ. Tin thành về 2 đợt (Kinh tế → Quân sự); tin tướng về 3 đợt (Tuổi/Thâm niên/Trạng thái → Chỉ số → Trung thành) `[SAN004s pp.72–73]`.
- **Mai phục (`埋伏`):** Cần tướng trung thành **≥ 95**, chỉ 1 gián điệp/thành địch, gửi báo cáo mỗi **2 tháng**, ở tối thiểu 6 tháng và tự về; mỗi gián điệp mang theo 1.000 quân (10 đơn vị) khi trở cờ (không trở cờ được khi Thủy chiến) `[SAN004 pp.64–65]` `[SAN004s pp.79, 175, 182]`. *Mẹo chính thức:* Cử Quân sư/Thị trung đi Mai phục sẽ âm thầm bãi chức mà **không bị trừ trung thành** `[SAN004s p.175]`.

### 6.4. Quân Chủ Lưu Vong (`放浪 / Exile`) `[US-Manual]` `[Windows/PC/WPK]`
- Bỏ toàn bộ thành trì; **chỉ tướng đang ở Bản quốc (`本国`) đi theo**.
- Từ tháng sau chỉ dùng được **5 lệnh Lưu vong**: **Di chuyển (`移動`)**, **Chiêu mộ (`登用`)**, **Xin viện trợ (`援助 / Plead`)**, **Dựng cờ (`旗揚 / Settle` — chỉ tại thành vô chủ)**, **Nghe tin đồn (`噂 / Rumors`)**.
- Mẹo chính thức `SAN004 p.41`: Hồi 1 nếu bế tắc hãy lưu vong tới **Hứa Xương** (thành vô chủ, có Tuân Úc & Tuân Du).

### 6.5. Toàn Bộ 6 Ma Trận Thù Địch Khởi Đầu (`ScenarioHostility1995` / `SAN004` pp. 48–49)

#### Hồi 1 (189/12) — 18 Quân chủ (153 cặp · 306 giá trị có hướng) `[SAN004 pp.48–49]`
*Đọc theo hàng → cột: ô `(Hàng, Cột)` là mức thù địch của **Hàng** đối với **Cột**.*

| Hàng \ Cột | 劉繇 | 袁術 | 袁紹 | 董卓 | 王朗 | 劉表 | 曹操 | 劉備 | 孫堅 | 韓馥 | 喬瑁 | 劉焉 | 公孫瓚 | 嚴白虎 | 馬騰 | 孔伷 | 孔融 | 陶謙 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **劉繇** | — | 25 | 10 | 40 | 20 | 10 | 25 | 10 | 20 | 20 | 15 | 15 | 10 | 20 | 10 | 15 | 15 | 20 |
| **袁術** | 10 | — | 25 | 70 | 15 | 20 | 15 | 20 | 25 | 15 | 40 | 20 | 15 | 25 | 15 | 30 | 15 | 15 |
| **袁紹** | 10 | 15 | — | 75 | 10 | 15 | 5 | 15 | 10 | 10 | 10 | 20 | 15 | 20 | 15 | 15 | 15 | 10 |
| **董卓** | 25 | 30 | 40 | — | 25 | 20 | 40 | 30 | 30 | 30 | 30 | 25 | 30 | 15 | 30 | 30 | 30 | 25 |
| **王朗** | 25 | 25 | 10 | 55 | — | 25 | 20 | 20 | 40 | 10 | 30 | 15 | 10 | 35 | 20 | 25 | 25 | 15 |
| **劉表** | 10 | 25 | 10 | 60 | 15 | — | 15 | 10 | 20 | 15 | 15 | 10 | 15 | 25 | 10 | 15 | 10 | 15 |
| **曹操** | 15 | 20 | 20 | 75 | 15 | 15 | — | 10 | 15 | 15 | 15 | 10 | 10 | 40 | 15 | 15 | 10 | 10 |
| **劉備** | 10 | 20 | 10 | 70 | 10 | 5 | 5 | — | 5 | 10 | 25 | 10 | 5 | 25 | 5 | 10 | 5 | 15 |
| **孫堅** | 15 | 20 | 15 | 70 | 40 | 20 | 15 | 15 | — | 20 | 35 | 20 | 15 | 40 | 25 | 20 | 25 | 10 |
| **韓馥** | 10 | 10 | 5 | 70 | 15 | 10 | 10 | 10 | 20 | — | 10 | 10 | 10 | 20 | 15 | 15 | 15 | 25 |
| **喬瑁** | 15 | 20 | 25 | 70 | 20 | 20 | 25 | 20 | 20 | 20 | — | 15 | 15 | 25 | 20 | 20 | 20 | 20 |
| **劉焉** | 10 | 20 | 20 | 50 | 20 | 15 | 30 | 15 | 10 | 15 | 40 | — | 15 | 30 | 20 | 25 | 30 | 5 |
| **公孫瓚** | 15 | 15 | 35 | 70 | 15 | 15 | 10 | 5 | 20 | 5 | 15 | 15 | — | 30 | 15 | 15 | 5 | 25 |
| **嚴白虎** | 30 | 25 | 10 | 35 | 20 | 20 | 25 | 25 | 20 | 20 | 35 | 25 | 20 | — | 25 | 20 | 40 | 20 |
| **馬騰** | 10 | 10 | 10 | 70 | 10 | 10 | 15 | 5 | 5 | 10 | 10 | 10 | 15 | 25 | — | 10 | 10 | 10 |
| **孔伷** | 10 | 5 | 5 | 70 | 10 | 10 | 5 | 10 | 5 | 10 | 10 | 10 | 10 | 10 | 10 | — | 5 | 10 |
| **孔融** | 20 | 10 | 15 | 70 | 20 | 15 | 5 | 20 | 20 | 10 | 10 | 10 | 10 | 25 | 10 | 10 | — | 20 |
| **陶謙** | 30 | 15 | 15 | 70 | 30 | 30 | 30 | 15 | 15 | 30 | 30 | 15 | 15 | 30 | 15 | 30 | 15 | — |

#### Hồi 2 (194/11) — 16 Quân chủ (120 cặp · 240 giá trị có hướng) `[SAN004 pp.48–49]`
*Đọc theo hàng → cột: ô `(Hàng, Cột)` là mức thù địch của **Hàng** đối với **Cột**.*

| Hàng \ Cột | 劉繇 | 袁術 | 袁紹 | 李傕 | 王朗 | 劉表 | 曹操 | 劉備 | 孫策 | 呂布 | 張魯 | 劉璋 | 公孫瓚 | 嚴白虎 | 馬騰 | 孔融 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **劉繇** | — | 40 | 30 | 40 | 20 | 20 | 30 | 20 | 40 | 40 | 30 | 20 | 20 | 30 | 20 | 20 |
| **袁術** | 40 | — | 50 | 40 | 30 | 40 | 30 | 50 | 40 | 40 | 30 | 20 | 30 | 30 | 30 | 30 |
| **袁紹** | 30 | 40 | — | 40 | 15 | 30 | 40 | 30 | 30 | 15 | 30 | 30 | 60 | 30 | 30 | 15 |
| **李傕** | 30 | 50 | 50 | — | 30 | 30 | 60 | 40 | 40 | 50 | 30 | 20 | 30 | 30 | 50 | 30 |
| **王朗** | 20 | 20 | 20 | 30 | — | 20 | 10 | 20 | 50 | 30 | 30 | 30 | 20 | 40 | 20 | 20 |
| **劉表** | 20 | 40 | 20 | 30 | 20 | — | 20 | 20 | 40 | 20 | 20 | 20 | 20 | 20 | 20 | 20 |
| **曹操** | 20 | 40 | 40 | 40 | 20 | 20 | — | 20 | 20 | 60 | 20 | 20 | 20 | 40 | 20 | 20 |
| **劉備** | 10 | 40 | 20 | 40 | 10 | 10 | 20 | — | 10 | 40 | 20 | 10 | 5 | 20 | 5 | 5 |
| **孫策** | 60 | 30 | 30 | 30 | 40 | 50 | 30 | 30 | — | 30 | 30 | 30 | 30 | 50 | 30 | 20 |
| **呂布** | 30 | 60 | 60 | 60 | 30 | 30 | 60 | 40 | 30 | — | 30 | 30 | 30 | 30 | 30 | 30 |
| **張魯** | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | — | 50 | 25 | 25 | 25 | 25 |
| **劉璋** | 15 | 20 | 20 | 20 | 20 | 20 | 20 | 15 | 20 | 20 | 50 | — | 20 | 20 | 30 | 20 |
| **公孫瓚** | 30 | 35 | 60 | 35 | 30 | 30 | 40 | 5 | 25 | 40 | 30 | 30 | — | 30 | 20 | 30 |
| **嚴白虎** | 40 | 40 | 30 | 25 | 40 | 40 | 30 | 30 | 45 | 30 | 30 | 30 | 30 | — | 30 | 40 |
| **馬騰** | 20 | 40 | 40 | 60 | 20 | 20 | 20 | 20 | 20 | 40 | 30 | 20 | 20 | 20 | — | 20 |
| **孔融** | 30 | 40 | 30 | 30 | 30 | 30 | 10 | 20 | 30 | 40 | 30 | 30 | 30 | 30 | 30 | — |

#### Hồi 3 (201/10) — 8 Quân chủ (28 cặp · 56 giá trị có hướng) `[SAN004 pp.48–49]`
*Đọc theo hàng → cột: ô `(Hàng, Cột)` là mức thù địch của **Hàng** đối với **Cột**.*

| Hàng \ Cột | 曹操 | 劉備 | 孫權 | 袁紹 | 劉璋 | 馬騰 | 張魯 | 劉表 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **曹操** | — | 50 | 40 | 75 | 30 | 45 | 30 | 40 |
| **劉備** | 50 | — | 25 | 25 | 25 | 10 | 30 | 5 |
| **孫權** | 40 | 40 | — | 30 | 30 | 30 | 30 | 50 |
| **袁紹** | 80 | 40 | 40 | — | 30 | 30 | 30 | 30 |
| **劉璋** | 25 | 25 | 25 | 25 | — | 30 | 45 | 25 |
| **馬騰** | 50 | 10 | 30 | 35 | 30 | — | 35 | 30 |
| **張魯** | 30 | 30 | 30 | 30 | 60 | 30 | — | 30 |
| **劉表** | 40 | 20 | 40 | 30 | 20 | 30 | 30 | — |

#### Hồi 4 (208/09) — 10 Quân chủ (45 cặp · 90 giá trị có hướng) `[SAN004 pp.48–49]`
*Đọc theo hàng → cột: ô `(Hàng, Cột)` là mức thù địch của **Hàng** đối với **Cột**.*

| Hàng \ Cột | 曹操 | 劉備 | 孫權 | 韓玄 | 劉璋 | 馬騰 | 張魯 | 金旋 | 趙範 | 劉度 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **曹操** | — | 50 | 45 | 30 | 30 | 45 | 30 | 30 | 30 | 30 |
| **劉備** | 50 | — | 30 | 30 | 20 | 10 | 30 | 30 | 30 | 30 |
| **孫權** | 45 | 25 | — | 35 | 30 | 30 | 30 | 35 | 35 | 35 |
| **韓玄** | 30 | 40 | 30 | — | 30 | 30 | 30 | 40 | 50 | 40 |
| **劉璋** | 30 | 25 | 25 | 25 | — | 25 | 40 | 25 | 25 | 25 |
| **馬騰** | 50 | 10 | 30 | 35 | 30 | — | 30 | 30 | 25 | 30 |
| **張魯** | 30 | 30 | 30 | 30 | 60 | 30 | — | 30 | 30 | 30 |
| **金旋** | 30 | 35 | 40 | 30 | 30 | 30 | 30 | — | 35 | 35 |
| **趙範** | 25 | 20 | 25 | 30 | 25 | 25 | 25 | 30 | — | 40 |
| **劉度** | 30 | 30 | 30 | 40 | 30 | 30 | 30 | 45 | 40 | — |

#### Hồi 5 (221/04) — 3 Quân chủ (3 cặp · 6 giá trị có hướng) `[SAN004 pp.48–49]`
*Đọc theo hàng → cột: ô `(Hàng, Cột)` là mức thù địch của **Hàng** đối với **Cột**.*

| Hàng \ Cột | 曹丕 | 劉備 | 孫權 |
|---|---:|---:|---:|
| **曹丕** | — | 60 | 40 |
| **劉備** | 40 | — | 50 |
| **孫權** | 50 | 30 | — |

#### Hồi 6 (235/02) — 3 Quân chủ (3 cặp · 6 giá trị có hướng) `[SAN004 pp.48–49]`
*Đọc theo hàng → cột: ô `(Hàng, Cột)` là mức thù địch của **Hàng** đối với **Cột**.*

| Hàng \ Cột | 曹叡 | 劉禪 | 孫權 |
|---|---:|---:|---:|
| **曹叡** | — | 60 | 45 |
| **劉禪** | 60 | — | 30 |
| **孫權** | 45 | 30 | — |

---

## 7. Bốn Sự Kiện Lịch Sử Ẩn (`SAN004s` pp. 5–15)

> [!NOTE] **Điều kiện tiên quyết chung:** Bắt buộc chơi ở **Chế độ Lịch sử (`史実 / Historical Mode`)** `[SAN004s p.9]`. Chế độ Hư cấu (`仮想`) tắt toàn bộ sự kiện truyện.

| # | Sự kiện | Thời điểm & Kịch bản | Điều kiện chính thức `[SAN004s]` | Hệ quả |
|---:|---|---|---|---|
| 1 | **Liên minh chống Đổng Trác** (`反董卓連合`) | Tháng 2/190 · **Hồi 1** | Đổng Trác ở Lạc Dương, giữ **≥ 3 thành**, có Lý Nho, Lữ Bố, Hoa Hùng; ngoài Tào Tháo còn **≥ 2 quân chủ** liên minh sống sót; không có quân chủ tự tạo (có chạy trong Demo) `[SAN004s pp.5, 9]` | 11 chư hầu (Viên Thiệu, Tào Tháo, Viên Thuật, Khổng Trụ, Kiều Mạo, Khổng Dung, Đào Khiêm, Mã Đằng, Công Tôn Toản, Tôn Kiên, Lưu Bị) mỗi người **75%** tham gia (lưu vong không vào). Có Viên Thiệu: minh ước **3 năm**, thù địch Đổng Trác **100**; thiếu Viên Thiệu: **1 năm**, thù địch **75** |
| 2 | **Điêu Thuyền — Liên Hoàn Kế** (`貂蝉`) | **Hồi 1–3** *(suy luận: 192 tại Trường An)* | Người chơi cầm **Đổng Trác**, có Lữ Bố & Vương Doãn và vài nhân vật liên quan tại địa điểm bị sách che (`○○`) `[SAN004s pp.6–9]` | Diễn ra **3 giai đoạn trong 3 tháng** (tháng 2 có lựa chọn). Kết cục: **Đổng Trác chết, phe tan rã**; nhạc riêng `貂蝉` |
| 3 | **Tam Cố Thảo Lư** (`三顧の礼`) | **Tháng 12/207** (P1) & **Tháng 1/208** (P2) · **Hồi 1–3** | **P1:** Lưu Bị **chỉ giữ Tân Dã**, có Quan Vũ, Trương Phi, Tôn Càn, Quân sư Từ Thứ; Tào Tháo ở Hứa Xương; không có trường kỳ chiến ở 2 thành. Nếu chơi Tào Tháo cần thêm Trình Dục ở Hứa Xương. **P2:** Lưu Bị vẫn giữ Tân Dã & các tướng trên `[SAN004s pp.10–12]` | Chơi Tào Tháo: gửi thư lấy Từ Thứ (trung thành −50), từ chối được Mị lực +1. Chơi Lưu Bị: Từ Thứ rời đi hoặc ở lại (trung thành −5); Tháng 1/208 bắt đầu 3 lần mời Gia Cát Lượng (từ chối sẽ dừng hẳn chuỗi) |
| 4 | **Xưng Đế** (`皇帝即位`) | Trước năm **234** | Giữ **≥ 22 thành** (có Lạc Dương), Quân chủ đang ở **Lạc Dương**, giữ **Ngọc Tỷ THẬT** `[SAN004s pp.13–15]` | **Nhận:** Toàn tướng tăng trung thành, reset quan hệ, đổi cách xưng hô & nhạc chuyển ngay sang `蒼天`. **Từ chối:** Mất Ngọc Tỷ, **Mị lực +~15**. *(Ngọc Tỷ giả không kích hoạt được)* |

---

## 8. Hệ Thống Chiến Trận: Dã Chiến · Công Thành · Thủy Chiến · Cửa Ải · Đơn Đấu

### 8.1. Cấu trúc 3 Chặng, Lưới 6 Hướng & Giới hạn 30 Ngày
- **3 Chặng (`[US-Manual]` `[Windows/PC/WPK]`):**
  1. **Dã chiến (`野戦`)** *(hoặc Thủy chiến `海戦` tại Xích Bích, Nhu Tu Khẩu, Di Lăng)*: Khi phe thủ xuất kích. Thua dã chiến → chọn **Cố thủ (`抗戦`)** sang Công thành, hoặc **Rút lui (`退却`)** mất thành.
  2. **Công thành (`攻城戦`)**: Khi phe thủ giữ thành. Phá độ bền cổng về `0` → phe thủ chọn **Quyết chiến** hoặc **Rút lui**.
  3. **Quyết chiến (`最終決戦`)**: Phe công chọn **Đọ binh lực (`兵力` — máy tự tính theo quân, huấn luyện, sĩ khí)** hoặc **Đơn đấu (`一騎討ち` — 1v1, 3v3 hoặc 5v5 tùy số tướng tham chiến; thắng nhiều cặp hơn chiếm thành)** `[Windows/PC/WPK]` `[US-Manual]`.
- **Lưới ô 6 hướng (`[SNES/SFC]` `[Windows/PC/WPK]`):** Ô vuông **16×16 px**, cứ 2 cột thì 1 cột **lệch xuống nửa ô (8 px)** → mỗi ô tiếp giáp đúng **6 ô** (tầm 2 bước tạo hình cột `3–4–5–4–3`), áp dụng cho cả Dã chiến lẫn Công thành!
- **Thứ tự đi trong 1 ngày (`1 lượt = 1 ngày` `[Windows/PC/WPK p.24]`):**
  1. Quân chính phe Thủ → 2. Viện binh thành nhà phe Thủ → 3. Viện binh đồng minh phe Thủ → 4. Quân chính phe Công → 5. Liên quân thành nhà phe Công → 6. Liên quân đồng minh phe Công.
- **Trường kỳ chiến (`長期戦`):** Quá **30 ngày** chưa phân thắng bại → quay về bản đồ lớn chạy hết lượt các nước rồi quay lại đánh tiếp đúng vị trí cũ. **Phe thủ không thể thắng bằng câu giờ**, chỉ thắng bằng tiêu diệt/bắt chủ tướng, đánh cạn lương địch, hoặc đình chiến `[Windows/PC/WPK]` `[US-Manual]`.
- **Xem thông tin đội địch:** Tốn **100 vàng** (hiệu lực suốt ngày đó) `[US-Manual]` `[SNES/SFC]`.

### 8.2. Bảng Điểm Di Chuyển (`Mobility`) & Chi Phí Địa Hình `[SAN004s p.61]` `[US-Manual]`
- **Bộ binh & 3 loại Nỏ = Điểm Huấn luyện + Điểm Sĩ khí (phạm vi 5–12):**
  - **Huấn luyện:** `0–30` → **6** · `31–50` → **7** · `51–70` → **8** · `71–90` → **9** · `91–100` → **10**.
  - **Sĩ khí:** `0–30` → **−1** · `31–60` → **0** · `61–90` → **+1** · `91–100` → **+2**.
  - *Ví dụ chính thức `SAN004s p.61`:* Huấn 70 + Sĩ khí 65 = `8 + 1 = 9`.
- **Cố định:** Kỵ binh **15** · Thuyền **12** · Xung xa **6** · Phát thạch xa **6**.
- **Chi phí mỗi ô & Chỉ số hiệu quả địa hình (`[US-Manual]` `[SAN004s p.61]`):**

| Địa hình | Chi phí di chuyển | Hiệu quả địa hình (KOEI) | Hệ số đánh ra / chịu đòn (Đo thực tế SFC) | Độ dễ cháy (`SAN004s p.61`) |
|---|---:|---:|---|---|
| Đường / Cầu / Đồng bằng / Cỏ | **3** | **6** | Chuẩn `1,00×` | Cỏ: Rất dễ · Đường/Cầu: Vừa *(PC: Cầu không cháy)* |
| Mặt tường thành | **3** | **6** *(+ lợi thế độ cao)* | Từ tường xuống thang: `2,2×` | Không cháy |
| Rừng (`森`) | **4** | **5** *(kém)* | Đánh ra `0,67×` · Trúng tên `1,1×` | Rất dễ cháy |
| Thang (`梯子`) | **4** | **5** *(kém)* | Chịu đòn `1,3×` (từ tường `2,2×`); Kỵ/Xe cấm leo | Không cháy |
| Đầm lầy (`湿地`) | **5** | **5** *(kém)* | Bất lợi | Không cháy |
| Núi (`山`) | **4–5** | **9–13** *(rất tốt)* | Đứng cao đánh ra `1,45×`; bắn lên núi cao `0,55×` | Khó cháy |
| Sông (`河` — bộ chiến) | **7** *(Huấn <50 có thể không qua được)* | **4** *(rất xấu)* | Đánh ra `0,25×` · Trúng tên `1,6×` | Không cháy |
| Sông/Biển (Thủy chiến) | **3** | **6** | Thuyền như nhau; tài Thủy quân `3,0×` | Thuyền: Rất dễ cháy |

### 8.3. Các Hệ Số Sát Thương, Cung Nỏ, Hỏa Tiễn & Cạm Bẫy
- **Công thức sát thương chính thức:** KOEI chưa từng công bố công thức đóng; các hệ số đã xác nhận gồm:
  - **Tổng công (`一斉`, Chủ tướng Thống soái > 70):** **1,5×** mỗi đội `[SAN004s p.56]` *(đo SFC: 2 đội = 1,92×, 3 đội = 2,82×)*.
  - **Xung kích (`突撃`):** Luôn **bất lợi cho bên xung kích** (sức đánh bên xung kích ~0,60–0,64×, cả 2 bên tổn thất lớn, có thể giết/bắt tướng); nếu địch không tan, đội xung kích bị đẩy sang phía bên kia `[SAN004s p.56]` `[US-Manual]`.
  - **Kỹ năng binh chủng:** Bộ/Kỵ/Cung **+50%** (`1,5×`); Thủy chiến **300%** (`3,0×`); nhiều tướng cùng kỹ năng trong 1 đội nhân chồng `[SAN004s pp.114, 160]`.
  - **Dao động ngẫu nhiên:** `±20%` `[SNES/SFC]`.
  - **Cung nỏ & Khoảng cách (Đo SFC: 10.000 Nỏ bắn 10.000 Bộ binh):**
    - Khoảng cách `3 / 2 / 1` ô: mất **120 / 154 / 236 lính** (hệ số khoảng cách `1,0 / 1,3 / 2,0`; Nỏ mạnh `1,5×`; Liên nỏ `1,84–2,0×`).
    - **Tên lửa (`火矢`):** `~1,5–1,6×` sát thương; số lượt bắn mỗi trận theo Huấn luyện (`SAN004s p.61`): `0–15: 1` · `16–30: 2` · `31–45: 3` · `46–60: 4` · `61–75: 5` · `76–90: 6` · `91–100: 7` · `>100: 8`.
    - **Mưa tăng sức bắn tên:** Mưa `1,2×`, Mưa bão `1,8–2,0×` `[SNES/SFC]`.
  - **Lửa cháy (Đo SFC):** Bị đốt `−4%`; lửa lan vào giữa lượt `−4..11%`; đứng trong lửa `−35%` + `500` lính; đốt cháy cả lương thực; chỉ tắt khi trời mưa hoặc lặng gió `[SAN004s p.116]` `[SNES/SFC]`.
- **Cạm bẫy Dã chiến (`罠` — chỉ đặt được khi phe Thủ có Quân sư trong quân `[US-Manual]` `[SAN004s p.61]`):**
  - **Hố bẫy (`落とし穴`):** Trí lực Quân sư `90–93`: **2 hố** · `94–97`: **3 hố** · `98–99`: **4 hố** · `100`: **5 hố** (không hại quân mình; bản DOS có thể diệt >10.000 quân/hố).
  - **Rơm khô (`柴草`):** Cố định **7 bó** trên mọi bản đồ (không phụ thuộc Trí lực); đốt cháy lan toàn bộ các ô rơm nối liền (hại cả quân mình).
  - Phe Công có Quân sư dùng lệnh `Trap` (`罠`) để dò bẫy.

### 8.4. Đơn Đấu (`一騎討ち`), Bắt Tù Binh & Phán Xử Sau Trận
- **Đơn đấu tự động:** Không có lệnh điều khiển; ai cạn thanh thể lực trước thì thua `[US-Manual]`. **Võ lực (`武力`)** là yếu tố chính nhưng có chỉ số ẩn & may rủi (người chơi SFC đo thấy **Lữ Bố có ẩn +16 Võ lực, Triệu Vân +7 Võ lực**, Hoàng Trung tỉ lệ bắn cung truy kích 40–55%) `[SNES/SFC]`.
- **Hệ quả:** Hạ tướng duy nhất của đội → đội tan (lính nhập vào đội khác) `[SAN004s p.56]`. Chênh Võ lực lớn có thể chém chết đối thủ `[Windows/PC/WPK]`. Ngựa **Xích Thố / Đích Lư / Trảo Hoàng Phi Điện** đảm bảo rút lui an toàn `[SAN004s p.185]`.
- **Phán xử Tù binh (`[US-Manual]` `[Windows/PC/WPK p.25]`):**
  - Tướng thường: **Chiêu hàng (`登用`) / Thả (`解放`) / Giam (`捕虜`) / Chém (`斬首`)**. Toàn bộ bảo vật của tù binh tự động chuyển sang Quân chủ bắt giữ.
  - **Quân chủ địch bị bắt:** Còn thành để chạy → chỉ *Thả* hoặc *Chém*; không còn thành & không thuộc địa → *Chiêu / Thả / Chém*; không còn đường chạy nhưng còn thuộc địa → **chỉ được Chém** (nước địch chọn người kế vị; hết người = diệt vong).
  - Chuộc tù binh (`捕虜 / Swap`) trong cửa sổ ~6 tháng `[US-Manual]`.

---

## 9. Điều Kiện Thắng · Thua & Công Thức Chấm Điểm Cuối Ván (SNES ROM)

- **Thắng:** Chiếm toàn bộ **43 thành** của Trung Hoa (không giới hạn thời gian) `[US-Manual]` `[Windows/PC/WPK]`.
- **Thua:** Quân chủ chết mà không còn tướng kế vị (hoặc hết tướng); quân chủ chết tự nhiên chỉ sau tuổi **50** (trước 50 chỉ chết trong trận) `[US-Manual]` `[SNES/SFC]`.
- **Công thức Chấm điểm Quân chủ cuối ván (Giải mã trực tiếp từ ROM SNES `darkmoon2321` `[ROM/Data]`):**
  - **Xếp hạng:** `< 40` **Terrible** · `40–59` **Poor** · `60–79` **Average** · `≥ 80` **Superb**.
  - **Thời gian thống nhất (max +25):** `< 5 năm` (+25) · `< 10 năm` (+20) · `< 15 năm` (+15) · `< 20 năm` (+10) · `< 25 năm` (+5).
  - **Chất lượng thành trung bình** `avg(Nông + Đê + Thương + Kỹ + Dân tâm)` **(max +25):** `≥ 600` (+25) · `≥ 500` (+20) · `≥ 400` (+15) · `≥ 300` (+10) · `≥ 200` (+5).
  - **Thưởng thành tích (+5 mỗi mục):** Tổng quân `≥ 430.000` (4.300 đơn vị) · Tổng Xung xa + Phát thạch xa `≥ 7` · Tù binh `≥ 20` · Số tướng `≥ 120` · Trung thành bình quân `≥ 70`.
  - **Thưởng ẩn:** `+5` cho mỗi kỹ năng mới học được bởi 1 "tướng đặc biệt" cố định theo quân chủ (không tính Repair, Taunt, Lies). *(Còn một mức +20 trong mã ROM nhưng không thể đạt được khi chơi thường)*.

---

## 10. Bách Khoa Âm Nhạc & Hiệu Ứng: 25 BGM + 25 SFX

- **Nhà soạn nhạc:** **Jun Nagao (長生淳)**; đồng ghi nhận / chuyển soạn console & synth: **Kunio Kubota (久保田邦夫)** `[SNES/SFC]` `[Windows/PC/WPK]`.
- **Đĩa nhạc chính thức:** *KECH-1057* (Sound Ware giao hưởng, Dàn nhạc Giao hưởng Hungary thu tại Budapest 12/1993, 11 track) · *KECH-1075* (電脳電撃編 synth, 25 track) · *KECH-1079* (KOEI Original BGM Vol.12 nguồn âm SFC, 24 track ROTK IV) `[Windows/PC/WPK]` `[SNES/SFC]`.
- **Quy tắc chuyển nhạc cốt lõi:**
  - **Bản đồ chiến lược KHÔNG đổi theo mùa** (0 track theo mùa) mà đổi theo **quy mô thế lực** (5 bài: Lưu vong → Nhỏ → Vừa → Lớn → Hoàng Đế; mốc thực nghiệm SFC: ~2 thành sang `薫風`, 9–25 thành sang `翠漣`, Xưng Đế hoặc ~20–38 thành sang `蒼天`; đổi ngay khi chiếm thành) `[SNES/SFC]`.
  - **Dã chiến có 3 trạng thái động:** Cân bằng (`闘野`), Thắng thế (`炎馬`), Yếu thế (`暗河`), chuyển ngay trong trận tùy tương quan quân số `[SNES/SFC]`.

### 10.1. Danh Sách Đầy Đủ 25 Bản Nhạc BGM (`24 Cues Chính Thức + Duel Win / Staff Roll`) `[SNES/SFC]` `[PS1/Saturn]` `[ROM/Data]`

| # | Mã `AudioManager` | Tên Cue chính thức (KOEI) | Tên tác phẩm (Hán / Việt) | Cảnh phát | Saturn | SNES Rip | CD Vol.12 |
|---:|---|---|---|---|---:|---:|---:|
| 1 | `bgm_title` | オープニング | **天翔** (Thiên Tường) | Khai mạc / Title | 2:01 | 2:03 | 2:06 |
| 2 | `bgm_wandering` | メイン 放浪 | **流茫** (Lưu Mang) | Bản đồ Lưu vong / Menu chọn kịch bản | 3:28 | 3:14 | 1:50 |
| 3 | `bgm_map_small` | メイン1 | **決起** (Quật Khởi) | Bản đồ: Thế lực nhỏ (1 thành) | 3:44 | 3:07 | 3:14 |
| 4 | `bgm_map_medium` | メイン2 | **薫風** (Huân Phong) | Bản đồ: Thế lực vừa (~2–9 thành) | 2:38 | 2:17 | 1:33 |
| 5 | `bgm_map_large` | メイン3 | **翠漣** (Thúy Liên) | Bản đồ: Thế lực lớn (~10–25 thành) | 2:55 | 2:35 | 1:35 |
| 6 | `bgm_map_emperor` | メイン4 | **蒼天** (Thương Thiên) | Bản đồ: Hoàng Đế / Thế lực áp đảo | 3:05 | 1:55 | 2:03 |
| 7 | `bgm_battle` | HEX戦通常 | **闘野** (Đấu Dã) | Dã chiến: Thế cân bằng | 1:42 | 1:46 | 1:53 |
| 8 | `bgm_battle_winning` | HEX戦優勢 | **炎馬** (Viêm Mã) | Dã chiến: Đang thắng thế | 1:30 | 1:18 | 1:26 |
| 9 | `bgm_battle_losing` | HEX戦劣勢 | **暗河** (Ám Hà) | Dã chiến: Đang yếu thế | 2:35 | 2:02 | 1:14 |
| 10 | `bgm_naval` | HEX戦海戦 | **海神** (Hải Thần) | Thủy chiến (Xích Bích, Nhu Tu, Di Lăng) | 2:26 | 1:59 | 1:10 |
| 11 | `bgm_siege` | HEX戦攻城戦 | **龍砦** (Long Trại) | Công thành | 2:51 | 2:11 | 1:29 |
| 12 | `bgm_battle_won` | 勝利 | **勝利** (Thắng Lợi) | Jingle Thắng trận | 0:12 | 0:10 | 0:13 |
| 13 | `bgm_battle_lost` | 敗退 | **敗北** (Bại Bắc) | Jingle Thua trận | 0:10 | 0:08 | 0:11 |
| 14 | `bgm_duel` | 一騎討ち | **散華** (Tán Hoa) | Đơn đấu | 3:24 | 1:54 | 2:03 |
| 15 | `bgm_duel_won` | *(SNES riêng)* | **散華 (勝利)** (Khải Hoàn Đấu Tướng) | Jingle Thắng đơn đấu (4 giây trên SNES; Saturn thay bằng `CAST` Rock 3:25) | *(3:25 CAST)* | 0:04 | — |
| 16 | `bgm_council` | 評定 | **酔月** (Túy Nguyệt) | Nghị sự tháng 1 *(vắng trong rip SNES 20 bài)* | 1:26 | *—* | 0:58 |
| 17 | `bgm_recruit` | 人材登用 | **竹仙** (Trúc Tiên) | Chiêu mộ nhân tài | 1:15 | 1:10 | 0:44 |
| 18 | `bgm_diplomacy` | 外交 | **紫燕宮** (Tử Yến Cung) | Ngoại giao chư hầu | 2:00 | 2:03 | 1:12 |
| 19 | `bgm_tribe` | 蛮族外交 | **瑠璃城** (Lưu Ly Thành) | Ngoại giao Ngoại tộc *(vắng trong rip SNES)* | 1:01 | *—* | 0:43 |
| 20 | `bgm_diaochan` | 貂蝉 | **貂蝉** (Điêu Thuyền) | Sự kiện Điêu Thuyền *(vắng trong rip SNES)* | 3:09 | *—* | 1:56 |
| 21 | `bgm_event_good` | 良いイベント | **春陽** (Xuân Dương) | Điềm lành / Được mùa *(vắng trong rip SNES)* | 1:02 | *—* | 0:45 |
| 22 | `bgm_event_bad` | 悪いイベント | **凶夢** (Hung Mộng) | Tai ương / Thiên tai *(vắng trong rip SNES)* | 0:46 | *—* | 0:47 |
| 23 | `bgm_ruler_death` | 君主死亡 | **葬送** (Táng Tống) | Quân chủ băng hà | 1:23 | 1:26 | 1:02 |
| 24 | `bgm_pre_ending` | プレ・エンディング | **花宴** (Hoa Yến) | Khúc dạo kết thúc (Pre-Ending) | 1:11 | 1:08 | 0:52 |
| 25 | `bgm_ending` | エンディング | **光の地平** (Quang Chi Địa Bình) | Kết thúc thống nhất thiên hạ | 4:16 | 6:15 | 4:23 |

### 10.2. Danh Sách Đầy Đủ 25 Hiệu Ứng Âm Thanh SFX (`22 Loại · 25 Tệp AudioManager.SFX` + Tư Liệu Gốc) `[ROM/Data]` `[SNES/SFC]` `[PS1/Saturn]`

> **Tư liệu SFX bản gốc:** SNES có tiếng từ chối/hết tướng `ペッペブゥ` / `ぷっ`, tiếng vung kích đơn đấu; DOS có chuông báo động xâm lược; PS1 có tiếng hét đơn đấu `でやぁぁぁぁっ！`, tiếng gươm/rên khi giáp chiến, và sting nặng kèm phim lệnh; Win95 chuyển SFX sang WAV. Hệ thống `AudioManager.SFX` hiện hóa thành **25 tệp SFX** (gồm 3 biến thể `sword_1..3` + 2 biến thể `arrow_1..2` + 20 hiệu ứng độc lập):

| # | Enum / Tệp SFX | Âm lượng chuẩn | Ngữ cảnh kích hoạt |
|---:|---|---:|---|
| 1 | `sfx_click` | `0.11` | Bấm nút, chọn mục menu, xác nhận |
| 2 | `sfx_error` | `0.11` | Báo lỗi, hết tướng hành động, từ chối lệnh (tương ứng `ペッペブゥ` trên SFC) |
| 3 | `sfx_turn` | `0.27` | Qua tháng mới / chuyển lượt ngày trong trận |
| 4–6 | `sfx_sword_1`, `sfx_sword_2`, `sfx_sword_3` *(3 tệp)* | `0.27` | Giáp lá cà & giao kích đơn đấu (chọn ngẫu nhiên 1 trong 3 biến thể) |
| 7–8 | `sfx_arrow_1`, `sfx_arrow_2` *(2 tệp)* | `0.18` | Bắn cung nỏ / nỏ mạnh / liên nỏ (2 biến thể) |
| 9 | `sfx_fire` | `0.27` | Hỏa kế, tên lửa, lửa lan trên chiến trường & thuyền |
| 10 | `sfx_victory` | `0.33` | Thắng trận / phá cổng / hoàn thành mục tiêu lớn |
| 11 | `sfx_defeat` | `0.18` | Thua trận / rút lui thất bại |
| 12 | `sfx_charge` | `0.33` | Xung kích (`突撃`) |
| 13 | `sfx_gate` | `0.42` | Xung xa / Phát thạch xa / quân công đập cổng thành |
| 14 | `sfx_boulder` | `0.42` | Lăn đá (`落石`) từ tường thành hoặc đỉnh núi |
| 15 | `sfx_march` | `0.18` | Hành quân bộ binh di chuyển qua ô |
| 16 | `sfx_thunder` (`rain`) | `0.42` | Mưa bão & sét đánh Lạc Lôi (`落雷`) |
| 17 | `sfx_drum` | `0.27` | Trống trận khai chiến / Tổng công (`一斉`) |
| 18 | `sfx_plot` | `0.27` | Thi triển mưu kế thành công (Hỗn loạn, Đồng thảo, Liên hoàn, Cầu phong...) |
| 19 | `sfx_foiled` | `0.27` | Mưu kế thất bại / bị phát hiện / giáng chức / bãi chức |
| 20 | `sfx_rout` | `0.27` | Đội quân tan vỡ / đào ngũ / trở giáo |
| 21 | `sfx_climb` | `0.27` | Bắc thang leo tường thành / lên xuống cầu thang |
| 22 | `sfx_douse` | `0.27` | Dập lửa (`消火`) trên thuyền khi thủy chiến |
| 23 | `sfx_horse` | `0.27` | Kỵ binh di chuyển / phi ngựa ra trận đơn đấu |
| 24 | `sfx_oars` | `0.18` | Mái chèo di chuyển thuyền trong thủy chiến |
| 25 | `sfx_repair` | `0.27` | Bộ binh phe thủ vá cổng thành (`修復`) |

---

## 11. Bảng Đối Chiếu Độ Hoàn Thiện Hiện Tại (`v9.3.0`, 25/12/2026)

| # | Trụ cột Bách khoa KOEI 1995 | `ROTK-Gemini` App (`v9.3.0`) | `ROTK-Web` (`b2da879`) | Ghi chú |
|---:|---|---:|---:|---|
| 1 | Bản đồ 43 thành, 78 đường (156 hướng), 6 hồi gốc + 3 hồi WPK | **100%** | **95%** | App có đủ **9 kịch bản (6 gốc + 3 WPK S7/S8/S9)**; Web có đủ 6 hồi gốc |
| 2 | 455 tướng, 24 skill, tính cách, tuổi/thọ, Học Kỹ Năng | **99%** | **84%** | App có `trainSkill` (`修得 · 300v`) + 4 Dị nhân tăng thọ `+5/+10`; TODO sau: tắt chết già ở `Fictional` |
| 3 | Vòng lặp tháng, 4 mùa, thuế 1/7, dân trần 3M | **98%** | **88%** | Đủ thuế, mùa vụ, trần dân số, bỏ trốn tháng 1 |
| 4 | Nội chính trần `2000`, Thương nhân, 3 cấp nỏ, Thường trực | **98%** | **78%** | App chạy Thường trực đủ `P1..P8` Hotseat; Web hỗ trợ 3 cấp nỏ |
| 5 | Quân sự, Phó tướng, Tiếp tế 30 ngày, Hiệp đồng đa thành | **98%** | **82%** | App có Joint Attack Ngày 2; Web có phó tướng cộng dồn skill + chuyển pha bảo toàn phó tướng |
| 6 | Ngoại giao, Đồng minh, Chuộc tướng, Gián điệp, Lưu vong | **98%** | **85%** | Cả 2 bản đều có Lưu vong (`放浪`, 1 lượt/tháng) & Chuộc tướng |
| 7 | 4 Ngoại tộc (24 tướng), 8 Dị nhân, 24 Bảo vật, 6 Phẩm hàm, 15 Tước | **98%** | **85%** | Web đã nối đủ `visitSage` cho cả 8 Dị nhân |
| 8 | 4 Sự kiện lịch sử ẩn (Điêu Thuyền 3 bước, Đổng Trác, Hiến Đế, Xưng Đế) | **95%** | **65%** | App đầy đủ, chặn sự kiện ở `Fictional` |
| 9 | 43 Thành độc bản, 45 Chiến trường, 7 Ải, 3 Thủy chiến | **96%** | **72%** | App vẽ 43 thành độc bản + thang leo isometric chuẩn |
| 10 | Chiến thuật Dã chiến → Công thành, Sally-Out, Đơn đấu | **96%** | **85%** | Cả 2 bản đều có **2 pha Dã chiến → Công thành** & **Siege Gate Sally-Out** |
| 11 | Multi-Ruler Hotseat (`1–8`), Thắng/Thua, Kế vị, Chấm điểm SNES | **99%** | **82%** | App có Hotseat `1–8` người chơi (`court.humanFactionIds`), Web có AI đánh chiếm thành có chủ |
| 12 | Âm nhạc & SFX (25 BGM + 25 SFX) | **100%** | **95%** | Đủ 25 BGM + 25 SFX theo ngữ cảnh |
| — | **TỔNG ĐỘ CHUẨN KOEI 1995 (+WPK)** | **~98–99%** | **~85–88%** | App `193/0` self-test · Web `12/12` test (`1,312 expect()`) |
