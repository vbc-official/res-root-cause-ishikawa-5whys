# Combining Fishbone (Ishikawa) Diagrams with Iterative 5-Whys Analysis (Kết hợp biểu đồ xương cá Ishikawa với phân tích 5-Whys lặp)

> **Category / Danh mục:** Research, Learning & Critical Thinking | **Repository:** `vbc-official/res-root-cause-ishikawa-5whys` | **License:** MIT

- **EN:** Diagnoses complex operational, quality, or engineering incidents by mapping multi-factor Fishbone categories first and drilling down each branch with evidence-backed 5-Whys.
- **VI:** **Kết hợp biểu đồ xương cá Ishikawa với phân tích 5-Whys lặp** - Chẩn đoán sự cố vận hành, chất lượng hoặc kỹ thuật phức tạp bằng cách phân loại đa nhân tố theo sơ đồ xương cá trước rồi đào sâu từng nhánh bằng 5-Whys có bằng chứng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Combining Fishbone (Ishikawa) Diagrams with Iterative 5-Whys Analysis** (**Kết hợp biểu đồ xương cá Ishikawa với phân tích 5-Whys lặp**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Running post-incident reviews (postmortems) for software outages, manufacturing defects, or missed SLAs.
- Solving recurring operational bottlenecks where quick patches keep failing.
- Preventing teams from prematurely latching onto a single 'human error' cause.

**Sample Prompts (EN / VI):**
- *"Use `res-root-cause-ishikawa-5whys` to execute Combining Fishbone (Ishikawa) Diagrams with Iterative 5-Whys Analysis for my current project."*
- *"Áp dụng skill `res-root-cause-ishikawa-5whys` (Kết hợp biểu đồ xương cá Ishikawa với phân tích 5-Whys lặp) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Combining Fishbone (Ishikawa) Diagrams with Iterative 5-Whys Analysis."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Breadth Before Depth: Use Ishikawa categories first to capture all contributing branches before drilling down with 5-Whys.
- Blameless Systems Focus: Never stop at 'operator error'; ask why the system allowed or induced that error.
- Evidence Verification: Every 'Why' link must be verified by logs, data, or direct observation, not speculation.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Problem Statement** | Specific, measurable defect, incident, or performance gap (what, where, when, magnitude). |
| **Incident Timeline & Evidence** | Logs, metrics, operator observations, or defect records. |
| **System Domain** | Software/SRE, manufacturing, service operations, or business process (selects Fishbone categories). |
| **Scope Boundary** | Whether corrective actions cover immediate containment, systemic fixes, or both. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Problem Statement": "<Specific, measurable defect, incident, or perfor>",
  "Incident Timeline & Evidence": "<Logs, metrics, operator observations, or defect >",
  "System Domain": "<Software/SRE, manufacturing, service operations,>",
  "Scope Boundary": "<Whether corrective actions cover immediate conta>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Write a Crisp, Measurable Problem Statement
  - Define the exact symptom, impact, start/end times, and affected scope without assuming the cause.
  - Separate immediate containment (stop the bleeding) from root-cause investigation.

### Step 2: Build the Fishbone (Ishikawa) Cause Map
  - Organize candidate contributing factors across 6 standard branches (e.g., People/Process, Technology/Tools, Data/Materials, Environment/External, Measurement/Monitoring, Policy/Management).
  - Eliminate unsupported branches using available timeline evidence.

### Step 3: Execute Multi-Branch 5-Whys Drill-Down
  - For each validated contributing branch, ask 'Why did this happen?' iteratively until reaching a controllable systemic root cause.
  - Verify each causal link with concrete evidence ('Because [data/log] shows...').

### Step 4: Validate Root Causes via Reverse Logic
  - Read the causal chain backward ('Root cause X caused Y, which caused Z'); confirm it is both necessary and sufficient.
  - Check whether fixing the identified root cause would prevent recurrence.

### Step 5: Design Corrective & Preventive Actions (CAPA)
  - Map each systemic root cause to a concrete engineering, process, or guardrail fix with an owner and due date.
  - Define a verification check to confirm the fix works in production.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- No-Blame Stopping Rule: 'Human error' or 'forgot to check' is never an acceptable terminal root cause; drill at least 2 more Whys into tooling, training, or safeguards.
- Multi-Root Rule: Complex incidents rarely have 1 root cause; pursue at least 2 distinct Fishbone branches when evidence warrants.
- Reverse-Test Rule: Every 5-Whys chain must pass the 'Therefore' test when read from root cause back up to symptom.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Running a single linear 5-Whys from the start and missing parallel contributing factors.
- [!] Guessing answers to 'Why?' without checking logs or interviewing people involved.
- [!] Writing vague action items ('be more careful next time') instead of structural safeguards.

### Verification Checklist
- [ ] Measurable problem statement and containment summary.
- [ ] Structured Fishbone (Ishikawa) diagram across 6 categories.
- [ ] Evidence-backed 5-Whys chains for all validated contributing branches.
- [ ] Prioritized CAPA action plan with owners, deadlines, and verification checks.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/res-root-cause-ishikawa-5whys.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\res-root-cause-ishikawa-5whys` (Windows) or `~/.gemini/config/plugins/res-root-cause-ishikawa-5whys` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/res-root-cause-ishikawa-5whys/` into `.agents/skills/res-root-cause-ishikawa-5whys` or `.claude/skills/res-root-cause-ishikawa-5whys`.

### Repository Layout / Cấu trúc tệp
```text
res-root-cause-ishikawa-5whys/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/res-root-cause-ishikawa-5whys/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
