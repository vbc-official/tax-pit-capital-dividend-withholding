#!/usr/bin/env python3
"""Python runner and input validator for tax-pit-capital-dividend-withholding."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
