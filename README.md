# Viết Thư gửi cổ đông, nhân sự và đối tác tổng kết năm minh bạch

> **Nhóm chuyên môn:** Chiến lược CEO, Quản trị & Khởi nghiệp | **Kho độc lập:** `vbc-official/ceo-annual-shareholder-letter` | **Giấy phép:** MIT

Hướng dẫn CEO soạn thảo Bức thư thường niên (Annual Letter) theo phong cách minh bạch, thẳng thắn (kiểu Warren Buffett / Jeff Bezos): tổng kết thành tựu thực chất, thừa nhận sai lầm không né tránh, phân tích bài học và truyền cảm hứng cho tầm nhìn năm mới.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Viết Thư gửi cổ đông, nhân sự và đối tác tổng kết năm minh bạch** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Kết thúc năm tài chính hoặc trước thềm Đại hội đồng cổ đông thường niên, tiệc tất niên (Year-End Party) của công ty.
- Doanh nghiệp vừa trải qua một năm biến động mạnh (tăng trưởng vượt bậc hoặc thua lỗ/tái cấu trúc) và cần củng cố niềm tin với cổ đông, nhân viên và đối tác.
- CEO muốn xây dựng văn hóa minh bạch, trách nhiệm giải trình (Accountability) và tư duy dài hạn trong toàn hệ sinh thái.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ceo-annual-shareholder-letter` để thực hiện: Viết Thư gửi cổ đông, nhân sự và đối tác tổng kết năm minh bạch."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Viết Thư gửi cổ đông, nhân sự và đối tác tổng kết năm minh bạch."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Viết Thư gửi cổ đông, nhân sự và đối tác tổng kết năm minh bạch."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Thông lệ viết Thư gửi cổ đông chuẩn mực quốc tế (Jeff Bezos Day 1 Letters, Warren Buffett Shareholder Letters).
- Nghĩa vụ báo cáo trung thực tình hình hoạt động công ty của Tổng Giám đốc trước ĐHĐCĐ/HĐQT theo Luật Doanh nghiệp 2020.
- Nguyên tắc truyền thông doanh nghiệp nhất quán giữa đối nội (nhân viên) và đối ngoại (cổ đông, đối tác).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Số liệu tài chính & Vận hành cả năm** | Doanh thu, lợi nhuận, dòng tiền, số lượng khách hàng, chỉ số giữ chân và các cột mốc lớn. |
| **Top 3 thành tựu & Top 3 sai lầm/chưa đạt** | Những quyết định đúng đắn nhất và những bài học đắt giá nhất trong năm qua. |
| **Bối cảnh ngành & Chiến lược năm tới** | Xu hướng thị trường năm mới và 3-4 ưu tiên chiến lược trọng tâm (từ OGSM). |
| **Đối tượng nhận thư** | Viết bản chính cho Cổ đông/Nhà đầu tư, hay bản điều chỉnh phù hợp để gửi toàn thể Nhân viên và Đối tác chiến lược. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Số liệu tài chính & Vận hành cả năm": "<Doanh thu, lợi nhuận, dòng tiền, số lượng khách >",
  "Top 3 thành tựu & Top 3 sai lầm/chưa đạt": "<Những quyết định đúng đắn nhất và những bài học >",
  "Bối cảnh ngành & Chiến lược năm tới": "<Xu hướng thị trường năm mới và 3-4 ưu tiên chiến>",
  "Đối tượng nhận thư": "<Viết bản chính cho Cổ đông/Nhà đầu tư, hay bản đ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định thông điệp chủ đạo (Core Theme) của bức thư
  - Chọn 01 chủ đề xuyên suốt phản ánh đúng tinh thần của năm qua và định hướng năm tới (ví dụ: 'Năm xây móng kỷ luật', 'Vượt bão giữ lõi', hoặc 'Bước chuyển sang tăng tốc').
  - Xác định giọng văn chân thành, khiêm tốn khi thắng lợi và bản lĩnh, nhận trách nhiệm trực tiếp khi gặp khó khăn.

### Bước 2: Tổng kết kết quả thực chất bằng con số minh bạch
  - Trình bày 4-6 chỉ số cốt lõi nhất (không nhồi nhét hàng chục con số), so sánh thẳng với mục tiêu đầu năm và cùng kỳ năm trước.
  - Giải thích rõ chất lượng tăng trưởng (từ năng lực lõi hay từ yếu tố may mắn thị trường).

### Bước 3: Thẳng thắn thừa nhận sai lầm và phân tích bài học (Radical Candor)
  - Dành một mục riêng nói về 2-3 việc chưa làm được hoặc quyết định sai lầm của chính CEO/Ban điều hành (không đổ lỗi hoàn toàn cho kinh tế vĩ mô hay cấp dưới).
  - Chỉ rõ bài học rút ra và hành động đã/đang sửa chữa để người đọc thấy năng lực học hỏi của tổ chức.

### Bước 4: Trình bày Tầm nhìn, Ưu tiên năm mới và Tri ân con người
  - Nêu 3 ưu tiên lớn nhất năm tới một cách súc tích, kèm cam kết giữ vững giá trị cốt lõi.
  - Gửi lời cảm ơn chân thành (nêu câu chuyện cụ thể nếu có) tới đội ngũ nhân sự, khách hàng, đối tác và cổ đông đã đồng hành.

### Bước 5: Biên tập tinh gọn và kiểm tra tính nhất quán số liệu
  - Cắt bỏ mọi từ ngữ sáo rỗng, phô trương hoặc đánh bóng quá mức; kiểm tra khớp 100% số liệu với báo cáo tài chính.
  - Điều chỉnh phiên bản phù hợp (ẩn các số liệu tài chính nhạy cảm nếu công bố rộng rãi cho đối tác bên ngoài) trước khi phát hành.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Cấu trúc 5 phần chuẩn: (1) Mở đầu & Thông điệp chủ đạo -> (2) Kết quả thực chất -> (3) Sai lầm & Bài học -> (4) Tầm nhìn & Ưu tiên năm tới -> (5) Tri ân.
- Quy tắc 'Tín dụng cho đội ngũ, Trách nhiệm về mình': Thành công thuộc về tập thể và khách hàng; sai lầm chiến lược thuộc về CEO.
- Độ dài lý tưởng: 1.000 - 1.800 từ (đọc hết trong 5-7 phút), viết bằng ngôn ngữ rõ ràng, tránh biệt ngữ tài chính rắc rối.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chỉ khoe thành tích và giấu nhẹm toàn bộ thất bại, khiến cổ đông và nhân viên mất lòng tin vì thấy bức thư thiếu trung thực.
- [!] Đổ lỗi hoàn toàn cho thị trường khó khăn mà không chỉ ra được công ty đã làm gì để thích nghi.
- [!] Viết quá dài dòng như một bản báo cáo hành chính khô khan hoặc dùng AI viết giọng văn sáo rỗng, thiếu dấu ấn cá nhân của CEO.

### Checklist đầu ra bắt buộc
- [ ] Bản thảo hoàn chỉnh Thư gửi Cổ đông / Nhà đầu tư (đầy đủ số liệu tài chính & chiến lược).
- [ ] Phiên bản điều chỉnh gửi Toàn thể Nhân sự & Đối tác (bảo mật số liệu nhạy cảm).
- [ ] Bảng đối chiếu số liệu trong thư với Báo cáo tài chính năm.
- [ ] Kế hoạch phát hành (Email, Town Hall meeting, Báo cáo thường niên).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ceo-annual-shareholder-letter.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ceo-annual-shareholder-letter` (Windows) hoặc `~/.gemini/config/plugins/ceo-annual-shareholder-letter` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ceo-annual-shareholder-letter/` vào `.agents/skills/ceo-annual-shareholder-letter` hoặc `.claude/skills/ceo-annual-shareholder-letter`.

### Cấu trúc tệp trong Repository
```text
ceo-annual-shareholder-letter/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ceo-annual-shareholder-letter/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
