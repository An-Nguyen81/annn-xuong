# MULTI-BRANCH CONTENT SYSTEM
## ANNN Content Production & Distribution Architecture
**Version:** 1.0 | **Date:** 2026-10-21

---

## 1. ARCHITECTURE OVERVIEW

```
┌─────────────────────────────────────────────────────┐
│               CONTENT ENGINE                        │
│                                                     │
│  Brief → Research → Draft → DNA Check → Review     │
│       → Approve → Format → Publish → Measure       │
└──────────┬──────────────────┬──────────────────────┘
           │                  │
    ┌──────▼──────┐    ┌──────▼──────┐
    │ BRANCH-SPECIFIC│   │  SHARED     │
    │  PRODUCTION   │   │ TEMPLATES   │
    │               │   │             │
    │ BĐS: TVC video│   │ Blog posts  │
    │ Tử Vi: articles│  │ Reports     │
    │ Media: plans  │   │ Social posts│
    └──────────────┘   └────────────┘
```

---

## 2. CONTENT TYPES PER BRANCH

### 2.1 Bất Động Sản (Real Estate)

| Content Type | Format | Platform | Autonomy | Approval |
|-------------|--------|---------|---------|---------|
| TVC video (full) | MP4 1920×1080 | Client delivery | L2 (production) | Owner pre-delivery |
| TVC video (teaser) | MP4 various | Social + client | L2 | Owner pre-delivery |
| Regional connectivity report | PDF/Markdown | Client supplement | L1 | Owner |
| Project fact sheet | Document | Client | L1 | Owner |
| Investment brief | Document | Investor | L1 | Owner mandatory |

**Production engine:** `real-estate-cinematic/` — existing Python/FFmpeg pipeline  
**New projects:** require `profile.json` + `plan.json` + verified facts before engine run

### 2.2 Senior Media Planner [PLANNED]

| Content Type | Format | Platform | Autonomy | Approval |
|-------------|--------|---------|---------|---------|
| Media plan | Document | Client | L1 | Owner mandatory |
| Campaign brief | Document | Internal/client | L1 | Owner |
| Performance report | Document/Dashboard | Client | L1 | Owner |
| [OWNER INPUT REQUIRED] | ... | ... | ... | ... |

### 2.3 Tử Vi [PLANNED]

| Content Type | Format | Platform | Autonomy | Approval |
|-------------|--------|---------|---------|---------|
| [OWNER INPUT REQUIRED] | ... | ... | ... | ... |

---

## 3. CONTENT PRODUCTION PIPELINE

```python
class ContentPipeline:
    """Universal pipeline for all content types"""
    
    stages = [
        Stage("brief",     "Define content requirements and constraints"),
        Stage("research",  "Gather supporting facts and context"),
        Stage("draft",     "Produce initial content draft"),
        Stage("dna_check", "Validate against owner DNA/voice"),
        Stage("qa_review", "Quality assurance check"),
        Stage("approve",   "Owner approval gate (if required)"),
        Stage("format",    "Render to final format"),
        Stage("deliver",   "Publish or deliver to target"),
        Stage("measure",   "Record metrics and feedback"),
    ]
    
    def skip_stages(self, content_type: str, autonomy_level: str) -> list[str]:
        """Some stages are optional based on content type and autonomy"""
        skips = []
        
        if autonomy_level in ["L0", "L1"]:
            skips.append("deliver")  # Never auto-deliver; always needs approval
        
        if content_type == "INTERNAL_REPORT":
            skips.append("approve")  # Internal reports don't need owner approval
        
        return skips
```

---

## 4. DNA VOICE CHECK

Before any content enters the approval queue, it must pass a voice consistency check:

