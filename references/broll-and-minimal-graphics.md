# B-Roll & Minimal Modern Graphics Guide

Modern top-performing podcast edits follow a **"raw-premium" (Swiss-tech / editorial)** aesthetic: restrained, high-contrast, legible on a phone screen, and visually intentional.

---

## 1. Minimal Modern Design System

### Color Palette
- **Canvas:** Pure black `#000000` (matches CapCut `1204`/`1202` OLED-friendly header framing) or deep matte charcoal `#0A0A0C`.
- **Primary Typography:** Off-white `#F5F5F7` / pure white `#FFFFFF` (high legibility without harsh bloom).
- **Secondary / Eyebrow Labels:** Muted cool gray `#9CA3AF` / `#A1A1AA`.
- **Single Accent Color (max 1 per clip):** Pick one restrained accent based on topic mood:
  - Focus / warning / highlight: Warm amber `#F59E0B`
  - Tech / data / clarity: Crisp ice blue `#38BDF8`
  - Editorial / minimal: Pure white pill `#FFFFFF` with `#0A0A0C` dark text

### Typography Rules
- **Font:** Bundled `assets/fonts/TikTokSans-Medium.ttf` (`TikTokSans-SemiBold.ttf` for handles/punchlines, `Inter-Medium.ttf` fallback) for airy, readable hooks (`x=88`, `56–58px`, `1.46×` line pitch, `--hook-style clean|punch`); clean neo-grotesque sans (`Inter`, `Poppins`, `TikTokSans`) for callouts and stats.
- **Anchored Kinetic Emphasis:** Keep callouts cleanly anchored to a grid—never chaotic, rainbow karaoke flashing all over the screen.
- **Tabular Clarity:** Use short labels (`3–5 words` max per card) + 1 large number or key phrase so viewers absorb it in `< 1.0s`.

### Motion Language
- Smooth **0.25s ease-in / ease-out fades** (`alpha`) and gentle vertical drift (`8–16px` slide) instead of jarring instant cuts on graphics.
- Subtle **Ken Burns push-in (`1.00 → 1.06`)** on static editorial B-roll images or archival visuals so frames never feel dead.
- Optional **12–18fps posterized feel** on stylized documentary cutaways for a Vox / Johnny Harris tactile look.

### YouTube Shorts Safe Zones (`1080×1920`)
Keep all headers, graphics, and captions inside the safe envelope:
- **Top margin:** Clear of top `150px` (status bar / Shorts tab).
- **Bottom margin:** Clear of bottom `380px` (title, channel handle, audio ticker, progress bar).
- **Right edge:** Clear of right `160px` below `y ≈ 950` (Like / Comment / Share / Remix buttons).
- **Safe Graphic Overlay Zone:** `x = 70..900`, `y = 190..1520` (and keep `y = 580..1580` clean for the rounded video window).

---

## 2. Fast Kinetic Stacking & Tactile Analog Texture System (`text_stack` — Default)

Combine **fast word-by-word kinetic typography** with a subtle **analog cotton-paper & 35mm emulsion texture system** (`assets/textures/`, generated cleanly via [generate_textures.py](../scripts/generate_textures.py)) and render through [render_text_stack.py](../scripts/render_text_stack.py):

- **Word-by-Word Kinetic Velocity (`0.12s` Blur-Deblur Pops):**
  - Every spoken word pops in individually on its exact millisecond via **`GaussianBlur(8px → 0px)` + opacity `0% → 100%` + `3px` vertical settle** (`~2.8–3.2` pops/sec, zero stagnant `>0.75s` freezes, zero tacky scale-bounce). Use [build_kinetic_stacks.py](../scripts/build_kinetic_stacks.py) to auto-sync 100% of spoken words without drops.
  - **Asymmetric `2.1×` Hierarchy (`kinetic_stack` & `paper_plate`):** Tuck `Poppins-Medium` (`40–44px`) connectors (`small`) top-left and bottom-right (`align: left/right`, interlocking leading) around bold `Poppins-ExtraBold` (`96–112px`) hero words (`hero` / `bold` / `red` / `gold`), keeping `100%` crisp opacity, zero outlines/boxes, and reserving crimson **`#D9382E`** strictly for `≤ 5%` of words. Legacy mixed-script lockups (`simple`, `tier3`, `bento_left`, `bento_script`) + `Yellowtail` brush accents (`#F5B82E`) and `blur_bg_at` spatial-scatter depth-blur blooms are also supported.
