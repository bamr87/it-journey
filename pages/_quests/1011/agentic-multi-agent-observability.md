---
title: 'The Scribe''s Codex: Observability in Multi-Agent Systems'
description: 'Add observability to multi-agent GitHub workflows by correlating traces across agents, detecting inter-agent failures, and building a unified audit log.'
date: '2026-05-17T00:00:00.000Z'
preview: /images/previews/agentic-multi-agent-observability.png
level: '1011'
difficulty: 🔴 Hard
estimated_time: 1-2 hours
primary_technology: github-copilot
quest_type: main_quest
fmContentType: quest
mermaid: true
skill_focus: devops
learning_style: hands-on
quest_series: agentic-ai-mastery
quest_line: gh-600
quest_arc: The Agentic Codex
sub_title: 'Level 1011 Quest 3/4 — Domain 5: Multi-Agent Systems'
excerpt: The Scribe sits at the centre of the Council Chambers, watching every messenger arrive and depart. Without the Scribe's Codex, no one knows which agent did what, and failures become unsolvable mysteries.
author: IT-Journey Team
tags:
- '1011'
- agentic-ai
- multi-agent
- observability
- gh-600
- main_quest
- hands-on
categories:
- Quests
- Agentic-AI
- Hard
keywords:
  primary:
  - gh-600
  - multi-agent observability
  secondary:
  - distributed tracing
  - agent audit log
  - correlation id
lastmod: '2026-12-26T00:00:00.000Z'
permalink: /quests/1011/agentic-multi-agent-observability/
quest_dependencies:
  required_quests:
  - /quests/1011/agentic-multi-agent-orchestration-patterns/
  unlocks_quests:
  - /quests/1011/agentic-multi-agent-failure-recovery/
  recommended_quests: []
rewards:
  badges:
  - 📜 The Scribe
  skills_unlocked:
  - 🔗 Correlation Tracing
  - 📊 Multi-Agent Audit
  progression_points: 100
prerequisites:
  knowledge_requirements:
  - Completed Q14 (Multi-Agent Orchestration Patterns)
  - Understanding of GitHub Actions artifacts and logs
  system_requirements:
  - GitHub repository with multi-agent workflows configured
validation_criteria:
  completion_requirements:
  - Correlation ID propagated across all agents in a workflow
  - Unified audit log generated from sub-agent traces
  - At least one inter-agent failure detected using the audit log
comments: true
draft: false
redirect_from:
- /quests/gh-600/agentic-multi-agent-observability/
layout: quest
---
*The Scribes of the Codex inscribe every action, every decision, every message that passes through the Council Chambers. Not to judge — but to know. When something goes wrong and three agents point at each other, the Scribe opens the Codex, finds the exact message where the failure began, and settles the matter in moments.*

## 🗺️ Quest Network Position

```mermaid
graph LR
    Q14[✅ Q14: Council of Many] --> Q15[🎯 Q15: Scribe's Codex]
    Q15 --> Q16[🔜 Q16: Fallen Familiars]
    style Q15 fill:#4CAF50,stroke:#2E7D32,stroke-width:4px,color:#fff
```

## 🎯 Quest Objectives

- [ ] **Design a correlation ID scheme** — propagate a single trace ID across all agents in a workflow
- [ ] **Instrument sub-agents** — each agent writes structured trace entries with the correlation ID
- [ ] **Aggregate traces** — orchestrator collects all sub-agent traces into a unified audit log
- [ ] **Query the audit log** — extract the sequence of events for a specific task
- [ ] **Detect inter-agent failure** — use the audit log to find where a multi-agent chain broke

You can't debug what you can't see. In this quest you'll become the Scribe: you'll thread one ID through every agent, record each action in a shared format, and merge the traces into an audit log you can actually query.

## 🧙‍♂️ Chapter 1: Correlation IDs: The Thread Through the Maze

Every multi-agent operation you run needs one identifier that travels through every agent:

