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
- **Font:** `TikTok-Display-Medium.ttf` (CapCut `1204` default) for hooks and headers; clean neo-grotesque sans (`Inter`, `Segoe UI`, `TikTok-Display-Medium`) for callouts and stats.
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

## 2. Dark-Cinema Editorial Typography (Default)

Use [render_cinematic_editorial.py](../scripts/render_cinematic_editorial.py) (`--editorial-json`) instead of boxy SaaS UI cards (`--graphics-json`), colored checkboxes, or app badges:
- **Typography Pairing:** Classical **Garamond Italic** (`GARAIT.TTF`, `58–68px`, warm ivory `#F7F4EE`) for key pillars/accents paired with wide-tracked **Poppins Light/Medium** (`13–15px`) eyebrows/credits and delicate `1px` ivory hairlines (`width: 52–72px`).
- **Optical Defocus Reveals:** Animate titles via camera-focus blur (`GaussianBlur 10px → 0px` over `0.45s` `ease_out_expo`, subtle `10px` vertical settle)—zero bouncy cartoon overshoots or rectangular borders.
- **Film Grade & Vignette:** Apply muted saturation (`0.74`), cinema contrast (`1.08`), subtle 35mm grain (`noise=3`), and soft perimeter vignette inside the `980×1000` rounded window, plus `52 Hz` warm sub-breaths (`-17 dB`) instead of UI click SFX.
- **Placement Discipline:** Keep 90% of the frame clean on the speaker's face; place `pillar` titles in open upper-left/right wall shadows (`y=800`, clear of mic boom arms), `credit` in the lower-left shadow (`y=1308`), and `closing` summaries in the pure-black lower OLED margin (`y=1615`).

*(Legacy UI cards via `render_podcast_clip.py --graphics-json` — `stat_card`, `callout`, `lower_third` — remain available only when the user explicitly requests dashboard/UI graphics.)*

---

## 2B. `kinetic_editorial` Style Preset (High-Contrast Tactile Typography)

When `style=kinetic_editorial` is selected (for modern Premiere/After Effects editorial pacing across business, psychology, or philosophy podcasts):

- **Rock-Solid Camera Framing:** Lock the speaker dead-center (`--camera-mode punch_cuts` or `slow_push` + `--crop-x`), using 1-way slow creeps (`1.04 → 1.09`) or motivated B-cam tight punch-ins (`1.16`). Never run erratic face-tracking or yo-yo zoom pulses on locked-off studio cameras.
- **Stark Black `1px` Architectural Grid Plate:** Pure black `#050507` canvas with delicate `1px` charcoal grid lines (`#1B1E26`), stacked crisp white sans text, and **one pivotal keyword** framed inside a sharp crimson (`#D9382E`) or amber (`#E5A93C`) highlight box.
- **Warm Editorial Parchment Plate (`#ECE7D5`):** Stark charcoal ink (`#111111`) building word-by-word on cadence and landing on a classical **Garamond Italic** hero word + `1px` rule — creating an unmistakable high-craft brightness reset between dark speaker shots.
- **Motivated Mixed Transitions:** Enter major kinetic plates with a snappy `0.18s` horizontal directional motion-blur whip (`whip_blur`) or clean dissolve; return back to the speaker via a **clean hard cut** so authority resets instantly without "elevator wipe" fatigue.

---

## 3. Strategic B-Roll Integration

> [!CAUTION]
> **Campaign Compliance Override:** Always check the Stage 0 Campaign Compliance Checklist first. If the campaign brief says **"Use real campaign footage"** or rejects **"AI-generated footage"** (common on ClipUp / Whop / Content Rewards briefs), **NEVER** use `image-generator` B-roll or AI video clips. Rely strictly on real podcast footage (dynamic framing, subtle push-ins, reaction cuts) plus clean non-AI minimal typographic `stat_card` / `callout` / `lower_third` overlays.

B-roll is **narrative reinforcement**, not wallpaper.

### When to Cut to B-Roll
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

## 4. Sound Design & Audio Polish (Required)

1. **Dialogue Loudness:** Normalize speech to **`-14 LUFS` / `-1 dBTP`** (`loudnorm`) so mobile viewers never strain or get blasted.
2. **Jump-Cut Smoothing:** Trim pauses longer than `0.45s` (`--cuts-json`) while keeping `0.08–0.15s` natural micro-breaths and full genuine laughs so speech never sounds robotic.
3. **Subtle Music Bed:** Music is ON by default (`assets/music/default_bed.mp3`). Normalize the music bed to **`-24 LUFS`** (range `-20 LUFS` louder to `-28 LUFS` quieter) with gentle 3–5 dB `sidechaincompress` ducking (`threshold=0.06:ratio=2.5`) matched to emotion and pacing. **Do NOT rely solely on background music.**
4. **Required Scene Sound Effects (`--sfx-json`):** Newly generated or cutaway B-roll must **never be silent**. Layer scene-appropriate audio synchronized directly with visual movements:
   - **Ambient & Environmental SFX:** Subtle room tone, crowd murmur, rain, wind, city hum, or studio texture under real-world B-roll scenes.
   - **Transitions & Fast Motion:** Clean high-passed whooshes timed to push-wipes, zooms, and scene cuts (`-4.0` to `-10 dB`).
   - **Impacts & UI Accents:** `52 Hz` warm sub-breaths (`-17 dB`) / soft bass impacts on dark-cinema peaks, plus subtle clicks, chimes, or interface sounds *only* when an on-screen digital UI, chart, or notification element motivates them.

---

## 5. Engagement, B-Roll, Visual Assets & Sound Design Rules (Mandatory)

Follow these 6 production rules on every podcast clip and B-roll edit:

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
