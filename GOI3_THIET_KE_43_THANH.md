# Bản thiết kế Gói 3: Nâng cấp 43 thành, Đình, Tường, Màu thế lực & Sprite binh chủng theo 18 quy tắc

Nguồn đối chiếu chỉ đọc: `/Users/phile/Antigravity/ROTK-Claude` (ngày 24/12/2026). Áp dụng đích cho `/Users/phile/Antigravity/ROTK-Gemini`.

## 1. Cấu trúc `CastleSite` chuẩn
- Chuẩn hóa hướng cổng xuống dưới-phải (`mirrored == false` cho 22 thành, `true` cho 21 thành còn lại).
- **Khối cổng & tường:**
  - `forward: ClosedRange<Int>?` (`nil`, `5...9`, hoặc `4...10`).
  - `raised: ClosedRange<Int>?` (11 thành: `Nan Pi, Chang An, Xu Chang, Wan, Jian Ye, Wu, Xin Ye, Lu Jiang, Luo Yang, Jiang Ling, Chang Sha`).
  - `sideDepth`: `great ? 2.0 : (forward != nil ? 1.5 : width)`. `blockDepth = forward != nil ? sideDepth + 1.0 : sideDepth` (khối cổng nhô đều trước & sau).
  - `nearCut / farCut` đối xứng quanh tâm cổng `a = 508`:
    - Đình 2 tầng (`great`): `(191, 815)`.
    - `5...9` (đình 1 tầng hoặc không đình): `(231, 776)`.
    - `4...10` (không đình, bằng tường): `(122, 886)`.
- **Chiều cao tường & cổng:**
  - `extraCourses = imperial ? 6 : tallWall ? 3 : 0` (nối nguyên mạch vữa).
  - **8 thành tường cao gấp đôi cổng (`tallWalls`):** `Ping Yuan, Hong Nong, Pu Yang, Chen Liu, Xu Zhou, Shou Chun, Yong An, Jiang Zhou`.
  - **13 thành có đình (`halls`):**
    - 7 thành lớn ≥ 300k dân (đình 2 tầng `great`): `Luo Yang` (5 gian), `Chang An` (5 gian), `Xu Chang`, `Jian Ye`, `Xiang Yang`, `Jiang Ling`, `Cheng Du` (3 gian).
    - 6 thành nhỏ < 300k dân (đình 1 tầng 3 gian `smallHalls`): `Nan Pi, Wan, Xin Ye, Shang Yong, Chang Sha, Xia Bian`.
- **Bỏ kho lương & phủ đường trong thành**, khóa ô sau đình (`isHall`, gồm cả `(4, 5)`).

## 2. Thứ tự vẽ `CastlePainter` (2.5D) & `Battle3DView` (3D)
1. Lấp cổng phụ, co/giãn cổng chính quanh `x = 508.0`.
2. Rải nền cỏ/đất nện tinh khiết (tuyệt đối không lấy gạch tường lát đường).
3. Supersampling 2× (`2688×1512`) có Z-buffer `b`: nối 5 mạch vữa tối khi nâng tường, mặt thành sáng trơn, đá góc 2 bên trước khối cổng (`quoin`).
4. Lan can lỗ châu mai chừa chỗ bậc thang; bậc thang có lan can (`9` bậc thường, `12` bậc kinh đô) trên cạnh bên khối cổng; cầu thang nội thành đối xứng 2 bên cổng ở **cả 13 thành có đình**.
5. Downsample 2× → 1×, đặt đình (đã xóa thềm đá), bụi cây ép `y >= foot(x) + 24`, lật ngang nếu `mirrored`.
6. Trong `Battle3DView`, dựng 3 lưới mặt (`top/front/side`) cho từng `Block` dùng chung UV `CastleSite.screen(...)` và khóa ô sau đình.

## 3. Sprite binh chủng 8 người & kiểm màu thế lực
- 8 sprite bộ chiến (`squad_{infantry,crossbow,strong_crossbow,repeating_crossbow}[_back].png`): đội hình 2×4 đứng sát, bản `_back` nhìn từ sau lưng cho quân công; nỏ mạnh có bàn đạp chân, liên nỏ có hộp tên thẳng đứng.
- Nhuộm vải xanh dương theo màu thế lực (`Uniforms.dye`), chọn màu phụ nếu `coat.far(from: foe) < 0.30`.
- Nhãn đội đặt trên đầu, chữ `coat.ink`.
- Bài kiểm tự động khoảng cách màu trong `SelfTest.swift`: mọi cặp quân chủ cùng hồi `far >= 0.20` (màu gốc), `>= 0.25` (thực chiến sau màu phụ).

## 4. File cần chỉnh trong `/Users/phile/Antigravity/ROTK-Gemini`
- `Assets/Images/battle/siege_*_hd.png` & `sprites/{hall_great_1995,hall_small_1995,palace_1995,siege_ram_away_hd,squad_*}.png`.
- `Models/CastleSite.swift`, `Models/BattleGround.swift`, `UI/CastlePainter.swift`, `UI/Uniforms.swift` (mới).
- `UI/BattleView.swift`, `UI/Battle3DView.swift`, `UI/BattleModels.swift`, `Data/HistoricalDatabase.swift` (tách màu thế lực gần trùng), `SelfTest.swift`.