- **Tactile Analog Texture System (`assets/textures/`, `980×1000`):**
  - **`offwhite_paper` (`paper_editorial_light.jpg`):** `#ECECE6` uncoated rag paper with pulp noise & subtle fold shadows cropped at **`10 fps`** (`±10px` boil) + `12 fps` 35mm grain (`8%`), ink **`#141518`** + crimson **`#D9382E`** (`1–2` brief `1.5–2.2s` polarity-reset plates per Short).
  - **`dark_paper` (`paper_charcoal_dark.jpg`):** `#0D0E12` matte linen/charcoal card stock (`10 fps` boil + grain/dust).
  - **A-Roll Analog Pass:** `film_grain_35mm_01..06` (`12 fps`, `soft_light 14%`) + perimeter-biased `film_dust_scratches_01..06` (`10 fps`, `screen 10%`) + soft edge vignette.
  - **Tactile B-Roll Wrap (`broll_windows`):** When `1–2` ultra-short (`1.8–2.2s`) logo-free real stock shots are enabled, lift black floor (`RGB 14`), optionally hold B-roll at `12–15 fps` editorial cadence (`hold_fps`), and wrap with `10 fps` crumpled-paper **`broll_paper_grit`** (`multiply` on midtones) or **`broll_paper_relief`** (`soft_light` on dark footage) + `35mm` grain/dust — while keeping captions razor-crisp at **`29.97 fps` ON TOP**.

---

## 2B. Optional / Opt-In Presets (Only When Explicitly Requested)

### Dark-Cinema Garamond Overlays (`render_cinematic_editorial.py`)
Used only when the user asks for subtle Garamond Italic wall-shadow callouts (`GARAIT.TTF`, `1px` ivory hairlines) alongside separate invert subtitles.

### `kinetic_editorial` Typography Plates (`style=kinetic_editorial`)
Used only when the user explicitly requests heavy Premiere/After Effects plates: stark black `1px` grid (`#050507`) + crimson keyword box (`#D9382E`) and warm `#ECE7D5` editorial parchment cards with `0.18s` directional blur whips and hard cuts back to the speaker.

---

## 3. Advanced B-Roll, Visual Variety & Music Direction

> **Stage 0C Ask Rule:** Always ask the user before rendering/publishing whether they want **Movie B-roll, Anime B-roll, Vector Animation / motion graphics, Real-world B-roll**, or clean speaker-only (honoring any campaign brief restrictions).

> [!CAUTION]
> **Campaign Compliance Override:** Always check the Stage 0 Campaign Compliance Checklist first. If the campaign brief says **"Use real campaign footage"** or rejects **"AI-generated footage"** (common on ClipUp / Whop / Content Rewards briefs), **NEVER** use `image-generator` B-roll or AI video clips.

