# Lessons Learned & Troubleshooting Playbook — ROTK-Gemini (`v9.0.0`, macOS Native Swift / Metal)

Tài liệu tổng hợp toàn bộ các lỗi kỹ thuật, thẩm mỹ, UX và kiến trúc thực tế gặp phải từ `v1.0.0` đến `v9.0.0` cùng cách xử lý chuẩn để tái sử dụng cho các bản nâng cấp macOS và các bản fork đa nền tảng sau này.

---

## 1. SwiftUI macOS: Hit-Testing & Click Chuột / Trackpad bị nuốt

### Triệu chứng
- Trên bản đồ chiến lược (`ChinaMapView.swift`), nhấp chuột trái hoặc chạm trackpad vào các thành không chọn được thành, chỉ dùng được phím `L1/R1` hoặc tay cầm.

### Nguyên nhân gốc
1. **`TimelineView(.animation(...))` đè lên `ZStack`:** Dù `Canvas` bên trong có `.allowsHitTesting(false)`, bản thân `TimelineView` trên macOS SwiftUI vẫn chặn toàn bộ sự kiện chuột tới các lớp nằm dưới nó.
2. **`DragGesture(minimumDistance: 5)` cạnh tranh với `.onTapGesture`:** Trên trackpad MacBook, độ rung nhẹ 5px khi chạm sẽ kích hoạt kéo bản đồ thay vì chọn thành.
3. **Khối điều khiển zoom dùng `.frame(maxWidth: .infinity, maxHeight: .infinity)` trong `ZStack`:** Phủ khung tàng hình đè lên bản đồ.

### Cách xử lý chuẩn
- Gắn `.allowsHitTesting(false)` **trực tiếp lên `TimelineView(...)`**.
- Bọc từng nút thành bằng **`Button`** thật (`.buttonStyle(.plain)` + `.padding(6)` + `.contentShape(Rectangle())`).
- Chuyển các nút nổi góc màn hình sang `.overlay(alignment: .bottomLeading)` thay vì kéo giãn `VStack` trong `ZStack`.
- Đổi gesture kéo bản đồ sang `.simultaneousGesture(DragGesture(minimumDistance: 10))`.
- Bổ sung fallback **`SpatialTapGesture`** tự tính khoảng cách tới thành gần nhất (bán kính `42px / zoom`) để không bao giờ bị hụt click.

---

## 2. macOS CommandLineTools & `@State` Macro

### Triệu chứng
- Build bằng SwiftPM trên môi trường CommandLineTools macOS 27.3 thiếu `libSwiftUIMacros.dylib` dẫn tới lỗi biên dịch hoặc crash khi dùng `@State`.

### Cách xử lý chuẩn
- **Tuyệt đối không dùng `@State`** trong toàn bộ codebase SwiftUI; luôn gom UI state vào lớp `@MainActor private final class ...UIState: ObservableObject` với `@Published` và khởi tạo qua `@StateObject`.
- Kiểm soát tự động bằng `qa_macos_app.py` (`QA-01: 0 @State usages`).

---

## 3. Đồ họa Chiến trường: Bẫy "Ảnh tĩnh lệch lưới" vs Bẫy "Minecraft 3D"

### Triệu chứng
- **v4.x–v5.0:** Dùng 1 bức tranh AI perspective tĩnh làm nền công thành → phối cảnh ảnh không khớp toán học đẳng giác 2:1, quân đứng lệch cổng/tường.
- **v5.2:** Bỏ tranh nền, vẽ ô lưới phẳng có viền đen (`1995`) và dựng cung điện/cây/núi/lửa bằng `SCNBox` / `SCNPyramid` / `SCNCone` (`NEW+ 3D`) → nhìn như **Minecraft / sơ đồ lập trình viên**.

