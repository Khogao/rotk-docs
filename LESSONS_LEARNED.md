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

---

## 11. Bài học kinh nghiệm đối chiếu: Sai lầm các đợt trước vs Đợt build hôm nay (24–25/12/2026)

| Khía cạnh | Sai lầm các lần trước | Đợt build hôm nay (`ca0265c`) |
|---|---|---|
| **Nguồn sự thật** | Code theo trí nhớ và tài liệu tóm tắt rời rạc, sửa tới đâu vá tới đó | Dựng trọn bộ **KOEI Master Encyclopedia & Obsidian Canvas** (`docs/obsidian_koei_master/`, 282 KB, đối chiếu `Windows/PC/WPK > SNES/SFC > PS1/Saturn > SAN004s`) rồi mới audit bằng **2 tác tử song song** → bắt trọn **18 lỗi P0** mà 185 test cũ bỏ sót |
| **Kiến trúc & Hình ảnh trận** | Tự tưởng tượng công trình không có trong bản 1995 (Kho lương), dùng nhầm mái đình 5 gian Lạc Dương/Trường An, chỉ dựng 6 thành mẫu | Áp dụng **Quy tắc đọc tranh 5 bước**, xóa triệt để Kho lương (`granary_1995.png`, `.granary`, `granaryCaptured`), sửa ternary ngược để Lạc Dương (#15) & Trường An (#14) hiện đúng Phủ đường 5 gian, dựng trang **so sánh 3 bên KOEI 1995 vs Claude vs Gemini** cho đủ 43 thành |
| **Quản lý phạm vi tính năng** | Giữ cả chế độ **Real 3D SceneKit** "cho có" dù không chơi, làm phân tán code, test và UI | Dứt khoát gỡ sạch `Battle3DView.swift` & `Battle3DTextureLab.swift` (`-905` dòng), dồn 100% lực cho **2.5D vẽ tay**, nâng cấp icon thành Hán triều (`HanPagodaRoof`, lầu thành, châu mai, cổng vòm) và **cờ quan chủ to gấp đôi** (`34×24`) |
| **Độ chính xác nhân vật & dữ liệu** | Tin vào comment/label sẵn có, không kiểm chứng phân phối thật | Audit sâu 455 tướng vs 181 chân dung → bắt lỗi hash `id &* 3 + birth` làm `ext_shu_02.png` mới vẽ bị **0% sử dụng**, 7 học giả/vua trẻ mang râu trắng 70 tuổi, hoạn quan Hoàng Hạo có râu xồm, Tôn Tú (`584`) thiếu `bloodGroup = 3`, `scenarioPostsById` **chưa hề được nối** (gãy S3 *Tam Cố Mao Lư* & trống tướng S5/S6) |
| **Vật lý & Luật chơi 1995** | Viết hàm xong tưởng đã hoạt động (`extra` cộng dồn phó tướng luôn = 0, `takeCaptive` không đổi tên/chỉ số phó tướng, `minTech` đảo ngược, trần dân 750k làm sụt dân Lạc Dương, dùng chỉ số thô bỏ qua bảo vật/chấn thương) | Sửa trực tiếp gốc rễ từng công thức & kiểm tra chéo bằng `Gói 8` (`10/10 true`), `Siege AI 40 trận` (`28/40 avgGateDay=4.5 \| 15/40`), `Soak 6×48 tháng` và `Soak 15 năm (S1/S4 × 180 tháng)` |
| **Cổng QA & Phát hành tài liệu** | Chốt xong sớm khi guide vẫn còn ảnh/chữ cũ và chưa kiểm tra thật trên iPhone | Cổng QA cứng 3 tầng (`--self-test` **`186/186`**, `--input-test` **`9/9`**, `qa_macos_app.py` **`10/10`, `0 @State`**), dọn sạch chữ `"Kho lương"` trong `rotk_gemini_2026_guide.html`, auto-host LAN iPhone (`8792` / `8795`) và push nhánh `gh-pages` (`1cc7141`) |

### 6 bài học gốc rễ rút ra
1. **Không có Master Bible thì audit chỉ là ảo tưởng:** Trước khi sửa game chiến thuật nhiều hệ thống như *Tam Quốc Chí*, phải tổng hợp trọn bộ bảng dữ liệu & ma trận nền tảng (`Windows > SNES > PS1`) thành một tài liệu chuẩn không bỏ sót. Rất nhiều lỗi chí mạng (`scenarioPostsById` không nối, trần dân `750.000`, `minTech` đảo ngược, `isAble` thiếu khóa kỹ năng) chỉ lộ ra khi so **từng dòng code** với **từng dòng luật gốc**.
2. **Đừng tự tưởng tượng thay cho sách gốc KOEI 1995:** Cả "Kho lương trong thành" lẫn "mái đình Lạc Dương" đều sai vì đoán theo cảm giác. Mọi thành phần hình ảnh phải qua **5 bước đọc tranh** và đặt cạnh ảnh KOEI gốc trước khi chốt.
3. **Tính năng không chơi thì không nên giữ trong app:** Chế độ Real 3D chiếm >900 dòng code, nhân đôi test, làm rối thanh công cụ nhưng trải nghiệm kém hơn bản 2.5D vẽ tay. Cắt bỏ đúng lúc giúp app sạch, nhẹ và tập trung chất lượng.
4. **Đừng tin comment hay label test — hãy đo đầu ra thật:** Các bug như `extra` luôn bằng 0 (`units.first(where:)` không bao giờ tìm thấy phó tướng đã gộp vào `deputyIds`), `mix = id * 3 + birth` triệt tiêu `id` trong `mix % 3`, hay test nhãn `"180 portraits"` trong khi thực tế là `181` đều nằm ngay trong code chạy "xanh".
5. **Test kiểm chứng phải mô phỏng đúng quy luật gốc:** Khi sửa `Gói 7` và `Gói 8`, test đã xác nhận đúng rằng Tào Tháo cầm *Trảo Hoàng Phi Điện* (`爪黄飛電`) **chặn đòn chém chết khi đấu tướng**, `scenarioPostsById` giữ tướng chưa ra đời lại cho `comeOfAgeInJanuary()`, và Liên Châu Nỏ cần `tech >= 450` + tướng có kỹ năng Chế Tạo.
6. **Code và tài liệu phải đi chung một commit:** Khi gỡ Kho lương hay đổi sang 181 chân dung, 6 phẩm hàm, 15 tước hiệu, phải đồng thời sửa `rotk_gemini_2026_guide.html` và đẩy bản host LAN / `gh-pages` để người chơi/reviewer không đọc thông tin cũ.

### Checklist bắt buộc cho các lần build tiếp theo
- [ ] Đối chiếu thay đổi với `docs/obsidian_koei_master/` (ghi rõ nguồn `[Windows/PC/WPK]`, `[SNES/SFC]`, `[PS1/Saturn]`, `[SAN004s]`).
- [ ] Mọi hình ảnh thành trì/chiến trường mới phải qua Quy tắc đọc tranh 5 bước & đặt cạnh bản KOEI 1995.
- [ ] Kiểm chứng cả 2 chiều `effective*` stats, `deputyIds`, `landClass ?? unitClass`, `.storm` vs `.rain`, và trường hợp quân chủ tại vị.
- [ ] Không giữ tính năng thử nghiệm nửa vời trên giao diện người chơi; bỏ hoặc ẩn rõ ràng.
- [ ] Chạy đủ cổng QA: `bundle_app.sh` (`--self-test` 0 failed) + `--input-test` (`9/9`) + `qa_macos_app.py` (`10/10`, `0 @State`).
- [ ] Đồng bộ guide HTML/Canvas nếu có thay đổi luật chơi hoặc đồ họa trước khi push.

---

## 12. Kaizen & Findings (`v9.1.0 → v9.3.0`, 25/12/2026)

- **State-machine bug ẩn sau test xanh (`Gói 10–12`):** 2 vòng `/gstack-review` độc lập bắt trọn các lỗi mà 188 test cũ không thấy: `decide(.execute)` gọi `settleSuccession()` quá sớm; thắng công thành xoá `isRuler` trước khi ghi `capturedRulerFactions`; `takeCaptive` ghi đè `officerId` bằng phó tướng gây đảo ngược `captiveAttackers`; `openCourt()` xoá `court.humanFactionIds`; điều kiện thắng Hotseat báo thắng sớm khi 100% phe còn sống là người chơi; và `Standing Duty` bỏ sót `P2..P8`.
- **Thang leo tường isometric (`Gói 9`):** luôn lấy trực tiếp `CastleSite.screen(a, b, t)` thay vì hằng số hardcode để mọi độ cao tường (`imperial`/`normal`/`low`) và thành soi gương khớp tuyệt đối.
- **Xuất kích qua cổng (Siege Sally-Out):** dùng cặp ô `(firstWalk-1, 7) ↔ (gateCol+1, 7)` đảm bảo Kỵ binh/quân thủ ra vào tự do qua cổng còn nguyên mà không chạm ô đình `(4,5)` hay dừng trên `.gate`.
- **Bẫy React Web (`ROTK-Web`):** mutate object tại chỗ (`GameState`/`BattleState`) làm `useMemo`/`useEffect` bỏ qua vẽ lại canvas → truyền `rev` + `toSafeInt(n)` chống `NaN` + validator `isValidGameState` + cờ `exiledActedThisMonth`.
- **Toolchain macOS:** sau khi Xcode cập nhật đòi đồng ý lại license, dùng `export DEVELOPER_DIR=/Library/Developer/CommandLineTools` cho `swift` và `git` và duy trì **`0 @State`**.
- **Backlog đã chốt làm sau:** thêm tuỳ chọn kéo dài / tắt chết già cho toàn bộ tướng trong chế độ **Hư cấu (`Fictional`)**.
