#!/usr/bin/env python3
"""Python runner and input validator for res-root-cause-ishikawa-5whys."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "473",
  "slug": "res-root-cause-ishikawa-5whys",
  "title": "Combining Fishbone (Ishikawa) Diagrams with Iterative 5-Whys Analysis",
  "description": "Diagnoses complex operational, quality, or engineering incidents by mapping multi-factor Fishbone categories first and drilling down each branch with evidence-backed 5-Whys.",
  "category": "Research, Learning & Critical Thinking",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Problem Statement",
      "detail": "Specific, measurable defect, incident, or performance gap (what, where, when, magnitude)."
    },
    {
      "field": "Incident Timeline & Evidence",
      "detail": "Logs, metrics, operator observations, or defect records."
    },
    {
      "field": "System Domain",
      "detail": "Software/SRE, manufacturing, service operations, or business process (selects Fishbone categories)."
    },
    {
      "field": "Scope Boundary",
      "detail": "Whether corrective actions cover immediate containment, systemic fixes, or both."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Write a Crisp, Measurable Problem Statement",
      "actions": [
        "Define the exact symptom, impact, start/end times, and affected scope without assuming the cause.",
        "Separate immediate containment (stop the bleeding) from root-cause investigation."
      ]
    },
    {
      "stepTitle": "Build the Fishbone (Ishikawa) Cause Map",
      "actions": [
        "Organize candidate contributing factors across 6 standard branches (e.g., People/Process, Technology/Tools, Data/Materials, Environment/External, Measurement/Monitoring, Policy/Management).",
        "Eliminate unsupported branches using available timeline evidence."
      ]
    },
    {
      "stepTitle": "Execute Multi-Branch 5-Whys Drill-Down",
      "actions": [
        "For each validated contributing branch, ask 'Why did this happen?' iteratively until reaching a controllable systemic root cause.",
        "Verify each causal link with concrete evidence ('Because [data/log] shows...')."
      ]
    },
    {
      "stepTitle": "Validate Root Causes via Reverse Logic",
      "actions": [
        "Read the causal chain backward ('Root cause X caused Y, which caused Z'); confirm it is both necessary and sufficient.",
        "Check whether fixing the identified root cause would prevent recurrence."
      ]
    },
    {
      "stepTitle": "Design Corrective & Preventive Actions (CAPA)",
      "actions": [
        "Map each systemic root cause to a concrete engineering, process, or guardrail fix with an owner and due date.",
        "Define a verification check to confirm the fix works in production."
      ]
    }
  ],
  "rules": [
    "No-Blame Stopping Rule: 'Human error' or 'forgot to check' is never an acceptable terminal root cause; drill at least 2 more Whys into tooling, training, or safeguards.",
    "Multi-Root Rule: Complex incidents rarely have 1 root cause; pursue at least 2 distinct Fishbone branches when evidence warrants.",
    "Reverse-Test Rule: Every 5-Whys chain must pass the 'Therefore' test when read from root cause back up to symptom."
  ],
  "pitfalls": [
    "Running a single linear 5-Whys from the start and missing parallel contributing factors.",
    "Guessing answers to 'Why?' without checking logs or interviewing people involved.",
    "Writing vague action items ('be more careful next time') instead of structural safeguards."
  ],
  "checklist": [
    "Measurable problem statement and containment summary.",
    "Structured Fishbone (Ishikawa) diagram across 6 categories.",
    "Evidence-backed 5-Whys chains for all validated contributing branches.",
    "Prioritized CAPA action plan with owners, deadlines, and verification checks."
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