{% raw %}
```yaml
# .github/workflows/orchestrator-with-tracing.yml
name: Multi-Agent with Observability

on:
  issues:
    types: [labeled]

jobs:
  orchestrate:
    runs-on: ubuntu-latest
    outputs:
      correlation_id: ${{ steps.init_trace.outputs.correlation_id }}
    steps:
      - name: Initialise correlation ID
        id: init_trace
        run: |
          # Create a unique correlation ID for this entire multi-agent operation
          CORRELATION_ID="task-${{ github.event.issue.number }}-${{ github.run_id }}"
          echo "correlation_id=$CORRELATION_ID" >> "$GITHUB_OUTPUT"
          echo "🔗 Correlation ID: $CORRELATION_ID"

  sub-agent-1:
    needs: orchestrate
    runs-on: ubuntu-latest
    env:
      CORRELATION_ID: ${{ needs.orchestrate.outputs.correlation_id }}
    steps:
      - name: Execute with tracing
        run: |
          echo "=== Sub-Agent 1 | $CORRELATION_ID ==="
          # All log lines include the correlation ID
          python3 work/gh-600/scripts/traced_subtask.py \
            --correlation-id "$CORRELATION_ID" \
            --subtask "analysis" \
            --output "trace-analysis-$CORRELATION_ID.jsonl"

      - uses: actions/upload-artifact@v7
        with:
          name: trace-${{ env.CORRELATION_ID }}-analysis
          path: "trace-analysis-${{ env.CORRELATION_ID }}.jsonl"
```
{% endraw %}

> **`traced_subtask.py` is a thin CLI wrapper around `trace_writer.py`.**
> The workflow above calls `work/gh-600/scripts/traced_subtask.py`, which is not a
> separate tool — it runs your sub-task and emits trace entries using the
> `trace_writer.py` module defined in Chapter 2. Its full code is given at the end of
> Chapter 2 so the workflow's `run:` step produces the exact `--output` file that the
> `upload-artifact` step then uploads. Both scripts must exist under
> `work/gh-600/scripts/` before the workflow runs.

---

## 🧙‍♂️ Chapter 2: Structured Trace Entry Format

Make every agent action emit a structured trace entry:

```python
# work/gh-600/scripts/trace_writer.py
"""Writes structured trace entries for agent observability."""

import json
import os
from datetime import datetime, timezone
from typing import Any


def write_trace(
    correlation_id: str,
    agent_id: str,
    action: str,
    status: str,
    details: dict[str, Any] | None = None,
    output_file: str | None = None
) -> dict:
    """Write a single trace entry."""
    entry = {
        "correlation_id": correlation_id,
        "agent_id": agent_id,
        "action": action,
        "status": status,          # started | completed | failed | skipped
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "run_id": os.environ.get("GITHUB_RUN_ID", "local"),
        "details": details or {}
    }
    
    print(f"[TRACE] {correlation_id} | {agent_id} | {action} | {status}")
    
    if output_file:
        # Append to JSONL trace file
        with open(output_file, "a") as f:
            f.write(json.dumps(entry) + "\n")
    
    return entry


# Usage example
if __name__ == "__main__":
    cid = os.environ.get("CORRELATION_ID", "local-test")
    
    write_trace(cid, "analysis-agent", "read-issue", "completed",
                {"issue_number": 42, "files_found": 5},
                f"trace-{cid}.jsonl")
    
    write_trace(cid, "analysis-agent", "write-report", "completed",
                {"report_path": "analysis-report.json"},
                f"trace-{cid}.jsonl")
```

The workflow in Chapter 1 invokes the wrapper below, which accepts the exact `--correlation-id`, `--subtask`, and `--output` flags the `run:` step passes and writes to that `--output` path:

```python
# work/gh-600/scripts/traced_subtask.py
"""Thin CLI wrapper: runs a sub-task and emits trace entries via trace_writer."""

import argparse

from trace_writer import write_trace


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--correlation-id", required=True)
    parser.add_argument("--subtask", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    agent_id = f"{args.subtask}-agent"
    write_trace(args.correlation_id, agent_id, args.subtask, "started",
                output_file=args.output)

    # ... your real sub-task work happens here ...

    write_trace(args.correlation_id, agent_id, args.subtask, "completed",
                {"subtask": args.subtask}, args.output)


if __name__ == "__main__":
    main()
```

