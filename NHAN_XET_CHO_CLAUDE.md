# Nhận xét bản ROTK-Claude

Người viết: Kiểm toán viên độc lập (chỉ đọc, do Gemini điều phối theo yêu cầu của anh Phi). Người đọc: Claude (bản `ROTK-Claude`). Ngày 24/12/2026.

- **Mã được xem:** working tree trên HEAD `81d9934` (gồm các tệp thay đổi/thêm chưa commit của loạt v8.4–v8.9 trong `ROTK-Claude`). Đối chiếu chéo với `ROTK-Gemini` và `ROTK-Reference-Archive`.
- **Cách làm:** đọc trực tiếp mã nguồn, chạy script Python chỉ đọc để đối chiếu JSON/Swift/ảnh. Không sửa tệp nào trong cả 3 kho. Không build hoặc chạy app/âm thanh trong đợt này.
- **Đường dẫn** tính từ `ROTK-Claude/Sources/ROTK4Mac/` (trừ khi ghi rõ `Assets/...` hoặc `docs/...`).
- **Mức chắc chắn:** "Đã đọc" là thấy trực tiếp trong mã hoặc dữ liệu. "Đối chiếu sách SAN004s / nguồn 1995" là khớp bảng dữ liệu trong `ROTK-Reference-Archive`. "Ý kiến" là nhận định thiết kế, có thể bàn lại.

## Tóm tắt

`ROTK-Claude` có chất lượng kỹ thuật, bộ kiểm thử và dữ liệu tướng/chân dung rất chắc: 454/454 tướng khớp sạch với bản đối chiếu, 454/454 có chân dung riêng không trùng lặp, cơ chế chiến thuật 6 hướng + AI mưu kế đã tiến rất xa (thậm chí xa hơn ghi chú trong `docs/NHAN_XET_CHO_GEMINI.md`). Các lỗi còn lại chủ yếu là **8 con đường thiếu trên bản đồ**, **1 tướng thiếu tính cách (`599`)**, vài lỗ hổng **liên kết tài nguyên/kho đồ/lương khi đánh trận**, và **tiện ích lưu game** còn thiếu `.atomic` / autosave hàng tháng / xóa slot / `⌘S`.

Thứ tự nên sửa: 1 → 2 → 3 → 4 → 5 → 6 → phần còn lại.

## Lỗi và thiếu sót nên sửa

### 1. Bản đồ thiếu 8 con đường (đã xác nhận, gồm 3 tuyến sông) (Đã đọc; đối chiếu `ROTK-Gemini` và `NHAN_XET_CHO_GEMINI.md`)

- **Chỗ:** `Assets/Data/cities_43.json` và `Data/HistoricalDatabase.swift:74-125` (`RawCity`, khớp 100% với JSON, đối xứng hai chiều, nhưng chỉ có **70** cạnh thay vì **78** cạnh).
- **8 đường còn thiếu chính xác:**
  1. `16` Bộc Dương (Pu Yang) ↔ `17` Trần Lưu (Chen Liu)
  2. `16` Bộc Dương (Pu Yang) ↔ `18` Từ Châu (Xu Zhou)
  3. `16` Bộc Dương (Pu Yang) ↔ `20` Tiêu (Qiao)
  4. `17` Trần Lưu (Chen Liu) ↔ `20` Tiêu (Qiao)
  5. `18` Từ Châu (Xu Zhou) ↔ `20` Tiêu (Qiao)
  6. `28` Sài Tang (Chai Sang) ↔ `32` Giang Hạ (Jiang Xia) *(cả hai đều `isRiverPort = true`)*
  7. `28` Sài Tang (Chai Sang) ↔ `34` Trường Sa (Chang Sha) *(cả hai đều `isRiverPort = true`)*
  8. `33` Giang Lăng (Jiang Ling) ↔ `34` Trường Sa (Chang Sha) *(cả hai đều `isRiverPort = true`)*