### Cách xử lý chuẩn — Kiến trúc HD-2D Painted Diorama
- **Khóa tọa độ 0.0 px** theo lưới logic 14×12 nhưng **bỏ hoàn toàn viền lưới đen**; mở rộng ô gạch `1.03×` (2.5D) và `1.01` flush (3D) để tường gạch, sân thành và đường đá liền mạch không khe hở.
- **Tách sprite vẽ tay RGBA trong suốt** (nền chroma-key `#FF00FF` + khử viền hồng despill) cho mọi vật thể hữu cơ & kiến trúc phức tạp: `palace_1995`, `granary_1995`, `tree_cluster_hd`, `mountain_crag_hd`, `siege_ram_hd`, `unit_red`, `unit_blue`, `duel_horsemen`.
- Dựng sprite làm **HD-2D billboard có bóng đổ mềm** trên nền địa hình 3D thật (tường cao, sân thành nâng cốt, lòng sông âm có bờ cát + mặt nước phản chiếu + sương mù chiều sâu).

---

## 4. Vật lý Quân sự 3D & Logic Bản đồ Chiến thuật

### Triệu chứng
- Quân đi xuyên vào móng tường thành, lội bộ qua sông sâu, bộ binh đứng dưới đất chém xuyên tường lên quân thủ trên mặt tường, và đạo quân Dã Chiến bị núi đá phía trước che khuất.

### Cách xử lý chuẩn
- **Tách 2 lớp tường thành vật lý:** `col == 5` là mặt tường đi được (`.wallTop`), `col == 6` là thân/móng tường đặc (`.wall`, cấm tuyệt đối mọi đơn vị trừ 2 cổng `(6, 7)` và `(6, 2)`).
- **Single Source of Truth cho Cao độ 3D (`GameModels.swift`):** `elevationTier` (`river -1 < plains/road/forest/bridge 0 < courtyard/castle/granary +1 < mountain +2 < wall/wallTop/gate +3`) và `worldHeight3D` dùng chung cho cả `BattleEngine` lẫn `Battle3DView`.
- **Luật quân sự thực tế:**
  - Cận chiến bị chặn khi `abs(atkElev - defElev) >= 2` (phải bắc thang `Climb` hoặc phá cổng `Gate`).
  - Cung thủ trên cao (`elev >= 2`) được `+1` tầm bắn; đánh từ trên cao xuống `+14%..+35%`, đánh ngược dốc `-10%..-25%`.
  - Hỏa công trong rừng rậm gây thêm `+50%` sát thương; sông sâu chỉ Thủy quân qua được.
  - AI dùng BFS trên địa hình đi được (`terrainDistanceMap`) thay vì khoảng cách Manhattan.
- **Chống che khuất tầm nhìn (Occlusion):** Vùng spawn Dã Chiến và các ô phía trước theo góc nhìn đẳng giác (`col+1`, `row+1`) luôn giữ trống núi cao.

---

## 5. Crash `Dictionary(uniqueKeysWithValues:)` trong Renderer

### Triệu chứng
- Crash `Fatal error: Duplicate values for key: IsoCoord(...)` khi 2 đơn vị tạm thời trùng tọa độ trong test hoặc chuyển trạng thái.

### Cách xử lý chuẩn
- Luôn dùng `Dictionary(pairs, uniquingKeysWith: { first, _ in first })` trong cả `BattleView.swift` và `Battle3DView.swift`.

---

## 6. Rò rỉ Trạng thái Save/Load & Thiếu Context Trận Phòng Thủ (Phát hiện qua `/gstack-review`)

### Triệu chứng
- Lưu và tải lại game làm mất toàn bộ `spiedCityIds`, `moleOfficerIds`, `delegatedCityIds` (hoặc làm rò rỉ dữ liệu từ chiến dịch trước sang ô lưu mới).
- Tướng địch đã mua chuộc làm nội ứng không kích hoạt được lệnh `Nội Ứng (Betray)` khi người chơi ở thế phòng thủ, và sau khi phản loạn thắng trận chưa tự chuyển phe trên bản đồ chiến lược.

