# Khấu trừ Thuế TNCN đầu tư vốn, cổ tức và chuyển nhượng vốn

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Kho độc lập:** `vbc-official/tax-pit-capital-dividend-withholding` | **Giấy phép:** MIT

Tính toán, khấu trừ và kê khai thuế TNCN đối với thu nhập từ đầu tư vốn (chia cổ tức, lợi nhuận cho thành viên góp vốn, lãi cho doanh nghiệp vay) và thu nhập từ chuyển nhượng vốn góp, chuyển nhượng chứng khoán.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Khấu trừ Thuế TNCN đầu tư vốn, cổ tức và chuyển nhượng vốn** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp thực hiện chi trả cổ tức bằng tiền, chia lợi nhuận sau thuế cho cổ đông/thành viên góp vốn là cá nhân.
- Doanh nghiệp trả lãi tiền vay cho cá nhân (kể cả giám đốc hoặc nhân viên cho công ty vay).
- Cá nhân thực hiện chuyển nhượng phần vốn góp trong Công ty TNHH hoặc chuyển nhượng cổ phần trong Công ty cổ phần.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `tax-pit-capital-dividend-withholding` để thực hiện: Khấu trừ Thuế TNCN đầu tư vốn, cổ tức và chuyển nhượng vốn."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Khấu trừ Thuế TNCN đầu tư vốn, cổ tức và chuyển nhượng vốn."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Khấu trừ Thuế TNCN đầu tư vốn, cổ tức và chuyển nhượng vốn."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thuế TNCN và Thông tư 111/2013/TT-BTC (cùng các văn bản sửa đổi) về thu nhập từ đầu tư vốn và chuyển nhượng vốn.
- Nghị định 126/2020/NĐ-CP và Thông tư 80/2021/TT-BTC về trách nhiệm khấu trừ, kê khai Mẫu 06/TNCN và Mẫu 04/CNV-TNCN.
- Quy định miễn thuế TNCN đối với lợi tức của chủ Công ty TNHH Một thành viên do cá nhân làm chủ (trường hợp không phải nộp thuế đầu tư vốn 5%).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại giao dịch vốn** | Chia cổ tức/lợi nhuận bằng tiền, chia cổ tức bằng cổ phiếu, trả lãi vay cá nhân hay chuyển nhượng vốn. |
| **Nghị quyết ĐHĐCĐ / HĐTV** | Quyết định chia cổ tức/lợi nhuận, ngày chi trả thực tế và danh sách cá nhân thụ hưởng. |
| **Hợp đồng chuyển nhượng vốn** | Giá chuyển nhượng, giá vốn ban đầu (theo sổ sách/giấy chứng nhận góp vốn) và chi phí chuyển nhượng hợp lệ. |
| **Trạng thái cư trú & loại hình DN** | Cá nhân cư trú hay không cư trú; Công ty TNHH 1TV hay 2TV trở lên / Công ty cổ phần. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại giao dịch vốn": "<Chia cổ tức/lợi nhuận bằng tiền, chia cổ tức bằn>",
  "Nghị quyết ĐHĐCĐ / HĐTV": "<Quyết định chia cổ tức/lợi nhuận, ngày chi trả t>",
  "Hợp đồng chuyển nhượng vốn": "<Giá chuyển nhượng, giá vốn ban đầu (theo sổ sách>",
  "Trạng thái cư trú & loại hình DN": "<Cá nhân cư trú hay không cư trú; Công ty TNHH 1T>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định nghĩa vụ khấu trừ đối với Thu nhập từ đầu tư vốn (5%)
  - Chia lợi nhuận cho thành viên TNHH 2TV+, cổ tức bằng tiền cho cổ đông, hoặc trả lãi vay cho cá nhân: Doanh nghiệp phải khấu trừ ngay 5% trước khi chi trả.
  - Lưu ý ngoại lệ: Chủ Công ty TNHH Một thành viên do cá nhân làm chủ rút lợi nhuận sau thuế KHÔNG phải nộp thuế TNCN đầu tư vốn 5%.