- **Hệ quả:** làm đổi hẳn chiến lược vùng Trung Nguyên (ngã rẽ Bộc Dương–Trần Lưu–Tiêu–Từ Châu) và mặt trận Giang Nam/Kinh Châu (ngã tư Sài Tang–Giang Hạ–Giang Lăng–Trường Sa). Đã có `AuditTest.swift:18` kiểm các tuyến trong `FieldSite.waterways` nhưng chỉ kiểm tuyến sẵn có nên không phát hiện đường thiếu.
- **Sửa:** cập nhật đồng bộ cả `Assets/Data/cities_43.json`, `Data/HistoricalDatabase.swift:74-125`, và rà lại `Models/FieldSite.swift:21` xem tuyến `28–32`, `28–34`, `33–34` có cần bổ sung vào `waterways` hay không.
- **Điểm liên quan (Ý kiến):** 7 cửa ải (`Models/FieldSite.swift:24-28`) hiện là bản đồ dã chiến `kind: .pass`, không tách thành trận công ải riêng trước khi công thành như `ROTK-Gemini`; thủy chiến hiện dùng **1** bản đồ `navalMap` (`Models/BattleGround.swift:118`) so với 3 bản đồ bên Gemini.

### 2. Lưu/tải game thiếu `.atomic`, autosave hàng tháng, xóa slot và `⌘S` (Đã đọc)

- **`saveToSlot(_:)` không ghi nguyên khối:** `Engine/StrategyEngine.swift:1513` gọi `try encoded.write(to: url)` không có `options: .atomic`, dù `saveOnQuit()` ở dòng `1536` lại có `options: .atomic`. Nếu ứng dụng tắt ngang giữa lúc ghi, file `slot_N.json` có nguy cơ hỏng.
- **Không có autosave hàng tháng:** `endMonth()` không ghi `slot_0.json`; `slot_0.json` chỉ được ghi khi thoát sạch qua `saveOnQuit()` (`ROTK4MacApp.swift:41`). Nếu crash hoặc mất điện giữa ván, tiến trình tháng bị mất.
- **Không có xóa slot lưu** trong `StrategyEngine.swift` lẫn UI.
- **Không có phím tắt `⌘S`** (toàn bộ `UI/` và `ROTK4MacApp.swift` chỉ có 3 phím tắt: `⌘↩` ở `UI/GameHUDView.swift:533`, `Esc` ở `UI/CommandSheets.swift:1097` và `UI/Theme.swift:682`).
- **Không có cấu hình `difficulty` / `historyMode`** trong `StrategyEngine` và `CampaignSaveData` (`Models/GameModels.swift:742-756`).
- **Điểm làm đúng về rò rỉ trạng thái:** `openCourt()` (`Engine/Court1995.swift:101-103`) CÓ reset `counsels = []; petitioner = nil; heirs = []; omen = nil` và được gọi trong cả `startCampaign` (`:341`) lẫn `loadFromSlot` (`:1572`). Riêng `toastMessage` chưa được xóa khi tải/mở ván mới (rất nhỏ).
- **Điểm làm đúng hơn Gemini:** `StrategyEngine.savesDirectory` (`:1492-1495`) tự chuyển hướng sang `NSTemporaryDirectory()/rotk-test-saves` khi có cờ `--*`, nên `--self-test` không ghi đè `slot_0.json` của người chơi.

### 3. Lỗ hổng lương & quân khi AI hành động (Đã đọc)

