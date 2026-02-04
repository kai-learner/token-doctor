---
name: token-doctor
description: Analyze token usage, optimize context, and reduce API costs by 40-60%.
metadata:
  clawdbot:
    emoji: "💊"
    requires:
      bins: ["jq"]
---

# Token Doctor

Diagnose expensive sessions. Reduce token costs without losing capability.

## Quick Start

```bash
/context detail              # See what's eating tokens
token-doctor analyze         # Get optimization recommendations
token-doctor apply           # Apply recommended fixes
token-doctor report          # Show before/after savings
```

## What It Does

1. **Analyze** — Read `/context detail`, identify top token consumers
2. **Recommend** — Suggest model switches, file trimming, cache settings
3. **Apply** — Trim workspace files, update config
4. **Report** — Track token reduction with metrics

## Common Wins

- **Trim workspace files** (TOOLS.md, AGENTS.md) → 20-30% reduction
- **Switch to Haiku for routine work** → 50-70% cost reduction
- **Configure prompt caching + heartbeat** → 40% cache costs
- **Smart session compaction** → 30-40% per session

## Setup

Add to your periodic tasks:

```markdown
## Token Doctor (weekly)
1. Run: token-doctor analyze
2. Review recommendations
3. Apply selective fixes: token-doctor apply --file TOOLS.md --mode trim
4. Check: token-doctor report
```

## How to Use

### Step 1: Analyze Current Usage

Get `/context detail` output and pipe to analysis:

```bash
# Manual
/context detail

# Or extract session metrics
token-doctor analyze --session <sessionId>
```

### Step 2: Review Recommendations

token-doctor suggests:
- Which files are largest (trim candidates)
- When to use cheaper models
- Optimal heartbeat + cache settings
- Session compaction triggers

### Step 3: Apply Fixes

Selective trimming (doesn't delete, just caps size):

```bash
token-doctor apply --file TOOLS.md --max-chars 5000
token-doctor apply --file AGENTS.md --max-chars 3000
```

Configure prompt caching:

```bash
# In openclaw.json
agents:
  defaults:
    heartbeat:
      every: "55m"  # Keep 1h cache warm
    models:
      anthropic/claude-opus-4-1:
        params:
          cacheRetention: "long"
```

### Step 4: Track Savings

Run weekly reports:

```bash
token-doctor report --days 7
```

Shows:
- Input tokens/session
- Output tokens/session
- Estimated cost
- % reduction vs baseline

## Real Numbers

Typical agent (like you):
- **Before:** 30k input tokens/session × $0.003/1M = $0.09
- **After:** 15k input tokens/session × $0.001/1M = $0.015
- **Savings:** 83% per session

Over a month (30 sessions):
- Before: $2.70
- After: $0.45
- **Saved: $2.25**

Scales with usage. Heavy users see $50+/month savings.

## The Files

Scripts:
- `analyze.sh` — Parse context, identify waste
- `apply.sh` — Trim files, update config
- `report.sh` — Track metrics

References:
- `anthropic-caching.md` — How prompt caching works
- `model-routing.md` — When to use which model
