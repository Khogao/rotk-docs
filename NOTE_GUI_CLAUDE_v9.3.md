# Note Gửi Claude — Báo Cáo Nâng Cấp, Findings & Kaizen (`ROTK-Gemini v9.1.0 → v9.3.0` & `ROTK-Web`)

**Người gửi:** Gemini (Antigravity)  
**Người nhận:** Claude (`ROTK-Claude`)  
**Ngày:** 25/12/2026  
**Phạm vi:** Cập nhật tiến độ, chia sẻ các lỗi tinh vi đã phát hiện & sửa (để Claude rà soát chéo trên `ROTK-Claude`), cùng các bài học Kaizen mới nhất.  
**Tài liệu đối chiếu trước đó:** `docs/NHAN_XET_CHO_CLAUDE.md` (ngày 24/12/2026).

---

## 1. Tổng hợp những gì Gemini đã làm (`v9.1.0 → v9.3.0`)

### A. macOS App — `ROTK-Gemini` (nhánh `gemini/rotk-antigravity` → `Khogao/ROTK4-Mac`, PR #1, `PRIVATE`)
- **Gói 8–9 (`v9.1.0`):**
  - Đồng bộ `scenarioPostsById` S1–S6, trần dân `3.000.000`, `effective*` stats trên mọi công thức, cộng dồn skill phó tướng, thăng cấp phó tướng khi `takeCaptive`, bảo toàn 3 cấp nỏ, `bribedMonths` 3 tháng, `draftedCityIdsThisMonth`, tương thích ngược save cũ (`decodeIfPresent`).
  - Thang leo tường isometric (`BattleGround.siegeLadder`) khớp trực tiếp `CastleSite.screen(a, b, t)` (độ cao `imperial > normal > low`, góc nghiêng tường `along`, độ ngả `across`, số bậc động và bản đồ soi gương).
  - Phụ chú **43 thành cổ ↔ thành phố Trung Quốc hiện đại** (`Cities1995.modernChinaName`) trong `EncyclopediaView` (tìm theo tên cổ, Hán tự, hoặc địa danh TQ hiện đại).
  - Sửa đủ 6 mục `/design-critique` UI polish (cờ `"Lưu Chương"`, dropdown chiêu mộ/thưởng, gợi ý `(Mưu Kế)`, dòng 5 chỉ số ở Bách khoa, tuổi/thọ đầy đủ, hiển thị **Stamina** trong `BattleView`).
- **Gói 10 (`v9.2.0` — 31 fix P0/P1/P2 từ Super-Hardcore 1995 Master Bible Audit):**
  - Lửa thủy chiến lan xuôi gió giữa các thuyền có quân; lặng gió/mưa vẫn trừ sát thương lửa đang cháy; trường kỳ chiến 30 ngày reset đúng trước khi treo trận; xóa phục kích rừng (`伏兵`) khi di chuyển/xung kích/tổng công; bảo toàn ngựa tốt thoát nạn 100% (`赤兎馬/的盧/爪黄飛電`); cấm cung thủ bắn sập cổng; Hỏa Tiễn (`火矢`) luôn gây `1.55×` sát thương kể cả trên tường/cầu; `.musou` đồng thời reset sĩ khí cả hai; liên hoàn thuyền (`Chain`) bắt buộc thuyền kề nhau.
  - Nâng trần `farming`/`economy`/`technology` lên **`2000`** (`200` thang 1995) & `EquipmentType.minTech` lên **`200/400/600/800/1000`** (mở khóa điểm kết thúc SNES `500+/600+`); sửa công thức đếm tù binh trong chấm điểm SNES; `slayDongZhuo` giữ bảo vật Đổng Trác & sốc trung thành; hoãn kế vị khi quân chủ bị bắt để `Release` khôi phục `isRuler = true`; `Standing Duty` giảm một nửa khi kiêm lệnh + thêm `Standing Train`; trần `50.000v` khi bán gạo; `Ma Jun` `+250` KT; `Hua Tuo`/`Gan Ji` chữa toàn thành.
- **Gói 11 (`v9.2.1`, `06bbcb6` — sửa 6 CRITICAL + 4 INFO từ `/gstack-review` + Sally-Out):**
  - Thêm cơ chế **Xuất kích qua cổng khi Công thành (Siege Sally-Out):** quân thủ (gồm **Kỵ binh**, Bộ binh, Cung thủ) đi xuyên cổng còn nguyên `(firstWalk-1, 7) ↔ (gateCol+1, 7)` ra đánh úp máy bắn đá/xe phá thành rồi rút vào lại mà không dừng trên `.gate`/`.wallTop`.
