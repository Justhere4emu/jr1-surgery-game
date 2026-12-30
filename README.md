# JR1 Surgery Quest

Full gamified **General Surgery & JR1 Night Duty** residency learning PWA — built with **React + TypeScript + Vite + Tailwind CSS + Workbox PWA**.

## What's Inside
- **57 Total Modules** (`49` imported Classic JR1 + `8` brand-new Core General Surgery, Spotter Atlas & Viva/Lab modules)
- **693 Interactive Drills** — zero flattened reveal-answer bugs!
  - `498` MCQs (keyboard shortcuts `A–D` / `1–4`)
  - `86` True 3D Flip Flashcards
  - `42` Interactive Step-Ordering Sequences
  - `41` Interactive Instrument/Tray Loadout Builders
  - `18` Real Medical Image Spotters (zoomable uncropped X-ray, CT, USG, ECG, derm, eye & instrument scans)
  - `4` Progressive Viva/OSCE Oral Stations (rubric checklist scoring)
  - `4` Interactive ABG / Electrolyte / Lab Interpreters
- **Night Shift Pager Simulator**: Multi-call shifts (`23:15 → 06:00`), live ECG bedside monitor, Stability/Trust/Clock meters, combos, XP, Rank Ladder (`Intern` → `Chief Resident`), Residency Badges & Shift Logbook.
- **Abbreviation Legend Drawer**: Searchable `124` surgical & JR1 short forms accessible from any screen + contextual chips on every card.
- **Video Theater**: Verified institutional hubs (`NEJM Videos in Clinical Medicine`, `SAGES`, `Geeky Medics`), offline step-by-step Storyboards, decision checkpoints, plus **Add Your Own YouTube/MP4 URL**.
- **Existing vs. New Toggle**: Switch between `All`, `Old (Classic JR1)`, and `New (Surgery Quest)` views anytime.
- **1-Button Switch to Classic App**: Untouched original app embedded at `./legacy/index.html` (with its own SW disabled so it never conflicts with the new PWA) + floating `← New Game` button.
- **Save Migration**: Import your existing `jr1_save.json` in one tap (merge or replace mode) — preserves all cleared modules, mastery, Red-Tags, streak, and awards legacy XP.

## Commands
```bash
npm install
npm run dev            # Local dev server
npm run validate:data  # Validate all JSON packs, IDs, images, videos & legend
npm run build          # TypeScript check + production PWA build -> dist/
npm run preview        # Preview production build
```

## Deploy (GitHub Pages / Cloudflare Pages)
Configured with `base: './'` for relative paths. Deploy the `dist/` folder directly (or connect to Cloudflare Pages with build command `npm run build` and output directory `dist`).

## Adding More Real Images
1. Put raw images in `C:\JR1Temp\raw_images` with `metadata.json` attribution.
2. Run `python scripts/process_images.py --output public/images`.
3. Add entries to `public/data/new/pack_new_spotters.json` (keep `preserveUncropped: true` for diagnostic scans).
4. Run `npm run validate:data && npm run build`.