### Cách xử lý chuẩn
- Mọi tập trạng thái chiến lược mới đều phải có trường `Optional` trong `CampaignSaveData` (đảm bảo tương thích ngược với file save cũ), được lưu trong `saveToSlot()`, reset/khôi phục trong `loadFromSlot()` và `startCampaign()`, và có bài test roundtrip tự động.
- Truyền đồng nhất `moleOfficerIds` vào cả `BattleEngine` tấn công (`launchInvasion`) lẫn phòng thủ (`endMonth`).
- Ghi nhận `defectedOfficerIds` trong `BattleOutcome` và chuyển chính thức tướng nội ứng về phe thắng trận trong `resolveBattleOutcome()`.

---

## 7. SwiftUI Layout, `ImageRenderer` & Giao diện Tiếng Việt Chuẩn

### Các lỗi đã xử lý
- **`Image.scaledToFill()` làm cắt thanh tiêu đề (`DuelView`):** Bọc ảnh nền trong `Color.clear.overlay { Image(...).resizable().scaledToFill() }.clipped()`.
- **`ScrollView(.horizontal)` bị xẹp trong `ImageRenderer`:** Dùng `HStack` kết hợp `.fixedSize(horizontal: true, vertical: false)` cho các nút lệnh chiến trường để không bị cắt chữ `...`.
- **Bảng nổi che bản đồ (`GameHUDView`):** Thêm nút thu gọn/mở rộng cho cả Bảng Thành và Thanh Quân Sư, co chiều cao danh sách tướng vừa khít số tướng thực tế.
- **Sương Mù Chiến Tranh (Fog of War) 1995:** Click vào mọi thành địch/vô chủ đều mở bảng thông tin công khai (*Chúa Công, Thái Thú, Dân số, Nông Vụ, Trị Thủy, Thương Mại, Dân Tâm, số Tướng*) và ẩn bí mật quân sự (*Vàng, Lương, Quân, Kỹ Thuật, chỉ số tướng*) thành `???` cho đến khi cử mật thám `Do Thám`.
- **Tiếng Việt Hán-Việt chuẩn:** Dùng đơn vị **Vạn (`V`)** cho dân số/quân số (`29 vạn`, `3,6V`); mở đủ 2 chữ cho chỉ số (*Thống Soái, Võ Lực, Trí Lực, Chính Trị, Mị Lực, Trung Nghĩa, Nhiệm Vụ, Nông Vụ, Trị Thủy, Thương Mại, Kỹ Thuật, Dân Tâm*); xóa sạch viết tắt tiếng Anh (`LDR/WAR/INT/POL/CHR/g/f/Thg`).
- **Đủ tranh minh họa riêng biệt:** 10/10 tranh Hán triều riêng cho toàn bộ 6 lệnh Nội Chính và 4 bảng lệnh còn lại (không dùng chung ảnh).
- **Tính trung thực nguồn so sánh:** Tách bạch tuyệt đối ảnh gốc 1995 (`Assets/Reference/`) với ảnh remaster macOS trong `docs/gui_comparison.html`.

---

## 8. Quy trình Khởi chạy & Kiểm thử Tự động
- **Tránh lỗi macOS `-600` khi khởi động lại app:** Luôn chèn `sleep 0.6` giữa `pkill -x ROTK4Mac` và `open ROTK.app`.
- **Cổng kiểm định trước mỗi lần phát hành:**
  1. `bash scripts/bundle_app.sh` (0 compiler warnings)
  2. `./ROTK-Gemini.app/Contents/MacOS/ROTK4Mac --self-test` (**161/161 PASS**)
  3. `./ROTK-Gemini.app/Contents/MacOS/ROTK4Mac --input-test` (**9/9 PASS**) & `--play-test /tmp/pt` (**6/6 PASS**)
  4. `python3 ~/.gemini/config/skills/macos-qa-tester/scripts/qa_macos_app.py .` (**10/10 PASS**)
  5. `./ROTK-Gemini.app/Contents/MacOS/ROTK4Mac --render-previews <dir>` + kiểm tra mắt thường các ảnh công thành, dã chiến, đấu tướng, bản đồ và hồ sơ tướng.