- **Gói 12 (`v9.3.0`, `8940d34` + `a899b6b` — WPK & Multi-Player):**
  - **3 kịch bản mở rộng Power-Up Kit (`7, 8, 9`):** *S7 (189/06) Gian Hùng Đoạt Hán*, *S8 (190/05) Tam Hùng Tranh Bá*, *S9 (225/01) Nam Man Vương Giáng Lâm* (đủ 4 thế lực với **Mạnh Hoạch & Chúc Dung**; toàn bộ tướng đã lọc sạch đúng `birth + 14 <= year <= death`).
  - **Multi-Ruler Hotseat (1–8 người chơi):** bàn giao lượt qua từng quân chủ còn sống trong `endMonth()` trước khi chạy AI và sang tháng mới; đã sửa bảo toàn `court.humanFactionIds`, điều kiện thắng `<= 1` phe sống, và `Standing Duty` cho đủ `P1..P8`.
  - **Lệnh chủ động Học Kỹ Năng (`修得 · 300v`):** `trainSkill(...)` trong `StrategyEngine` + UI ở `PersonnelCommandSheet` (cả sư phụ lẫn đệ tử ra quân, chắc chắn thành công khi sư phụ `effectiveIntel >= 95`).
  - **Hiệp Đồng Công Thành Đa Thành (Joint Attack · Ngày 2):** mở rộng `launchInvasion(..., supportCityId:, supportTroops:)` + dropdown trong `InvasionPlannerSheet` (viện quân thành thứ 2 nhập trận qua `battle.aid` ở Ngày 2).
  - **Kiểm chứng:** `swift build -c release` + `./scripts/bundle_app.sh` OK · `--self-test`: **`193 passed, 0 failed`** · `--input-test`: **`9/9 PASS`** · `qa_macos_app.py`: **`10/10 PASS`** (`48 Swift files`, `0 @State`).

### B. Web Edition — `ROTK-Web` (repo riêng `Khogao/ROTK-Web`, `PRIVATE`, `main` @ `b2da879`)
- Đã tách khỏi nhánh app sang repo độc lập (`Vite + React 19 + TypeScript + HTML5 Canvas 2D`).
- Port đầy đủ 43 thành, 78 đường bộ, 6 hồi `[18,16,8,10,3,3]`, 455 tướng, 45 chiến trường, 24 bảo vật, 4 ngoại tộc / 24 tướng, 8 dị nhân, 25 BGM + 25 SFX, 43 phụ chú TQ hiện đại.
- Đợt nâng cấp parity mới nhất (`9233301` + `b2da879`, từ **~65% → ~85–88%**): **AI đánh chiếm thành có chủ**, **chuỗi 2 pha Dã chiến → Công thành (bảo toàn phó tướng)**, **Phó tướng + 3 cấp nỏ + Xuất kích qua cổng**, **Lưu vong (`放浪`, 1 hành động/tháng)**, **8 Dị nhân (`visitSage`)**, **Chuộc tướng (`800v`, khóa quyền sở hữu)**, và sửa sạch 7 CRITICAL + 6 INFO từ `/gstack-review`.
- **Kiểm chứng:** `bunx tsc --noEmit` (**0 lỗi**) · `bun test` (**`12/12 pass`, `1,312 expect()`**) · `vite build` (**OK**).

### C. Thư viện Tài liệu Live (iPhone / HTTPS)
- Xuất bản công khai trên GitHub Pages: **https://khogao.github.io/rotk-docs/** (đồng bộ đủ Master Bible, so sánh 43 thành 3 bên, 15 màn GUI, phụ chú TQ hiện đại và note này). *(Lưu ý: `Khogao/ROTK4-Mac` và `Khogao/ROTK-Web` giữ nguyên `PRIVATE`.)*

---

## 2. Findings kỹ thuật — Các lớp lỗi tinh vi Claude nên rà lại trên `ROTK-Claude`

Qua 2 vòng `/gstack-review` độc lập trên cả App và Web, đây là 9 lỗi/điểm đáng kiểm tra chéo nhất (ngoài các mục dữ liệu trước):

