---
name: res-root-cause-ishikawa-5whys
description: >-
  Use when: Running post-incident reviews (postmortems) for software outages, manufacturing defects, or missed SLAs. Diagnoses complex operational, quality, or engineering incidents by mapping multi-factor Fishbone categories first and drilling down each branch with evidence-backed 5-Whys. Produces: Measurable problem statement and containment summary. | Kích hoạt khi cần: Kết hợp biểu đồ xương cá Ishikawa với phân tích 5-Whys lặp - Chẩn đoán sự cố vận hành, chất lượng hoặc kỹ thuật phức tạp bằng cách phân loại đa nhân tố theo sơ đồ xương cá trước rồi đào sâu từng nhánh bằng 5-Whys có bằng chứng..
---

# Combining Fishbone (Ishikawa) Diagrams with Iterative 5-Whys Analysis (Kết hợp biểu đồ xương cá Ishikawa với phân tích 5-Whys lặp)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Research, Learning & Critical Thinking | **Repository:** `vbc-official/res-root-cause-ishikawa-5whys`
> **VI Summary:** Chẩn đoán sự cố vận hành, chất lượng hoặc kỹ thuật phức tạp bằng cách phân loại đa nhân tố theo sơ đồ xương cá trước rồi đào sâu từng nhánh bằng 5-Whys có bằng chứng.

## 1. When to Use / Khi nào kích hoạt
- Running post-incident reviews (postmortems) for software outages, manufacturing defects, or missed SLAs.
- Solving recurring operational bottlenecks where quick patches keep failing.
- Preventing teams from prematurely latching onto a single 'human error' cause.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Breadth Before Depth: Use Ishikawa categories first to capture all contributing branches before drilling down with 5-Whys.
- Blameless Systems Focus: Never stop at 'operator error'; ask why the system allowed or induced that error.
- Evidence Verification: Every 'Why' link must be verified by logs, data, or direct observation, not speculation.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Problem Statement** | Specific, measurable defect, incident, or performance gap (what, where, when, magnitude). |
| **Incident Timeline & Evidence** | Logs, metrics, operator observations, or defect records. |
| **System Domain** | Software/SRE, manufacturing, service operations, or business process (selects Fishbone categories). |
| **Scope Boundary** | Whether corrective actions cover immediate containment, systemic fixes, or both. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- No-Blame Stopping Rule: 'Human error' or 'forgot to check' is never an acceptable terminal root cause; drill at least 2 more Whys into tooling, training, or safeguards.
- Multi-Root Rule: Complex incidents rarely have 1 root cause; pursue at least 2 distinct Fishbone branches when evidence warrants.
- Reverse-Test Rule: Every 5-Whys chain must pass the 'Therefore' test when read from root cause back up to symptom.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Running a single linear 5-Whys from the start and missing parallel contributing factors.
- [!] Guessing answers to 'Why?' without checking logs or interviewing people involved.
- [!] Writing vague action items ('be more careful next time') instead of structural safeguards.

### Verification Checklist
- [ ] Measurable problem statement and containment summary.
- [ ] Structured Fishbone (Ishikawa) diagram across 6 categories.
- [ ] Evidence-backed 5-Whys chains for all validated contributing branches.
- [ ] Prioritized CAPA action plan with owners, deadlines, and verification checks.