### Bước 2: Xử lý cổ tức bằng cổ phiếu hoặc thưởng bằng cổ phiếu
  - Tại thời điểm nhận cổ tức bằng cổ phiếu: cá nhân chưa phải nộp thuế ngay, chỉ theo dõi số lượng cổ phiếu tăng thêm.
  - Khi cá nhân chuyển nhượng cổ phiếu đó sau này: tổ chức lưu ký/công ty chứng khoán hoặc cá nhân kê khai nộp đồng thời 5% đầu tư vốn (trên mệnh giá hoặc giá chuyển nhượng nếu thấp hơn) và 0,1% chuyển nhượng chứng khoán.

### Bước 3: Tính thuế TNCN đối với Chuyển nhượng vốn góp vs Chứng khoán
  - Chuyển nhượng phần vốn góp (Công ty TNHH): Thuế TNCN = 20% x (Giá chuyển nhượng - Giá mua/vốn góp ban đầu - Chi phí hợp lý liên quan). Nếu cá nhân không cư trú: 0,1% trên tổng giá chuyển nhượng.
  - Chuyển nhượng chứng khoán (Cổ phần Công ty cổ phần): Thuế TNCN = 0,1% x Giá chuyển nhượng từng lần (không phân biệt lãi hay lỗ).

### Bước 4: Kê khai tờ khai phù hợp và nộp thuế đúng hạn
  - Khấu trừ đầu tư vốn (5%): Doanh nghiệp kê khai trên Mẫu 06/TNCN theo tháng hoặc quý (chung kỳ kê khai TNCN) và nộp NSNN.
  - Chuyển nhượng vốn góp (20%): Cá nhân (hoặc doanh nghiệp khai thay/nộp thay trước khi làm thủ tục thay đổi ĐKDN) nộp Mẫu 04/CNV-TNCN trong vòng 10 ngày kể từ ngày hợp đồng chuyển nhượng có hiệu lực.

### Bước 5: Hoàn thiện chứng từ và cập nhật sổ cổ đông / GPKD
  - Cấp chứng từ khấu trừ thuế TNCN cho cá nhân nếu có yêu cầu.
  - Lưu biên lai nộp thuế 04/CNV-TNCN vào hồ sơ thay đổi đăng ký kinh doanh tại Sở Kế hoạch và Đầu tư.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thuế TNCN đầu tư vốn (cổ tức tiền mặt, lãi vay cá nhân) = 5% x Tổng số tiền chi trả.
- Thuế TNCN chuyển nhượng vốn góp (TNHH, cá nhân cư trú) = 20% x (Giá bán - Giá vốn - Chi phí chuyển nhượng hợp lệ).
- Thuế TNCN chuyển nhượng chứng khoán (Công ty cổ phần) = 0,1% x Giá chuyển nhượng từng lần.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Công ty vay tiền cá nhân (kể cả giám đốc) và trả lãi vay nhưng quên khấu trừ 5% thuế TNCN đầu tư vốn khi chi trả lãi.
- [!] Nhầm lẫn áp dụng thuế suất 0,1% cho chuyển nhượng phần vốn góp Công ty TNHH (phải là 20% trên lãi) hoặc áp nhầm 20% cho cổ phần Công ty cổ phần (là 0,1% trên giá bán).
- [!] Chủ Công ty TNHH 1TV do cá nhân làm chủ vẫn trích nộp 5% khi rút lợi nhuận sau thuế dẫn đến nộp thừa thuế.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính khấu trừ thuế TNCN 5% đầu tư vốn (cổ tức/lãi vay) và Tờ khai 06/TNCN.
- [ ] Hồ sơ kê khai chuyển nhượng vốn Mẫu 04/CNV-TNCN (kèm hợp đồng và chứng từ chứng minh giá vốn).
- [ ] Giấy nộp tiền NSNN đúng tiểu mục (1004 cho đầu tư vốn, 1005 cho chuyển nhượng vốn).
- [ ] Chứng từ khấu trừ thuế TNCN điện tử (nếu cá nhân yêu cầu).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/tax-pit-capital-dividend-withholding.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\tax-pit-capital-dividend-withholding` (Windows) hoặc `~/.gemini/config/plugins/tax-pit-capital-dividend-withholding` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/tax-pit-capital-dividend-withholding/` vào `.agents/skills/tax-pit-capital-dividend-withholding` hoặc `.claude/skills/tax-pit-capital-dividend-withholding`.

### Cấu trúc tệp trong Repository
```text
tax-pit-capital-dividend-withholding/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/tax-pit-capital-dividend-withholding/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