### Visual Variety — Don't Rely on One Style
When visual variety / B-roll is enabled, combine purposeful visual approaches based on what the speaker is saying—never repeating one single visual style across the whole clip:
- **Movie B-Roll (`SOURCES\Broll\movie broll\`):** Cinematic movie-like footage, dramatic scenes, realistic environments, and emotional storytelling.
- **Anime B-Roll (`SOURCES\Broll\anime broll\`):** Anime-inspired scenes when they help explain emotions, inner conflict, isolation, or abstract storytelling.
- **Vector Animation (`SOURCES\Broll\vector brolls\` or custom animated graphics):** Clean vector illustrations, animated icons, diagrams, symbols, and motion graphics for explaining frameworks, data gaps, or technical concepts.
- **Real-World B-Roll (`SOURCES\Broll\movie broll\` / stock):** Relevant footage of people, cities, offices, technology, and everyday environments.

**Strict Connection Rule:** Never mix visuals randomly. Every cutaway (`1.8–3.0s`) must connect directly to the speaker's exact words and strengthen the message inside the same `980×1000` rounded video window.

### Background Music Variety & Silent-Intro Fix
- **Fix Silent / Delayed Introductions:** Always check the opening `0:00–1.5s` audio (`silencedetect`). Never leave the intro unintentionally silent or wait until mid-video for music to enter—ensure mood-matched background music is audible right from `0:00`.
- **Vary Music Tracks Across Clips:** Do NOT repeat identical music on every Short. Match each clip's emotional tone (suspenseful, emotional, inspirational, energetic, documentary) from `E:\Creatives\VIDEO - HUSTLE\WHOP CLIP\VIDEOS TO BE CLIPED\SOURCES\music\podcast music\` (or job `music\`), ducked cleanly (`-24 LUFS`) under speech while preserving intentional dramatic pauses.

When B-roll IS explicitly requested (never on speaker-first `text_stack` clips unless opted in):
- **Never-Dead B-Roll:** Never hold a motionless still image or a long static B-roll shot on screen without movement or visual purpose.
- Cut **on stressed nouns or visual verbs** (e.g., *"scrolling at 2 AM"*, *"empty notebook"*, *"city skyline at dusk"*) using short, well-timed clips that match the narration.
- Duration: **1.8 to 3.5 seconds** per cutaway. Aim for a meaningful visual transition whenever narration shifts to a new point (every **8–14 seconds** max via B-roll, motion, graphics, text overlays, or camera changes).
- **Mandatory Motion:** Whenever a B-roll scene stays longer than `1.5s`, inject intentional movement via zooms, pans, smooth transitions, animated elements, or changing camera angles—never hold a static image.
- Never use cheesy corporate stock (fake handshakes, smiling office teams). Match the clip's dark/moody editorial tone.

### Where to Source B-Roll
1. **Local Media Folders:** Check user-supplied B-roll folders first, especially `E:\Creatives\VIDEO - HUSTLE\WHOP CLIP\VIDEOS TO BE CLIPED\SOURCES\broll\` (and `SOURCES\` if present). Remember: movie B-roll is only allowed on organic posts, never on "real campaign footage only" briefs.
2. **Topic-Matched Visual Assets & Custom Generation:** When allowed by the Stage 0 Campaign Compliance Checklist, find, download, or custom-generate copyright-safe visual assets that support the scene and Dark-Cinema Editorial palette (`#000000`, `#F7F4EE`, clean monochrome/emerald/amber accents):
   - Floating money, cash, coins, and dollar signs (subtle, dark-graded — never cartoonish).
   - Clouds, smoke, particles, and atmospheric depth overlays.
   - Technology icons, sleek digital interfaces, and futuristic HUD elements.
   - Charts, graphs, statistics, and animated numbers.
   - Minimal arrows, symbols, icons, and infographic elements.
   - Transparent PNG overlays and decorative visual assets chosen strictly by topic and scene (never random clutter).
   Animate all stills via `--broll-json` (`"ken_burns": true`), pans, push-wipes, or layered motion graphics inside the rounded window.
3. **Framing Continuity:** Always place B-roll **inside the same rounded-corner window** (`980×1000`, `roundCorner: 0.18`) beneath the profile header so the layout never jumps awkwardly between aspect ratios.

---

## 4. Sound Design & Audio Polish

1. **Dialogue Loudness:** Normalize speech to **`-14 LUFS` / `-1 dBTP`** (`loudnorm`) so mobile viewers never strain or get blasted.
2. **Jump-Cut Smoothing:** Trim pauses longer than `0.45s` (`--cuts-json`) while keeping `0.08–0.15s` natural micro-breaths and full genuine laughs so speech never sounds robotic.
3. **Subtle Music Bed:** Music is ON by default (`assets/music/default_bed.mp3`). Normalize the music bed to **`-24 LUFS`** (range `-20 LUFS` louder to `-28 LUFS` quieter) with gentle 3–5 dB `sidechaincompress` ducking (`threshold=0.06:ratio=2.5`) triggered by voice.
4. **Subtle `52 Hz` Sub-Breaths (`sfx=subtle`, Default):** Layer only 2–4 clean `52 Hz` warm sub-breaths (`-19 dB`) on hero gold-script lockups. Do **NOT** layer constant ticking, arcade, mechanical ratchet, or whoosh SFX on speaker-first edits.

---

## 5. Opt-In B-Roll Rules (When `broll=minimal|auto` Is Explicitly Requested)

Only apply these extra rules when the user specifically asks for B-roll scenes rather than clean speaker-first `text_stack`:

1. **B-Roll Must Never Feel Dead:** Avoid holding one static shot too long; keep clips short and timed to narration; add zooms, pans, transitions, animated elements, or angle changes whenever a scene needs extra time; use cutaways, overlays, and motion graphics to kill visual dead air.
2. **Sound Design Is Required:** Every B-roll scene must pair ambient/environmental SFX, synchronized transition whooshes, and subtle impacts/UI sounds (where motivated) alongside emotion-matched music—never music alone and never silent B-roll.
3. **Use Graphics and Visual Assets Intentionally:** Source or custom-generate high-quality, copyright-safe overlays (money/coins, smoke/particles, tech/digital elements, charts/stats/animated numbers, arrows/infographic symbols, transparent PNGs) tailored strictly to the narration and brand aesthetic (honoring Stage 0 AI/external-footage bans when active).
4. **Keep the Video Visually Active:** Combine B-roll, subtle camera motion (even in explanatory parts), text callouts highlighting key words/numbers/names/stats, and clean transitions when narration moves to a new point—without repetitive effects or clutter.
5. **B-Roll Scene Output Format (Plan Every Scene With All 7 Fields):**
   1. **Narration or script segment**
   2. **Recommended B-roll footage**
   3. **Suggested movement or animation**
   4. **Sound effects and ambient audio**
   5. **Additional graphics or assets needed**
   6. **Suggested duration**
   7. **Transition to the next scene**
6. **Final 6-Point Quality Check:**
   - Does any B-roll stay too long without meaningful movement?
   - Are there silent scenes that should have sound effects?
   - Are there awkward pauses or visual dead-air moments?
   - Does the sound match the action?
   - Are graphics supporting the story?
   - Does every scene maintain viewer interest?

> **Ultimate Goal:** Create engaging, professional, fast-paced videos where visuals, narration, music, and sound effects work together. Never allow a scene to feel empty, awkward, unnecessarily long, or lifeless.
