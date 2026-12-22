---
name: claude-animation-kit
description: Local animation kit folder with bundled fonts, anim.py and words.py helpers, and Node dependencies (three, playwright, Montserrat). Use when a motion or animation task needs these local assets, after auditing the scripts. Not for running its setup scripts unreviewed.
---

# claude-animation-kit

Local asset kit attributed to the motion/animation employees (Inès ZANNOU and team).

Contents verified 19 Dec 2026 by file listing only: `anim.py`, `words.py`, bundled fonts with their OFL licence texts, and `package.json` declaring three, playwright and Montserrat.

Rules:
- Audit `anim.py`, `words.py`, `setup.sh` and `setup.ps1` before executing anything; nothing in this folder has been run.
- Respect the bundled font licences (OFL texts in `fonts/`).
- [nom]'s video rule applies: 720p by default, no watermark, image-to-video for generated clips.
- Prefer the dedicated animation skills (claude-animation, motion and GSAP skills) for method; this kit is assets and helpers, not a method on its own.