---

## 9. SceneKit PBR: `roughness` bị bỏ qua & đèn quá chói (v7.3)

### Triệu chứng
- Cảnh 3D trông như nhựa dù đã gán `roughness`/`metalness`; sau khi chuyển sang PBR thì đèn đuốc cổng thành làm cháy sáng cả mặt cỏ.

### Nguyên nhân gốc & cách xử lý
- `SCNMaterial.lightingModel` mặc định là Blinn — `roughness`, `metalness` và normal map vật lý **không có tác dụng** cho tới khi đặt `.physicallyBased`.
- Cường độ đèn PBR tính bằng lumen: đuốc/lửa chỉ cần cỡ chục (`12`–`90`), không phải hàng trăm như thời Blinn.
- Cảnh được dựng lại ở **mọi** lần cập nhật state → mọi texture thủ tục (normal map, ván gỗ, cổng, nước, trời) phải cache trong `Battle3DTextureLab`.

## 10. Tường thành "ngắn ngủn" — nhìn sai khác với luật chơi (v7.3)

### Triệu chứng
- Người chơi thấy tường kết thúc giữa đất trống ở mép bản đồ nên nghi quân tấn công vòng qua được.

### Thực tế & cách xử lý
- Luật chơi đã kín: tường (`col 6`) phủ cả 12 hàng, quân không thể rời lưới 14×12. Test mới dùng flood-fill trên `canEnterTile` chứng minh bộ binh, cung thủ, kỵ binh không vượt tường khi cổng còn nguyên.
- Phần nhìn thì sai: kéo dài tường, mặt thành và sân thành ra xa hai phía (chỉ là cảnh trang trí `scenery_wall_extension`, không thuộc `battle.tiles`), kết thúc bằng pháo đài góc chìm trong sương.

## 11. Cổng thành bị phá nhưng quân vẫn không vào được (v7.3)

### Triệu chứng
- Phá cổng xong, bộ binh/kỵ binh vẫn không tới được Phủ Thành (2,7) — chỉ còn cách bắc thang.

### Nguyên nhân gốc & cách xử lý
- Bản vá thị giác v7.2.0 ("không còn hố vuông sau cổng") biến ô `(5,7)`/`(5,2)` thành `.wallTop`; luật `canEnterTile` cấm quân tấn công dưới đất bước lên `.wallTop` → cổng thành vô dụng.
- Sửa: ô `.wallTop` đứng ngay sau cổng đã `gateHP == 0` cho quân tấn công đi qua ("hành lang cổng"). Hình ảnh giữ nguyên.
- Bài học: mọi bản vá hình ảnh chạm vào địa hình phải kèm test **đường đi** (flood-fill) chứ không chỉ test nhìn mắt.

## 12. Nhãn thành chồng nhau ở Trung Nguyên (v7.3)

### Triệu chứng
- Nhãn `Hứa Xương`, `Tân Dã`, `Uyển Thành`, `Trần Lưu`… đè lên nhau ở zoom mặc định; nhãn có kích thước ~110 px trong khi các thành cách nhau chỉ vài chục px.

### Cách xử lý
- `CityLabelLayout` đo chữ thật (`NSFont` serif đậm) và vị trí thật của 43 thành, thử lần lượt 8 vị trí quanh biểu tượng → nhãn gọn không có số quân → nhãn gọn thu nhỏ 84%. Biểu tượng thành luôn giữ nguyên toạ độ.
- Đo trước/sau trên 20 tổ hợp cỡ cửa sổ × zoom: 197 va chạm → 25 (0 ở cửa sổ thường với zoom ≥ 1.0). Cửa sổ nhỏ nhất (960×600) vẫn còn chật — đó là giới hạn hình học, không che giấu.

