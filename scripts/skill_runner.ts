import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
