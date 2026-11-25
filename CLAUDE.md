# CLAUDE.md

## Routine

After a **significant change** — one that makes something in this file wrong or incomplete (files added/renamed/reorganized, a new convention adopted, git/LFS setup changed) — say which section is affected and ask:

> Would you like to modify `CLAUDE.md` accordingly?

Do not ask on turns that change nothing here (questions, inspection, small edits that fit existing conventions). Keep this file lean — only what's needed to understand the repo.

## Repository nature

A 3D-printable organizer for the centre armrest bin of the **Kia Sorento 2026, India spec** (4th gen MQ4 facelift, right-hand drive). Still at the research stage: no CAD, no STL, no build system, no tests. Do not invent build/lint/test commands.

The bin's interior dimensions are **not published anywhere**. Design numbers must come from in-car measurement, not from the estimated bounds in `docs/measurements.md`.

## Layout

- `docs/measurements.md` — research notes: car identity, bin layout (factory upper tray on side ledges), unverified size bounds from aftermarket listings, sources, and the measure-in-car checklist.

## Git

- Branch `main`. Commits made so far: none.
- Git LFS installed locally; `.gitattributes` routes `*.stl`, `*.3mf`, `*.pdf` to LFS. `*.png` is deliberately **not** routed (small doc images are cheaper as plain blobs). Add any new binary extension to `.gitattributes` **before** its first commit.
