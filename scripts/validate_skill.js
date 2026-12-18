#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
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