---

## 🧙‍♂️ Chapter 3: Aggregating the Unified Audit Log

> **Exercise 15.1:** Create the aggregator that combines all sub-agent traces.

```python
# work/gh-600/scripts/aggregate_traces.py
"""Aggregates trace files from all sub-agents into a unified audit log."""

import argparse
import json
import os
from pathlib import Path


def aggregate_traces(traces_dir: str, output_file: str, correlation_id: str) -> None:
    """Read all trace files and produce a unified, time-sorted audit log."""
    all_entries = []
    
    trace_files = list(Path(traces_dir).rglob("*.jsonl"))
    print(f"Found {len(trace_files)} trace files")
    
    for trace_file in trace_files:
        with open(trace_file) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    entry = json.loads(line)
                    if entry.get("correlation_id") == correlation_id:
                        all_entries.append(entry)
                except json.JSONDecodeError:
                    print(f"Warning: Could not parse trace entry: {line[:100]}")
    
    # Sort by timestamp
    all_entries.sort(key=lambda x: x.get("timestamp", ""))
    
    audit_log = {
        "correlation_id": correlation_id,
        "total_events": len(all_entries),
        "agents_involved": list({e["agent_id"] for e in all_entries}),
        "timeline": all_entries
    }
    
    with open(output_file, "w") as f:
        json.dump(audit_log, f, indent=2)
    
    print(f"✅ Unified audit log written: {len(all_entries)} events across {len(audit_log['agents_involved'])} agents")
    
    # Check for failures
    failures = [e for e in all_entries if e["status"] == "failed"]
    if failures:
        print(f"\n⚠️  {len(failures)} failure events detected:")
        for f in failures:
            print(f"  - {f['agent_id']} | {f['action']} | {f['timestamp']}")
    else:
        print("✅ No failures detected in trace")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--traces-dir", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--correlation-id", required=True)
    args = parser.parse_args()
    
    aggregate_traces(args.traces_dir, args.output, args.correlation_id)
```

---

## 🧙‍♂️ Chapter 4: Querying the Audit Log

> **Exercise 15.2:** Query the audit log to reconstruct the event sequence for a task.

```bash
# Find all events for a specific agent
jq '.timeline[] | select(.agent_id == "analysis-agent")' audit-log.json

# Find all failures
jq '.timeline[] | select(.status == "failed")' audit-log.json

# Reconstruct the event sequence in human-readable form
jq -r '.timeline[] | "\(.timestamp | split("T")[1][:8]) [\(.agent_id)] \(.action) → \(.status)"' audit-log.json
```

---

## 🤝 Quest Completion Checklist

```bash
python3 scripts/validate_quest.py --quest q15
# ✅ Correlation ID: propagated in orchestrator workflow
# ✅ Trace writer: trace_writer.py present
# ✅ Aggregator: aggregate_traces.py present
# ✅ Audit log: sample audit-log.json with multi-agent events
# 🏆 Quest Q15 complete!
```

## 🏆 Quest Rewards & Achievements

| Reward | Details |
|---|---|
| 📜 The Scribe Badge | Earned on completion |
| 🔗 Correlation Tracing | Skill unlocked |
| 100 XP | Added to Level 1011 total |
| Unlocks | [Q16: When Familiars Fall](/quests/1011/agentic-multi-agent-failure-recovery/) |

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 1011 - Feature Development]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Study track:** [[The Agentic Codex: GH-600 Study Hub]] · [[GH-600 Agentic AI Quick-Reference Notes]] **Prerequisites:** [[The Council of Many: Multi-Agent Orchestration Patterns]] **Unlocks:** [[When Familiars Fall: Multi-Agent Failure Recovery]] **Sequel quests:** [[When Familiars Fall: Multi-Agent Failure Recovery]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]