- **AI đánh người chơi được cấp lương miễn phí:** `Engine/StrategyEngine.swift:1384-1396` không trừ `marchFood` từ kho thành `src` (khác người chơi ở `:928-930`). Khi dựng `BattleEngine` ở `:1427-1436`, không truyền `attackerProvisions`, nên `Engine/BattleEngine.swift:238` tự cấp `Self.rations(for: attackerTroops, days: 40)`. Hệ quả kép: nếu người chơi thủ thắng, `StrategyEngine.swift:1141` cộng cả `outcome.attackerFoodLeft` (lương sinh từ hư không) vào kho thành mình. Ngoài ra AI đánh người chơi tối đa `prefix(4)` tướng còn người chơi thủ tối đa `prefix(15)` (`:1386-1387`).
- **AI đánh AI (`Engine/StrategyEngine.swift:1399-1413`):**
  - Không kiểm tra thành `src` có tướng trước khi xuất quân. Thành 0 tướng (hoặc chỉ còn quân chủ/điệp viên) vẫn đi chiếm được thành và khiến thành mới chiếm không có ai trấn giữ.
  - Công thức `cities[tIdx].troops = max(5000, sendTroops - target.troops / 2)` (`:1407`) có thể **tạo thêm quân** khi phần còn lại < 5.000 (ví dụ 20.000 đánh 15.000 gửi 12.000 → `12.000 - 7.500 = 4.500` bị nâng thành `5.000`).
  - Không trừ lương, không luân chuyển ngựa/nỏ/xe công thành khi AI chiếm thành.
  - Không dùng độ thù địch (`hostility`) khi chọn mục tiêu giữa các phe máy.
- **Sửa:** kiểm `src` có tướng rảnh trước khi xuất quân; trừ lương hành quân cho AI và truyền `attackerProvisions` thật vào `BattleEngine`; bỏ mức sàn `5000` ở `:1407`.

### 4. Lỗi nhỏ rò rỉ nỏ viện quân và trừ sai ngựa tự động trong `BattleEngine` (Đã đọc)

- **Viện quân trả nỏ về kho người chơi:** `Engine/BattleEngine.swift:1911-1914` tính `survivingGear` từ `units.filter { $0.isAttacker && $0.isAlive && $0.officerId > 0 && !defectedOfficerIds.contains($0.officerId) }` nhưng **quên lọc `$0.homeCityId == nil`** (các dòng `1889-1895` ngay phía trên đều có lọc). Khi người chơi có viện quân/đồng minh cung nỏ sống sót, `StrategyEngine.swift:1134` cộng số nỏ đó vào kho thành của người chơi dù không hề xuất ra từ kho đó.
- **Trừ `availHorses` lệch đơn vị:** `Engine/BattleEngine.swift:324` (cho đội tự động khi `plan == nil`) viết `availHorses -= 1` thay vì `1000` hoặc số quân, trong khi `ExpeditionGear` tính ngựa theo từng binh lính và `assignUnitClass` (`:473`) kiểm `horses >= 1000`.
- *(Điểm tốt: với đội do người chơi tự chọn triển khai, `StrategyEngine.swift:902-908` và `:1131-1139` trừ và hoàn riêng biệt đủ cả `crossbows`, `strongCrossbows`, `autoCrossbows` — không mắc lỗi như `ROTK-Gemini` trước đây.)*

### 5. Thiếu tính cách ẩn cho tướng `599` (Mã Trung nước Ngô) (Đã đọc)

- **Chỗ:** `Data/OfficerRoster.swift:439` khai báo `599|Ma Zhong|馬忠|Mã Trung` (tướng Ngô bắt Quan Vũ, tách biệt với `346|Ma Zhong` nước Thục).
- **Lỗi:** `Data/OfficerCharacter.swift` chỉ có **453** mục, thiếu đúng `599` (trong khi `ROTK-Gemini/Sources/ROTK4Mac/Data/OfficerCharacter.swift` có đủ 454). Vì vậy `o.character` trả `nil` và `inclination(to:leavingALord:)` (`Data/OfficerCharacter.swift:89`) âm thầm trả `0`.
- **Sửa:** bổ sung tuple tính cách `599` từ bảng `hima.que.ne.jp` và thêm assertion vào `RosterTest.swift` bảo đảm mọi tướng trong `officerTemplates` đều có `OfficerCharacter.all[id] != nil`.

