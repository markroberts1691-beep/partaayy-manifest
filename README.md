# partaayy-manifest

Top-level manifest for all Partaayy Productions AI sub-projects.
This repo contains no code — it is the connector and standards authority for all 8 sub-project repos.

---

## Contents

| File | Purpose |
|---|---|
| `manifest.xml` | Machine-readable list of all sub-project repos + Milvus collections |
| `STANDARDS.md` | Development rules all sub-project repos must follow |
| `README.md` | This file — architecture overview and orientation |

---

## Architecture

```
partaayy-manifest/          ← you are here
├── manifest.xml            ← source of truth: repos + collections
├── STANDARDS.md            ← rules for all sub-projects
└── README.md

markroberts1691-beep/
├── partaayy-hud            ← hud_development   → mark_hud_development
├── partaayy-events         ← events_management → mark_events_management
├── partaayy-clothing       ← club_clothing      → mark_club_clothing
├── partaayy-djgear         ← dj_gear_audio_lighting → mark_dj_gear_audio_lighting
├── partaayy-billboards     ← billboard_panels   → mark_billboard_panels
├── partaayy-web-site       ← partaayy_website   → mark_partaayy_website
├── partaayy-roles          ← role_management    → mark_role_management
└── partaayy-calendar       ← live_set_calendar  → mark_live_set_calendar

Zilliz (in05 cluster):
├── mark_hud_development
├── mark_events_management
├── mark_club_clothing
├── mark_dj_gear_audio_lighting
├── mark_billboard_panels
├── mark_partaayy_website
├── mark_role_management
├── mark_live_set_calendar
└── mark_chunk_review       ← Chunk Review Agent correction log
```

---

## For Developers

Before starting any work on a sub-project:
1. Read `STANDARDS.md` — branch rules, Milvus metadata requirements, AI session rules
2. Read `manifest.xml` — find the repo URL and Milvus collection for your sub-project
3. Open the sub-project repo and read its `README.md`

## For AI Sessions

Every AI session must read `STANDARDS.md` and `manifest.xml` before touching any files.
No exceptions.

---

## Embedding Model

`text-embedding-ada-002` (OpenAI) — 1536 dimensions
