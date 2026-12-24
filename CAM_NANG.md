<div align="center">

<img src="../Assets/Images/title_bg.png" alt="Cẩm Nang Tam Quốc Chí — ROTK-Gemini v9.3.0" width="100%" />

# Cẩm Nang Tam Quốc Chí — Xích Bích Hỏa Công (`v9.3.0`)

*Cẩm nang tra cứu trực quan dành cho `ROTK-Gemini` (macOS Apple Silicon). Mở bản đồ họa tương tác đầy đủ tại:*
**[📘 Sách Hướng Dẫn Toàn Tập 2026](game_guide/rotk_gemini_2026_guide.html)** · **[📖 Cẩm Nang Gốc KOEI 1995 (10 Chương HD)](game_guide/koei_1995_guide_remake.html)** · **[🏯 So Sánh 43 Thành Trì](castle_comparison.html)** · **[🖥️ So Sánh 15 GUI](gui_comparison.html)** · **[📚 GitHub Pages Live](https://khogao.github.io/rotk-docs/)** · **[📝 Note Gửi Claude](NOTE_GUI_CLAUDE_v9.3.md)**

</div>

---

## 1. Tổng Quan & 9 Hồi Lịch Sử (6 Hồi Gốc SFC 1995 + 3 Hồi Mở Rộng WPK)

| Chiến Lược Đồ 1995 (43 Thành) | Chọn 6 Hồi Lịch Sử (189–235) |
|:---:|:---:|
| <img src="screenshots/00b_campaign_map_1995.jpg" alt="Chiến Lược Đồ 1995" width="440" /> | <img src="screenshots/00d_scenario_select_1995.jpg" alt="Chọn Hồi Lịch Sử" width="440" /> |

Anh vào vai một quân chủ thời Tam Quốc với mục tiêu thu phục đủ **43 thành trì** hoặc thống nhất thiên hạ. Mỗi lượt chiến lược là **1 tháng** (nội chính, nhân sự, ngoại giao, quân vụ); mỗi trận đánh tính theo **ngày** (tối đa **30 ngày**, quá hạn chuyển sang trường kỳ chiến).

| Hồi | Mở màn | Thế lực | Thành trống | Bối cảnh lịch sử |
|---:|---|---:|---:|---|
| 1 | **189 · Tháng 12** | 18 | 17 | Đổng Trác độc chiếm Lạc Dương, chư hầu chuẩn bị liên minh thảo phạt |
| 2 | **194 · Tháng 11** | 16 | 18 | Quần hùng cát cứ Trung Nguyên, Tôn Sách khởi nghiệp Giang Đông |
| 3 | **201 · Tháng 10** | 8 | 9 | Sau Quan Độ, Tào Tháo xưng hùng phương Bắc, Lưu Bị giữ Tân Dã |
| 4 | **208 · Tháng 9** | 10 | 8 | Trước đại chiến Xích Bích (Tào Tháo **18 thành**, Lưu Bị giữ Giang Hạ) |
| 5 | **221 · Tháng 4** | 3 | 3 | Ngụy (23 thành), Thục (6 thành), Ngô (11 thành) chia ba thiên hạ |
| 6 | **235 · Tháng 2** | 3 | 3 | Thế chân vạc cuối đời — Tào Duệ, Lưu Thiện, Tôn Quyền |
| 7 | **189 · Tháng 6** *(WPK)* | 3 | 2 | **Gian Hùng Đoạt Hán:** Tào Tháo xưng đế giữ 39 thành; Lưu Bị (`1`), Tôn Kiên (`37`) kháng Ngụy |
| 8 | **190 · Tháng 5** *(WPK)* | 3 | 28 | **Tam Hùng Tranh Bá:** Tào / Lưu / Tôn mỗi phe 5 thành, 28 thành bỏ hoang |
| 9 | **225 · Tháng 1** *(WPK)* | 4 | 0 | **Nam Man Vương Giáng Lâm:** Ngụy – Thục – Ngô + **Mạnh Hoạch & Chúc Dung** (`42, 37`) |

**Tính năng mới từ `v9.1 → v9.3`:**
- **Multi-Ruler Hotseat (`1–8` người chơi):** bấm nút `P1..P8` ở màn chọn thế lực; `endMonth()` luân phiên bàn giao lượt giữa các quân chủ còn sống và chạy **Thường trực (`Standing Duty`)** cho đủ mọi phe người chơi.
- **Học Kỹ Năng chủ động (`修得 · 300v`):** chọn Sư phụ + Đệ tử cùng thành chưa ra quân trong *Nhân Sự* (chắc chắn lĩnh ngộ nếu Sư phụ `effectiveIntel ≥ 95`).
- **Hiệp Đồng Công Thành Đa Thành (Ngày 2):** chọn thêm thành thứ 2 kề sát mục tiêu trong *Lập Kế Hoạch Xuất Chinh* để viện quân hội trận vào Ngày 2.
- **Xuất kích qua cổng (Siege Sally-Out):** khi thủ thành, **Kỵ binh / Bộ binh / Cung thủ** có thể đi xuyên cổng còn nguyên ra ngoài đánh úp máy bắn đá / xe phá thành rồi rút vào trong.
- **Phụ chú 43 thành cổ ↔ Trung Quốc hiện đại:** tra cứu trực tiếp tại tab **`43 Thành Trì`** trong Bách Khoa (`EncyclopediaView`).
- **Bản trình duyệt độc lập (`ROTK-Web`):** [Khogao/ROTK-Web](https://github.com/Khogao/ROTK-Web) (`Vite + React 19 + Canvas 2D`, `12/12` test pass).

**Người mới** nên bắt đầu từ Hồi 4 với Tào Tháo (18 thành) hoặc Hồi 5 với Tào Phi; **muốn thử thách** hãy chọn Lưu Bị ở Hồi 3 (Tân Dã) hoặc Hồi 4 (Giang Hạ).

---

## 2. Hai Kiểu Đồ Họa (`1995` & `NEW+`) + Cảnh Sắc 4 Mùa

| Xuân (Tháng 1–3) | Hạ (Tháng 4–6) | Thu (Tháng 7–9) | Đông (Tháng 10–12) |
|:---:|:---:|:---:|:---:|
| <img src="game_guide/assets/season_spring_siege.jpg" alt="Mùa Xuân" width="210" /> | <img src="game_guide/assets/season_summer_siege.jpg" alt="Mùa Hạ" width="210" /> | <img src="game_guide/assets/season_autumn_siege.jpg" alt="Mùa Thu" width="210" /> | <img src="game_guide/assets/season_winter_siege.jpg" alt="Mùa Đông" width="210" /> |

- **`1995` (Classic HD-2D):** Giao diện cổ điển, chiến trường 2.5D với **43 tòa thành độc bản 1 cổng** (`CastleSite` + `CastlePainter`) và **45 chiến trường dã chiến** (`FieldLayout` + `FieldPainter`), khung thoi đẳng cự khớp `0.00°`.
- **`NEW+` (Editorial HD-2D):** Giao diện hiện đại thống nhất **sa bàn 2.5D vẽ tay** *(đã gỡ chế độ Real 3D thử nghiệm ở `v9.1`)* với thang leo tường isometric khớp chính xác độ cao từng tòa thành, hỗ trợ kéo di chuyển, phóng to `1.0×–2.6×`, và đấu tướng tương tác theo thế đánh.
- **Cảnh sắc 4 mùa (`BattleSeason`):** Cả bản đồ Trung Hoa lẫn 43 thành trì và 45 chiến trường tự đổi màu theo tháng (**Xuân** lộc non & hoa đào · **Hạ** xanh thẫm · **Thu** lúa chín & lá phong đỏ cam · **Đông** tuyết phủ phương Bắc; *An Định* luôn xanh cỏ đúng sách 1995, chỉ *Tây Lương* là cát sa mạc).

---

## 3. Cai Trị, Kinh Tế & Vòng Tương Tính Ẩn (`0–149`)

| Nội Chính & Lương Thực | Thương Nhân | Mưu Kế & Điệp Báo | Hồ Sơ Võ Tướng |
|:---:|:---:|:---:|:---:|
| <img src="screenshots/02_kinh_te_luong_thuc.jpg" alt="Nội Chính" width="210" /> | <img src="screenshots/13_thuong_nhan_1995.jpg" alt="Thương Nhân" width="210" /> | <img src="screenshots/14_muu_ke_1995.jpg" alt="Mưu Kế" width="210" /> | <img src="screenshots/06_ho_so_tuong.jpg" alt="Hồ Sơ Tướng" width="210" /> |

- **Thuế & Mùa vụ:** **Tháng 1 thu thuế vàng**, **Tháng 7 thu hoạch lương** (đồng thời trả bổng lộc cho tướng). Vụ mùa tháng 7 có thể **Được mùa (`×1,5`)** hoặc **Mất mùa / châu chấu (`×0,5`)**.
- **Chẩn tế (`Phát chẩn`):** Nâng Dân tâm tối đa lên trần **`80`**; để đưa từ `80 → 100` phải phát triển Nội chính. Dân tâm `< 60` dễ nổi loạn; Trị thủy `< 60` dễ ngập lụt vào mùa Hạ (`tháng 6–8`).
- **Vòng Tương Tính `0–149` & 4 trục cá tính ẩn (`OfficerCharacter`):** Mỗi trong **455 danh tướng** (`454` tướng 1995 + Điêu Thuyền, **6 phẩm hàm & 15 tước Tướng quân**) có chỉ số *Tương tính (`0–149` nối vòng tròn), Chí hướng (`0–15`), Nghĩa khí (`0–15`), Điềm tĩnh (`0–7`), Dũng mãnh (`0–7`)*. Khi 2 tướng hợp tính (`khoảng cách ≤ 15`) cùng làm nội chính trong một thành, **chi phí vàng giảm 25% và hiệu quả tăng 20%**.
- **Điệp báo (`諜報`):** Không tốn vàng, học lỏm Nông/Thương/Kỹ (trần `100`) và Trị thủy (trần `50`) từ thành địch có chỉ số cao hơn.
- **Thương nhân & Khí giới:** Mua/bán lương theo giá thị trường mỗi tháng (mức `9` tốt nhất cho cả mua & bán); chế tạo Nỏ, Nỏ mạnh, Liên châu nỏ, Chiến mã, Xung xa, Phát thạch xa theo mức Kỹ thuật thành.

---

## 4. 45 Chiến Trường Dã Chiến, 7 Cửa Ải & 3 Đại Thủy Chiến

| H11 Hổ Lao Quan (`Cổng 200`) | H12 Đồng Quan (`Cổng 190`) | H10 Xích Bích (`Thủy Chiến`) | H23 Di Lăng (`Tam Hiệp`) |
|:---:|:---:|:---:|:---:|
| <img src="game_guide/assets/field_27.jpg" alt="Hổ Lao Quan" width="210" /> | <img src="game_guide/assets/field_28.jpg" alt="Đồng Quan" width="210" /> | <img src="game_guide/assets/field_26.jpg" alt="Xích Bích" width="210" /> | <img src="game_guide/assets/field_39.jpg" alt="Di Lăng" width="210" /> |

Chiến trường được chọn theo **hướng tiến quân một chiều (`Thành Công → Thành Thủ`)** gồm **16 bản đồ vùng (`G1..G16`) + 29 cổ chiến trường (`H1..H29`)**:

- **7 Cửa Ải Đối Quan Chiến (`對關戰`):** *Hổ Lao Quan (`200`), Đồng Quan (`190`), Hồ Quan (`160`), Kiếm Các (`160`), Vũ Quan (`150`), Dương Bình Quan (`150`), Miên Trúc Quan (`140`)*. Tường đá & cổng ải bịt kín khe núi; **cấm mang Xung xa và Phát thạch xa** ở chặng ải — phá vỡ cổng ải mới tiến vào công thành.
- **3 Đại Thủy Chiến Đặc Trưng:** **Xích Bích (`H10`)**, **Nhu Tu Khẩu (`H8`)**, **Di Lăng (`H23`)**. Mọi đội lên chiến thuyền (`12 MP`), kỹ năng **Thủy chiến (`海戦`)** tăng sức đánh tới `300%`, mở khóa kế **Liên Hoàn (`連環`)**, không có Xung kích / Đấu tướng / Nội ứng.
- **Đặt bẫy & Tiếp vận:** Ngày đầu phe thủ có Quân sư đặt **`2–5` Hố sập** (theo Trí lực Quân sư `90–100`) và **`7` bó củi khô** cháy dây chuyền. Đoạt trại lương khiến địch cạn lương, tụt sĩ khí và tan rã.
- **Điểm di chuyển (`MP`) & Hỏa tiễn theo Huấn luyện:** Bộ binh/Cung nỏ có **`5–12 MP`** (`bậc Huấn luyện 6..10 + bậc Sĩ khí −1..+2`); Kỵ binh `15`, Thuyền `12`, Xe công thành `6`. Cung nỏ có **`1–7` loạt Hỏa tiễn** mỗi trận tùy Huấn luyện.

---

## 5. Công Thành (43 Tòa Thành 1 Cổng) & Quyết Chiến

| Thành Đô (#43 · Lầu Canh Mái Đỏ) | Công Thành Chiến (1995 HD-2D) | Đơn Đấu 1v1 Trên Lưng Ngựa | Real 3D Metal (Mùa Đông) |
|:---:|:---:|:---:|:---:|
| <img src="game_guide/assets/city_43.jpg" alt="Thành Đô" width="210" /> | <img src="screenshots/01_cong_thanh.jpg" alt="Công Thành" width="210" /> | <img src="screenshots/01e_duel_1995.jpg" alt="Đơn Đấu" width="210" /> | <img src="screenshots/01i_3d_winter_siege.jpg" alt="3D Mùa Đông" width="210" /> |

Mỗi thành có **đúng 1 cổng thành** (`22` thành hướng Đông-Nam, `21` thành lật gương Tây-Nam), độ bền cổng cố định (`60..140`), **13 thành có Lầu Canh mái đỏ** trên mặt tường mở rộng. Sân trong trũng thấp hơn mặt tường — chứa **Phủ đường**, **Kho lương `(3,4)`** và **2 cầu thang đá** tại hàng `[3, 5]` (từ sân lên tường mất trọn 1 ngày; không thể trèo thẳng từ sân trong lên tường).

1. **Phá cổng** bằng Xung xa / Phát thạch xa (hoặc bộ binh áp sát), hay **Leo tường** từ bên ngoài bằng Bộ binh / Cung nỏ.
2. Khi cổng vỡ chuyển sang **Quyết Chiến**: chọn **Đọ quân lực** hoặc **Đấu Tướng** `1 / 3 / 5` cặp.
3. **Bí ẩn Đấu Tướng SFC:** Lữ Bố `+16` Võ lực ẩn, Triệu Vân `+7` (chỉ `1%` rủi ro bị bắn khi lui), Hoàng Trung bắn cung truy kích, Easter Egg Tào Báo.
4. **Lệnh giữa trận:** **Đình chiến (`Truce`)**, **Ủy thác AI (`Delegate`)**, **Xuất kích dự bị (`Reserve Deploy`)** trong công thành và **Cầu Viện** thành lân cận.

---

## 6. Mưu Kế, Sự Kiện Ẩn, 8 Kỳ Nhân, Bảo Vật & Lưu Lạc

| <img src="../Assets/Images/portraits/sage_simaHui.png" width="84" /> | <img src="../Assets/Images/portraits/sage_xuShao.png" width="84" /> | <img src="../Assets/Images/portraits/sage_huaTuo.png" width="84" /> | <img src="../Assets/Images/portraits/sage_ganJi.png" width="84" /> | <img src="../Assets/Images/portraits/sage_zuoCi.png" width="84" /> | <img src="../Assets/Images/portraits/sage_guanLu.png" width="84" /> | <img src="../Assets/Images/portraits/sage_puJing.png" width="84" /> | <img src="../Assets/Images/portraits/sage_maJun.png" width="84" /> |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Tư Mã Huy** | **Hứa Thiệu** | **Hoa Đà** | **Vu Cát** | **Tả Từ** | **Quản Lộ** | **Phổ Tịnh** | **Mã Quân** |

- **Thể lực & Mưu kế lớn:** **Thiên lôi (`落雷`)** chỉ dùng khi trời **Bão**, tốn `50` thể lực (cần `≥ 80`), đánh ngẫu nhiên trọng số **`7×địch : 3×ta`**. **Lạc thạch (`落石`)** tốn `50` thể lực, diệt `1/6` quân (trần `5.000`). Tướng giữ chức **Tướng Quân** hồi **`+10` thể lực/ngày**, tướng thường `+5/ngày`.
- **4 Sự kiện lịch sử ẩn:** *Liên minh chống Đổng Trác (`2/190`)*, *Điêu Thuyền (`192+`)*, *Tam cố thảo lư (`12/207–3/208`)*, *Lên ngôi Hoàng đế (`<234`, Lạc Dương, `≥ 22` thành, giữ Ngọc Tỷ THẬT)*.
- **24 Bảo vật & Ngọc Tỷ Giả (`偽玉璽`):** Vũ khí `+4` của Điển Vi là *Song Thiết Kích*; 3 danh mã (*Xích Thố, Đích Lô, Trảo Hoàng Phi Điện*) đảm bảo **100% thoát thân**. **Ngọc Tỷ Giả** cộng `+0` chỉ số và không thể Xưng Đế, nhưng ban thưởng vẫn tăng trung thành và đem đi ngoại giao vẫn được định giá **`9.000` vàng**.
- **8 Kỳ nhân lữ hành:** Mỗi vị có chân dung sơn dầu nền tối riêng và **3 lời mật truyền** (*vạch trần bảo vật giả, chỉ điểm nội gián trong thành, báo điềm sinh tử*).
- **4 Dị tộc theo niên đại (+ 24 tướng man di):** **Ô Hoàn (`189–207`)**, **Khương (`189+`)**, **Sơn Việt (`189+`)**, **Nam Man (`208+`)** — tương tác 2 chiều (mượn quân hoặc bị tập kích, bắt sống thủ lĩnh `~20%` giúp giảm quấy nhiễu).
- **Quân chủ Lưu Lạc (`放浪`):** Khi bỏ thành hoặc mất thành cuối, dùng **5 lệnh** (*Di chuyển · Chiêu mộ · Xin viện trợ · Dựng cờ ở thành vô chủ · Nghe tin đồn*).
- **Âm thanh:** **25 BGM + 25 SFX**, chuyển bài 0 chồng lấn, tự động tạm dừng nhạc khi ứng dụng không ở tiền cảnh.