## 13. `ImageRenderer` không vẽ được điều khiển AppKit (v7.3)

### Triệu chứng
- Ảnh chụp màn Chọn Kịch Bản có 2 cột trống; màn Liệt Truyện có thanh vàng với biểu tượng cấm 🚫 (đó là `TextField`/`ScrollView` AppKit).

### Cách xử lý
- Chỉ khi chạy `--render-previews` (`\.isSnapshotRendering == true`) dùng bản thuần SwiftUI: `AdaptiveScroll`, `AdaptiveVStack`, `AdaptiveSearchField`. App thật vẫn dùng `ScrollView`/`LazyVStack`/`TextField`. Ghi rõ khi trình bày ảnh: ô tìm kiếm trong ảnh chụp là bản vẽ thay thế.

---

## 14. Chuyển từ tường 2 cổng sang 43 thành độc bản 1 cổng (`v8.5–v9.0`, thay thế mục 4 & 11 cũ)
- Mọi thành trong `SAN004s` (tr. 113–149) đều chỉ có **đúng 1 cổng ngoài** (`22` hướng Đông-Nam, `21` lật gương Tây-Nam), `13` thành có lầu canh trên mặt tường mở rộng, sân thành trũng thấp hơn tường với **2 cầu thang đá mặt trong** (từ sân lên tường mất trọn 1 ngày).
- Phá vỡ cổng thành duy nhất kích hoạt ngay **Quyết Chiến (`Final Stand`)** thay vì cho quân đi xuyên hành lang cổng cũ.

## 15. Engine đi trước UI & lỗi cắt cứng `.prefix(6)` (`v9.0.0` Design Critique)
- Khi thêm cơ chế sâu trong engine (`Ranks1995`, `giftTreasure`, `Tribes1995.targetCities`, `BowGrade` 3 cấp, `.manufacture` −50% vàng, `injuredMonths`), phải nối đủ control + nhãn hiển thị trong `CommandSheets.swift`, `CourtSheets.swift` và `Theme.swift` (`OfficerBioCard`), đồng thời dùng `AdaptiveScroll` thay vì `.prefix(6)` để không giấu mất tướng từ thứ 7 trở đi trong các thành lớn.

## 16. `Dictionary(uniqueKeysWithValues:)` crash với tên Hán tự trùng & Debug `-Onone` chậm
- Có nhiều tướng lịch sử trùng tên Hán tự (ví dụ `馬忠`) → luôn dùng `uniquingKeysWith: { first, _ in first }`.
- Hàm vẽ `CastlePainter.quilt` chạy `-Onone` Debug mất >120s → luôn chạy `--self-test` từ bản Release đóng gói qua `bash scripts/bundle_app.sh`.


---

## Quy tắc đọc tranh & dựng cảnh 5 bước (anh Phi chốt 24/12/2026)

1. **Nói một câu:** đây là cảnh gì, người chơi phải làm gì ở đây.
2. **Phân tầng chính / đỡ / phụ:** khi công thành, cái chính là **cổng, mặt tường và quân hai bên**. Cỏ, đá, cây, đuốc là phụ.
3. **Hiểu khối:** vật dùng để làm gì, dày cao bao nhiêu, mặt nào là mặt trên, cái gì che cái gì, ngoài khung ảnh còn gì, người đi lối nào.
4. **Phác khối trơn:** đặt cạnh ảnh gốc và đưa anh duyệt rồi mới thêm chi tiết.
5. **Thu nhỏ, làm mờ tranh:** cái chính vẫn phải nổi lên trước tiên.

> Hệ quả áp dụng ngay (24/12/2026): xóa triệt để Kho Lương (`.granary`, `granary_1995.png`, `granaryCaptured`) khỏi mọi bản đồ vì bản 1995 không có công trình/ô kho lương trong cảnh trận; thay bằng cơ chế **Đội giữ lương (`兵糧部隊`)** trong dã chiến.