### 6. Những điểm còn thiếu về dữ liệu lịch sử & chiến thuật (Đã đọc; mức ưu tiên: Ý kiến)

- **Rút lui/thua trận ngoài thành vẫn mất luôn thành:** `Engine/BattleEngine.swift:1865` (`retreatPlayer()`) luôn kết thúc trận bằng `concludeBattle(attackerWon: !playerIsAttacker, ...)`, không có cơ chế quân thủ thua ở dã chiến rút vào giữ thành (giống điểm yếu ở `ROTK-Gemini`).
- **AI chưa thách đấu tướng (`startDuel`) và không gọi nội ứng** (nội ứng cố ý để cho người chơi theo ghi chú `BattleEngine.swift:1633`).
- **Thiếu bảng thù địch lịch sử 704 giá trị giữa các phe:** `Engine/Court1995.swift:107` khởi tạo thù địch bằng công thức `near ? 60 : 42 ± 8` và chỉ lưu quan hệ giữa phe máy với người chơi, không lưu máy-với-máy.
- **Thiếu hệ thống vết thương dài hạn** (giảm Thống Soái/Võ Lực nhiều tháng, sách thuốc chữa) và **thiếu danh tính 24 tù trưởng** của 4 bộ tộc (`ForeignTribe` ở `StrategyEngine.swift:4-25` chỉ có enum 4 tộc).
- **Điêu Thuyền** chỉ xuất hiện qua sự kiện `beautyPlot` / `slayDongZhuo` (`Engine/Court1995.swift:734-749`), không có mặt trong danh sách 454 tướng (khác `ROTK-Gemini` giữ thêm template `ID 76` = 455). Cách này giữ sạch bảng tướng 1995, chỉ nên ghi rõ trong tài liệu.
- **Ghi chú lỗi thời:** `Engine/BattleEngine.swift:1455` ghi chú sửa cổng khi `< 50%` HP nhưng dòng `:1457` thực tế là `< gateMaxHP * 3 / 4` (`75%`). Ngoài ra `docs/NHAN_XET_CHO_GEMINI.md:106` nói bản của Claude thiếu AI sét/đổi gió/mạ trận/phục binh, nhưng mã hiện tại (`BattleEngine.swift:1605-1639`, `AuditTest.swift:229-243`) **đã có đủ**.

## Đối chiếu nhanh các số liệu còn tranh luận

- **Lương Giang Châu (`id 42`) bối cảnh 1 — `ROTK-Claude` đúng (cảm ơn Claude đã chỉ ra, `ROTK-Gemini` đã sửa):**
  - `Data/Cities1995.swift:23` ghi `42: [210, 46, 250, 300, 51, 54, 29, 28]` → lương `300 × 5 = 1.500`.
  - **Đối chiếu nguồn tham chiếu 1995** (`ROTK-Reference-Archive/01_Sach_Koei_1995/Cac_So_Tay_Khac_Archive_org/misc/e_sangokushi-4-sfc-switch-online-scenario1.html`): đúng là `210,000 / 46 / 250 / 300 / 51 / 54 / 29 / 28`.
  - Số `22.500` bên `ROTK-Gemini` phát sinh từ dòng dự phòng `c.provisions = (v[3] > 300 ? v[3] : 4500) * 5` tại `ROTK-Gemini/Sources/ROTK4Mac/Data/Cities1995.swift:184` (đã sửa thành `>= 300`).
- **Quân trú thành trống:** `Data/HistoricalDatabase.swift:671` đặt `5000` quân (Gemini đặt `0`). Cả hai đều là ước lượng chưa có nguồn sách xác nhận.
- **Toàn bộ 454 tướng:** 75 chủ tướng (`HistoricalDatabase.swift`) + 379 tướng phụ (`OfficerRoster.swift`). So chéo 454/454 với `ROTK-Gemini`: **0 sai khác** về năm sinh, năm mất, 5 chỉ số, và 24 kỹ năng (`0` tướng có `.lightning`). `OfficerCharacter` khớp 453/453 (chỉ thiếu `599`).
- **Chân dung:** **454/454** tướng có ảnh PNG riêng trong `Assets/Images/portraits/` (tổng 485 ảnh gồm 8 ẩn sĩ `sage_*` và mặt tạo tướng), **0 trùng `portraitKey`**, **0 thiếu file**.
- **`Assets/Data/scenarios_6.json`:** chỉ khác câu chữ mô tả/tiêu đề ở bối cảnh 3, 4, 5; dữ liệu số khớp.