```python
async def check_dna_voice(content: str, branch_id: str) -> DNACheckResult:
    """
    Compare content against owner's editorial DNA.
    Returns pass/fail with specific issues flagged.
    """
    
    dna = await get_dna(branch_id)
    
    prompt = f"""
    You are a strict editorial reviewer for ANNN brand.
    
    ANNN DNA for this branch:
    - Tone: {dna.tone}
    - Evidence standard: {dna.evidence_standard}
    - Language style: {dna.language_style}
    - Red lines: {dna.red_lines}
    
    Review this content:
    ---
    {content}
    ---
    
    Check:
    1. Does it match the stated tone? (Yes/No + example)
    2. Are all factual claims cited? (Yes/No + uncited claims)
    3. Does it respect all red lines? (Yes/No + violations)
    4. Would the owner recognize this as their voice? (Yes/No + explanation)
    
    Return JSON: {{
        "passes": bool,
        "tone_ok": bool, "tone_issues": [...],
        "citations_ok": bool, "uncited_claims": [...],
        "red_lines_ok": bool, "violations": [...],
        "voice_authentic": bool, "voice_notes": str
    }}
    """
    
    return await claude_haiku(prompt)  # Haiku sufficient for structured check
```

---

## 5. CONTENT CALENDAR SYSTEM

```yaml
content_calendar:
  # Per-branch weekly cadence
  real_estate:
    monday: "Review active projects; update delivery status"
    wednesday: "Research regional/market updates"
    friday: "Archive completed deliveries; prep next week"
    
  media_planner:  # [OWNER INPUT REQUIRED]
    cadence: "[...]"
    
  tu_vi:  # [OWNER INPUT REQUIRED]
    cadence: "[...]"
    
  # Monthly
  all_branches:
    month_start: "Generate initiative proposals for the month"
    month_end: "Produce branch performance report"
```

---

## 6. CONTENT ASSET MANAGEMENT

```
ANNN Asset Registry
├── real-estate/
│   ├── videos/
│   │   ├── [project-id]/
│   │   │   ├── delivery/        (final approved files)
│   │   │   ├── exports/         (intermediate exports)
│   │   │   └── source-images/   (read-only originals)
│   └── reports/
│       └── [date]-[project].pdf
├── media-planner/
│   └── ...
├── tu-vi/
│   └── ...
└── shared/
    ├── brand/                   (logos, fonts, brand assets)
    └── templates/               (reusable content templates)
```

All assets indexed in `assets` table with:
- Local file path
- Google Drive file ID (backup)
- Branch and project references
- Status: draft | approved | delivered | archived

---

## 7. REPURPOSING ENGINE

Content created for one branch can be adapted for another with explicit configuration:

```python
async def repurpose_content(
    source_asset_id: str,
    target_branch_id: str,
    target_format: str,
    adaptation_notes: str
) -> Asset:
    """
    Adapt an approved asset for use in another branch.
    Always requires explicit approval before delivery.
    """
    source = await get_asset(source_asset_id)
    
    # Source must be approved
    assert source.status == "approved"
    
    # Fetch target branch DNA for voice adaptation
    target_dna = await get_dna(target_branch_id)
    
    adapted = await claude_sonnet(f"""
    Adapt the following content for use in the {target_branch_id} branch.
    
    Adaptation guidance: {adaptation_notes}
    Target tone: {target_dna.tone}
    Target format: {target_format}
    
    Original content:
    {source.content}
    
    Important: Maintain factual accuracy. Do not add new facts.
    Mark any section needing owner review as [REVIEW NEEDED].
    """)
    
    return await save_draft_asset(
        branch_id=target_branch_id,
        content=adapted,
        source_asset_id=source_asset_id,
        requires_approval=True
    )
```

---

## 8. PERFORMANCE MEASUREMENT

After content is delivered, the system tracks:

```python
@dataclass
class ContentMetrics:
    asset_id: str
    branch_id: str
    
    # Production metrics
    time_to_draft_hours: float
    revision_count: int
    owner_approval_cycles: int
    
    # Quality metrics (if available)
    client_feedback: Optional[str]
    client_satisfaction: Optional[int]  # 1–5
    
    # Business metrics (branch-specific)
    # Real estate: Did the video contribute to project interest?
    # Media planner: Did the plan get approved?
    business_outcome: Optional[str]
    
    # Retrospective note
    lessons_learned: Optional[str]
```

These metrics feed the Initiative Engine to improve future content proposals.
