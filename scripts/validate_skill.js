#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "042",
  "slug": "tax-pit-capital-dividend-withholding",
  "title": "Khấu trừ Thuế TNCN đầu tư vốn, cổ tức và chuyển nhượng vốn",
  "description": "Tính toán, khấu trừ và kê khai thuế TNCN đối với thu nhập từ đầu tư vốn (chia cổ tức, lợi nhuận cho thành viên góp vốn, lãi cho doanh nghiệp vay) và thu nhập từ chuyển nhượng vốn góp, chuyển nhượng chứng khoán.",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Loại giao dịch vốn",
      "detail": "Chia cổ tức/lợi nhuận bằng tiền, chia cổ tức bằng cổ phiếu, trả lãi vay cá nhân hay chuyển nhượng vốn."
    },
    {
      "field": "Nghị quyết ĐHĐCĐ / HĐTV",
      "detail": "Quyết định chia cổ tức/lợi nhuận, ngày chi trả thực tế và danh sách cá nhân thụ hưởng."
    },
    {
      "field": "Hợp đồng chuyển nhượng vốn",
      "detail": "Giá chuyển nhượng, giá vốn ban đầu (theo sổ sách/giấy chứng nhận góp vốn) và chi phí chuyển nhượng hợp lệ."
    },
    {
      "field": "Trạng thái cư trú & loại hình DN",
      "detail": "Cá nhân cư trú hay không cư trú; Công ty TNHH 1TV hay 2TV trở lên / Công ty cổ phần."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định nghĩa vụ khấu trừ đối với Thu nhập từ đầu tư vốn (5%)",
      "actions": [
        "Chia lợi nhuận cho thành viên TNHH 2TV+, cổ tức bằng tiền cho cổ đông, hoặc trả lãi vay cho cá nhân: Doanh nghiệp phải khấu trừ ngay 5% trước khi chi trả.",
        "Lưu ý ngoại lệ: Chủ Công ty TNHH Một thành viên do cá nhân làm chủ rút lợi nhuận sau thuế KHÔNG phải nộp thuế TNCN đầu tư vốn 5%."
      ]
    },
    {
      "stepTitle": "Xử lý cổ tức bằng cổ phiếu hoặc thưởng bằng cổ phiếu",
      "actions": [
        "Tại thời điểm nhận cổ tức bằng cổ phiếu: cá nhân chưa phải nộp thuế ngay, chỉ theo dõi số lượng cổ phiếu tăng thêm.",
        "Khi cá nhân chuyển nhượng cổ phiếu đó sau này: tổ chức lưu ký/công ty chứng khoán hoặc cá nhân kê khai nộp đồng thời 5% đầu tư vốn (trên mệnh giá hoặc giá chuyển nhượng nếu thấp hơn) và 0,1% chuyển nhượng chứng khoán."
      ]
    },
    {
      "stepTitle": "Tính thuế TNCN đối với Chuyển nhượng vốn góp vs Chứng khoán",
      "actions": [
        "Chuyển nhượng phần vốn góp (Công ty TNHH): Thuế TNCN = 20% x (Giá chuyển nhượng - Giá mua/vốn góp ban đầu - Chi phí hợp lý liên quan). Nếu cá nhân không cư trú: 0,1% trên tổng giá chuyển nhượng.",
        "Chuyển nhượng chứng khoán (Cổ phần Công ty cổ phần): Thuế TNCN = 0,1% x Giá chuyển nhượng từng lần (không phân biệt lãi hay lỗ)."
      ]
    },
    {
      "stepTitle": "Kê khai tờ khai phù hợp và nộp thuế đúng hạn",
      "actions": [
        "Khấu trừ đầu tư vốn (5%): Doanh nghiệp kê khai trên Mẫu 06/TNCN theo tháng hoặc quý (chung kỳ kê khai TNCN) và nộp NSNN.",
        "Chuyển nhượng vốn góp (20%): Cá nhân (hoặc doanh nghiệp khai thay/nộp thay trước khi làm thủ tục thay đổi ĐKDN) nộp Mẫu 04/CNV-TNCN trong vòng 10 ngày kể từ ngày hợp đồng chuyển nhượng có hiệu lực."
      ]
    },
    {
      "stepTitle": "Hoàn thiện chứng từ và cập nhật sổ cổ đông / GPKD",
      "actions": [
        "Cấp chứng từ khấu trừ thuế TNCN cho cá nhân nếu có yêu cầu.",
        "Lưu biên lai nộp thuế 04/CNV-TNCN vào hồ sơ thay đổi đăng ký kinh doanh tại Sở Kế hoạch và Đầu tư."
      ]
    }
  ],
  "rules": [
    "Thuế TNCN đầu tư vốn (cổ tức tiền mặt, lãi vay cá nhân) = 5% x Tổng số tiền chi trả.",
    "Thuế TNCN chuyển nhượng vốn góp (TNHH, cá nhân cư trú) = 20% x (Giá bán - Giá vốn - Chi phí chuyển nhượng hợp lệ).",
    "Thuế TNCN chuyển nhượng chứng khoán (Công ty cổ phần) = 0,1% x Giá chuyển nhượng từng lần."
  ],
  "pitfalls": [
    "Công ty vay tiền cá nhân (kể cả giám đốc) và trả lãi vay nhưng quên khấu trừ 5% thuế TNCN đầu tư vốn khi chi trả lãi.",
    "Nhầm lẫn áp dụng thuế suất 0,1% cho chuyển nhượng phần vốn góp Công ty TNHH (phải là 20% trên lãi) hoặc áp nhầm 20% cho cổ phần Công ty cổ phần (là 0,1% trên giá bán).",
    "Chủ Công ty TNHH 1TV do cá nhân làm chủ vẫn trích nộp 5% khi rút lợi nhuận sau thuế dẫn đến nộp thừa thuế."
  ],
  "checklist": [
    "Bảng tính khấu trừ thuế TNCN 5% đầu tư vốn (cổ tức/lãi vay) và Tờ khai 06/TNCN.",
    "Hồ sơ kê khai chuyển nhượng vốn Mẫu 04/CNV-TNCN (kèm hợp đồng và chứng từ chứng minh giá vốn).",
    "Giấy nộp tiền NSNN đúng tiểu mục (1004 cho đầu tư vốn, 1005 cho chuyển nhượng vốn).",
    "Chứng từ khấu trừ thuế TNCN điện tử (nếu cá nhân yêu cầu)."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