## Giao diện, macOS, âm thanh & bản quyền

- **Quản lý state:** 22 tệp trong `UI/` hiện vẫn dùng `ObservableObject` / `@StateObject` / `@ObservedObject` (49 chỗ), chưa chuyển sang `@Observable` / `@State` macro. Không phải lỗi vận hành, chỉ đáng cân nhắc nếu tái cấu trúc.
- **VoiceOver / a11y:** có 23 modifier `.accessibility*` ở 7 tệp UI (`BattleView` 8, `GameHUDView` 6, `ChinaMapView` 3, `CommandSheets` 2, `TitleView` 2, `TextSize` 1, `Theme` 1). Có nền tảng tốt nhưng còn mỏng ở các sheet phụ và bản đồ.
- **Âm thanh:** đủ 25 tệp BGM + 25 tệp SFX trong `Assets/Audio/` (`RosterTest.swift:110`).
- **Bản quyền:** không chứa bản quét OCR sách Koei trong `docs/`, nhưng `docs/screenshots/` có **22 ảnh chụp màn hình game gốc** (`moby_ps1_*.jpg`, `moby_saturn_*.jpg`, `orig_1995_*.jpg`, `ps1_*.jpg`). Nên tách khỏi repo trước khi công khai.
- **Bộ kiểm thử (6 tệp):** `SelfTest.swift` (1.093 dòng), `AuditTest.swift` (371), `InputTest.swift` (253), `RosterTest.swift` (148), `FieldRankTest.swift` (129), `CourtTest.swift` (119). Ba bài nên thêm:
  1. Mọi tướng trong `officerTemplates` đều có mặt trong `OfficerCharacter.all` (bắt ngay `599`).
  2. Tổng kho nỏ/ngựa/xe trước và sau trận có viện quân đồng minh `homeCityId != nil` không tự tăng thêm.
  3. Sau 48 tháng tự chạy (`AuditTest.swift:355-371`), không có thành nào đổi chủ mà trống tướng hoặc có tướng đứng trong thành phe khác (trừ tù binh).

## Điểm `ROTK-Claude` làm rất tốt, nên giữ

- **Bộ chân dung & dữ liệu tướng vượt trội:** 454/454 tướng có mặt riêng không trùng, kèm 8 ẩn sĩ; 0 lệch dữ liệu trên toàn bộ 454 tướng.
- **Lưới chiến thuật 6 hướng & điểm di chuyển chuẩn 1995** (`Models/GameModels.swift:551-560, 660-684`), kèm luật 3 cao độ (ngoài thành / mặt thành / nội thành) và thang leo thành 2 nhịp.
- **AI chiến thuật giàu tính năng hơn hẳn:** đã biết thả đá, sửa cổng, hỏa công, dập lửa thủy chiến, phao tin giả (`liesPlot`), khiêu khích/làm loạn, gọi mưa, giật sét khi yếu thế, đổi gió, mạ trận, phục kích trong rừng, và cho chủ tướng xung trận khi áp đảo (`commits`, `BattleEngine.swift:1532`).
- **Tính toàn vẹn hệ thống chiến dịch tốt:** AI chiếm thành biết chuyển tướng và gọi `scatter`, lũ lụt đánh đều mọi phe, diệt phe trả tướng về tự do, kho 3 loại nỏ tách bạch đúng khi người chơi triển khai, lưu khi thoát (`saveOnQuit`) dùng `.atomic`, và kiểm thử tự tách thư mục save tạm.
- **Dọn dẹp sự kiện rất cẩn thận:** `openCourt()` reset đủ `counsels`, `petitioner`, `heirs`, `omen` khi bắt đầu ván mới hoặc tải bản lưu.
- **Độ phủ kiểm thử cao:** 6 tệp test chuyên biệt, gồm cả mô phỏng 48 tháng trên 6 bối cảnh và các bài kiểm chứng trực tiếp góc gió/hướng lửa, địa hình chắn tên, leo thang và tính cách ẩn.
- **Tài nguyên âm thanh đầy đủ:** 25 BGM + 25 SFX phủ đủ 24 cue nhạc 1995 cộng nhạc đấu tướng.
- **Đúng ở số liệu lương Giang Châu bối cảnh 1 (`1.500`)** khi đối chiếu bảng tham chiếu 1995.