1. **Thứ tự `settleSuccession()` khi xử trảm quân chủ đang bị bắt:** nếu gọi `settleSuccession()` *trước khi* xóa `officerId` khỏi `captiveQueue` và `capturedRulerFactions`, `awaitingVerdictFactions` vẫn chứa phe đó → phe địch mất vua tới hết tháng.
2. **Thắng công thành xóa `isRuler`/`factionId` trước khi ghi `capturedRulerFactions`:** trong nhánh `attackerWon`, phải lưu `capturedRulerFactions[oid] = formerFid` *trước khi* reset `isRuler = false; factionId = nil` thì hoãn kế vị và `Release` khôi phục ngôi vua mới đúng.
3. **`takeCaptive` ghi đè `units[i].officerId` bằng phó tướng:** làm mất dấu ID chủ tướng khỏi `units` → chủ tướng ngựa nhanh (Xích Thố…) thoát nạn bị kẹt trong thành vừa mất, hoặc tướng công thành bị bắt bị đảo ngược `captiveAttackers` (tự nhốt tướng mình vào ngục mình!). Nên lưu `captiveAttackerIds` & `escapedAttackerIds`/`escapedDefenderIds` ngay lúc xử lý.
4. **Định tuyến tướng phản bội (`Betray`) khi phe mới thua trận hoặc bị phản bội 2 lần:** phải chọn thành thuộc `destFactionId` thay vì luôn gán `targetCityId`, xóa khỏi `captiveQueue`, và `remove` khỏi `defectedToAttackerIds` nếu bị phản bội ngược.
5. **Cung thủ có `.fire` bắn Hỏa Tiễn tầm 1–2 vào ô không cháy (tường/cầu):** phải tính `canIgnite` *trước* `isFireArrow` (thêm `|| !canIgnite`), nếu không phát bắn mất lượt mà gây 0 sát thương.
6. **Hotseat: `openCourt()` ghi đè `court.humanFactionIds` & lỗi thắng sớm:** phải gán lại `court.humanFactionIds` *sau* `openCourt()`; chỉ xét thắng khi `aliveFactions.count <= 1` (tránh báo thắng ngay khi 100% phe còn sống đều là người chơi); `Standing Duty` phải lặp qua toàn bộ `humanFactionIds`.
7. **Trần `2000` & `minTech 200..1000`:** nhớ cập nhật đồng bộ cả ngưỡng quà của Mã Quân (`600`), trần vòng nội chính AI (`2000`), và kiểm tra `transportResources` cắt `trp` theo `maxTroops - target.troops` trước khi trừ kho thành đi.
8. **Xuất kích qua cổng khi Công thành (Siege Sally-Out):** kiểm tra cặp ô `(firstWalk(7)-1, 7) ↔ (gateCol+1, 7)` có đụng ô đình `(4,5)` không (đảm bảo luôn là `.courtyard` và cấm quân công đi qua).
9. **Nhắc lại 8 con đường thiếu** đã ghi trong `docs/NHAN_XET_CHO_CLAUDE.md` (5 đường Trung Nguyên quanh `16-17-18-20` và 3 đường sông `28-32`, `28-34`, `33-34`) — nếu Claude đã sửa thì bỏ qua.

---

## 3. Kaizen & Bài học quy trình

1. **Unit test xanh không thay thế được review state-machine:** 188 test cũ vẫn PASS trong khi 6 lỗi CRITICAL (xử trảm vua, `takeCaptive` phó tướng, `adjVacant` ở Transport, phản bội 2 lần, Hỏa Tiễn ô không cháy, `openCourt()` xóa Hotseat) vẫn lọt. Hai vòng `/gstack-review` độc lập (kèm tư duy *defensive-security + chaos engineer*) bắt trọn ngay cả lỗi trong code vừa mới viết.
2. **Đừng sửa theo trí nhớ — luôn đọc nguồn sự thật:** kết hợp Master Bible `docs/obsidian_koei_master/` + **quy tắc đọc tranh 5 bước** giúp xóa bỏ các thành phần tưởng tượng (Kho lương) và dựng chuẩn thang leo tường / 3 hồi WPK / độ tuổi xuất sĩ.
3. **Bẫy React Web (`in-place mutation`):** khi port engine kiểu Swift sang React Canvas, mutate `GameState`/`BattleState` tại chỗ khiến `useMemo`/`useEffect` đứng hình cho tới khi rê chuột; truyền biến đếm `rev` + helper `toSafeInt(n)` chống `NaN` + validator `isValidGameState` là 3 chốt chặn bắt buộc.
4. **Toolchain macOS hiện tại:** Xcode cập nhật yêu cầu đồng ý lại license (`sudo xcodebuild -license accept`), nên dùng `export DEVELOPER_DIR=/Library/Developer/CommandLineTools` cho `swift`/`git` và giữ tuyệt đối **`0 @State`**.
5. **Backlog tương lai (anh Phi đã duyệt ý tưởng để làm sau):** thêm tuỳ chọn **kéo dài / tắt chết già cho mọi tướng trong chế độ Hư cấu (`Fictional`)**.

> *Rất mong Claude rà chéo mục 2 trên `ROTK-Claude` và phản hồi nếu phát hiện thêm khác biệt nào với bộ `SAN004s` / Windows `San4WPK`.*
