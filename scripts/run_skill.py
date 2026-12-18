#!/usr/bin/env python3
"""Python runner and input validator for ceo-annual-shareholder-letter."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "498",
  "slug": "ceo-annual-shareholder-letter",
  "title": "Viết Thư gửi cổ đông, nhân sự và đối tác tổng kết năm minh bạch",
  "description": "Hướng dẫn CEO soạn thảo Bức thư thường niên (Annual Letter) theo phong cách minh bạch, thẳng thắn (kiểu Warren Buffett / Jeff Bezos): tổng kết thành tựu thực chất, thừa nhận sai lầm không né tránh, phân tích bài học và truyền cảm hứng cho tầm nhìn năm mới.",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Số liệu tài chính & Vận hành cả năm",
      "detail": "Doanh thu, lợi nhuận, dòng tiền, số lượng khách hàng, chỉ số giữ chân và các cột mốc lớn."
    },
    {
      "field": "Top 3 thành tựu & Top 3 sai lầm/chưa đạt",
      "detail": "Những quyết định đúng đắn nhất và những bài học đắt giá nhất trong năm qua."
    },
    {
      "field": "Bối cảnh ngành & Chiến lược năm tới",
      "detail": "Xu hướng thị trường năm mới và 3-4 ưu tiên chiến lược trọng tâm (từ OGSM)."
    },
    {
      "field": "Đối tượng nhận thư",
      "detail": "Viết bản chính cho Cổ đông/Nhà đầu tư, hay bản điều chỉnh phù hợp để gửi toàn thể Nhân viên và Đối tác chiến lược."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định thông điệp chủ đạo (Core Theme) của bức thư",
      "actions": [
        "Chọn 01 chủ đề xuyên suốt phản ánh đúng tinh thần của năm qua và định hướng năm tới (ví dụ: 'Năm xây móng kỷ luật', 'Vượt bão giữ lõi', hoặc 'Bước chuyển sang tăng tốc').",
        "Xác định giọng văn chân thành, khiêm tốn khi thắng lợi và bản lĩnh, nhận trách nhiệm trực tiếp khi gặp khó khăn."
      ]
    },
    {
      "stepTitle": "Tổng kết kết quả thực chất bằng con số minh bạch",
      "actions": [
        "Trình bày 4-6 chỉ số cốt lõi nhất (không nhồi nhét hàng chục con số), so sánh thẳng với mục tiêu đầu năm và cùng kỳ năm trước.",
        "Giải thích rõ chất lượng tăng trưởng (từ năng lực lõi hay từ yếu tố may mắn thị trường)."
      ]
    },
    {
      "stepTitle": "Thẳng thắn thừa nhận sai lầm và phân tích bài học (Radical Candor)",
      "actions": [
        "Dành một mục riêng nói về 2-3 việc chưa làm được hoặc quyết định sai lầm của chính CEO/Ban điều hành (không đổ lỗi hoàn toàn cho kinh tế vĩ mô hay cấp dưới).",
        "Chỉ rõ bài học rút ra và hành động đã/đang sửa chữa để người đọc thấy năng lực học hỏi của tổ chức."
      ]
    },
    {
      "stepTitle": "Trình bày Tầm nhìn, Ưu tiên năm mới và Tri ân con người",
      "actions": [
        "Nêu 3 ưu tiên lớn nhất năm tới một cách súc tích, kèm cam kết giữ vững giá trị cốt lõi.",
        "Gửi lời cảm ơn chân thành (nêu câu chuyện cụ thể nếu có) tới đội ngũ nhân sự, khách hàng, đối tác và cổ đông đã đồng hành."
      ]
    },
    {
      "stepTitle": "Biên tập tinh gọn và kiểm tra tính nhất quán số liệu",
      "actions": [
        "Cắt bỏ mọi từ ngữ sáo rỗng, phô trương hoặc đánh bóng quá mức; kiểm tra khớp 100% số liệu với báo cáo tài chính.",
        "Điều chỉnh phiên bản phù hợp (ẩn các số liệu tài chính nhạy cảm nếu công bố rộng rãi cho đối tác bên ngoài) trước khi phát hành."
      ]
    }
  ],
  "rules": [
    "Cấu trúc 5 phần chuẩn: (1) Mở đầu & Thông điệp chủ đạo -> (2) Kết quả thực chất -> (3) Sai lầm & Bài học -> (4) Tầm nhìn & Ưu tiên năm tới -> (5) Tri ân.",
    "Quy tắc 'Tín dụng cho đội ngũ, Trách nhiệm về mình': Thành công thuộc về tập thể và khách hàng; sai lầm chiến lược thuộc về CEO.",
    "Độ dài lý tưởng: 1.000 - 1.800 từ (đọc hết trong 5-7 phút), viết bằng ngôn ngữ rõ ràng, tránh biệt ngữ tài chính rắc rối."
  ],
  "pitfalls": [
    "Chỉ khoe thành tích và giấu nhẹm toàn bộ thất bại, khiến cổ đông và nhân viên mất lòng tin vì thấy bức thư thiếu trung thực.",
    "Đổ lỗi hoàn toàn cho thị trường khó khăn mà không chỉ ra được công ty đã làm gì để thích nghi.",
    "Viết quá dài dòng như một bản báo cáo hành chính khô khan hoặc dùng AI viết giọng văn sáo rỗng, thiếu dấu ấn cá nhân của CEO."
  ],
  "checklist": [
    "Bản thảo hoàn chỉnh Thư gửi Cổ đông / Nhà đầu tư (đầy đủ số liệu tài chính & chiến lược).",
    "Phiên bản điều chỉnh gửi Toàn thể Nhân sự & Đối tác (bảo mật số liệu nhạy cảm).",
    "Bảng đối chiếu số liệu trong thư với Báo cáo tài chính năm.",
    "Kế hoạch phát hành (Email, Town Hall meeting, Báo cáo thường niên)."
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