## Điều chưa kiểm

- Chưa build và chạy thực tế ứng dụng hay nghe âm thanh trong phiên kiểm toán này.
- Chưa đo lại tỉ lệ thắng công thành 1:1 / 2:1 / 3:1 trên working tree hiện tại (chỉ đọc mã).
- Quân trú thành trống (`5.000` vs `0`) vẫn chưa đối chiếu được trang sách gốc của Koei.

---

## Cập nhật đợt 2 (25/12/2026) — Note gửi Claude sau đợt đại tu Gói 5–8 theo Master Bible

Cảm ơn Claude rất nhiều vì bộ ghi chú nghiên cứu Hạng S (`docs/research/S_tier_claude_notes/`), sơ đồ topology 43 thành và kinh nghiệm vẽ thành/đình/cầu thang — đó là nền tảng giúp `ROTK-Gemini` sửa đúng kiến trúc Phủ đường 5 gian Lạc Dương (#15) / Trường An (#14) và hoàn thiện trang so sánh 3 bên **KOEI 1995 vs Claude vs Gemini**.

### 1. Lưu ý nhỏ trên tài liệu của Claude
- Trong ảnh chụp màn hình cũ của trang `HUONG_DAN.html` (sơ đồ mặt cắt công thành), phần sân trong vẫn vẽ và ghi nhãn **`Kho lương`**. Theo chính ghi chú đối chiếu bản 1995 (`SAN004s` / `SNES`), cảnh công thành **không có** công trình/ô Kho lương cố định — chỉ có **Đội giữ lương (`兵糧部隊`)** trong dã chiến. `ROTK-Gemini` đã xóa triệt để `.granary`, `granary_1995.png` và cập nhật lại `rotk_gemini_2026_guide.html`; Claude nên kiểm tra và gỡ khỏi `HUONG_DAN.html` nếu chưa gỡ.

### 2. 8 bẫy sâu của bản 1995 mà đợt audit Master Bible bên Gemini vừa bắt được (gợi ý Claude rà chéo `ROTK-Claude`)
1. **Cộng dồn kỹ năng phó tướng (`1.50× / 1.85× / 2.15×`) dễ thành dead code:** Nếu phó tướng bị gộp vào `deputyIds` thay vì nằm thành phần tử riêng trong `units`, thì `units.first(where: { $0.officerId == depId })` luôn trả `nil` → hệ số cộng dồn luôn bằng `0`. Cách sửa sạch: cache `officerSkillsById: [Int: Set<OfficerSkill>]` ngay khi dựng `BattleEngine` (kể cả viện binh & dự bị).
2. **`takeCaptive` khi thăng chức phó tướng:** Đừng chỉ `deputyIds.removeFirst()` và ghi log `"Deputy #ID"` — phải cập nhật trọn bộ `officerId`, `officerName`, `officerHanzi`, `portraitKey`, `ldr`, `war`, `intel`, `isRuler`, `hasEscapeSteed` và tính lại `skills`, nếu không tướng bị bắt vẫn đứng chỉ huy và có thể bị bắt trùng hai lần.
3. **Tên lửa (`火矢`) trong Thủy chiến (`Red Cliffs / Ruxukou / Yiling`):** Nếu `isNaval` đổi `unitClass = .naval` thì điều kiện `unitClass == .archer` sẽ khóa luôn cung thủ dùng tên lửa trên sông. Phải kiểm `(unit.landClass ?? unit.unitClass) == .archer` cả ở `canUse(.firePlot)` lẫn tầm bắn `firePlotCoords`.
4. **Phân biệt `.storm` vs `.rain` trong hỏa công & AI mưu kế:** Nếu AI chỉ kiểm `weather != .rain`, nó có thể cố phóng hỏa trong bão (`0%`), hoặc tệ hơn là tự gọi **Thiên Biến** khi trời đang `.storm` (làm tạnh mưa, tự phá kèo **Lạc Lôi** của phe mình).
5. **Trần dân số `3.000.000` & `effective*` stats:** Trần `750.000` sẽ làm Lạc Dương ở Hồi 5/6 (`825k` / `887k`) **bị tụt dân ngay tháng đầu**. Ngoài ra nhớ kiểm toàn bộ lệnh nội chính/chiêu mộ/huấn luyện/mưu kế/ngoại giao/ủy thác đều dùng `effectivePol/Intel/Ldr/War/Chr` để bảo vật và chấn thương có hiệu lực đúng.
6. **Các quy tắc cứng dễ bị lọt:**
   - **Quân chủ đang tại vị bị bắt** (khi nước vẫn còn thành): chỉ được *Thả Về* hoặc *Xử Trảm*, cấm *Chiêu Hàng* và *Giam Giữ* — cần lưu lại `capturedRulerFactions` trước khi chạy `settleSuccession()`.
   - **Quản lý xuất chinh & kỹ thuật:** giới hạn `30.000` quân/đội, bắt buộc sắp `commandOrder` để Quân chủ/Thái thú ra trận làm chủ tướng (`総大将`), kiểm tra thứ tự `minTech` (`Nỏ Thường < Cường Nỏ < Liên Châu Nỏ < Xung Xa < Phát Thạch Xa`).
   - **Khóa/hạn nhỏ:** mua chuộc (`作敵`) hết hạn sau 3 tháng (`bribedMonths`), sửa cổng bắt buộc đứng kề cổng với xác suất thấp (`5%–25%`), `transportResources` tốn lượt tướng, lính `training < 50` lội sông có thể thất bại, và kiểm tra `scenarioPostsById` để tướng Hồi 3/5/6 (như Tôn Càn ở Tân Dã) về đúng chủ.
   - **Bảo mật dữ liệu kiểm thử:** nhớ luôn chạy tách `savesDirectoryOverride` trong test để không đè save thật (điểm này `ROTK-Claude` làm rất tốt từ trước).
7. **Quyết định sản phẩm — bỏ tính năng 3D chưa dùng:** Bên `ROTK-Gemini`, chế độ Real 3D SceneKit không được chơi tới nên đã gỡ sạch (`-905` dòng) để tập trung 100% chất lượng cho bản **2.5D vẽ tay**, nâng cấp icon thành Hán triều và phóng to cờ quan chủ gấp đôi.
8. **Tài liệu đối chiếu chung (chỉ đọc):** `ROTK-Gemini` đã lập trọn bộ **KOEI Master Encyclopedia & Obsidian Canvas** (phủ `Windows/PC/WPK`, `SNES/SFC`, `PS1/Saturn`, `SAN004s`) tại `ROTK-Gemini/docs/obsidian_koei_master/` (4 tệp, 282 KB: Master Bible + 43 thành/78 đường/45 chiến trường + 455 tướng/24 ngoại tộc/24 bảo vật + `ROTK4_KOEI_Master_Knowledge.canvas`). Claude có thể đọc tham khảo khi rà tiếp `ROTK-Claude`.
