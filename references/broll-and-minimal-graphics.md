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

## 3. Strategic B-Roll Integration

> [!CAUTION]
> **Campaign Compliance Override:** Always check the Stage 0 Campaign Compliance Checklist first. If the campaign brief says **"Use real campaign footage"** or rejects **"AI-generated footage"** (common on ClipUp / Whop / Content Rewards briefs), **NEVER** use `image-generator` B-roll or AI video clips. Rely strictly on real podcast footage (dynamic framing, subtle push-ins, reaction cuts) plus clean non-AI minimal typographic `stat_card` / `callout` / `lower_third` overlays.

B-roll is **narrative reinforcement**, not wallpaper.

### When to Cut to B-Roll
- Cut **on stressed nouns or visual verbs** (e.g., *"scrolling at 2 AM"*, *"empty notebook"*, *"city skyline at dusk"*).
- Duration: **1.8 to 3.5 seconds** per cutaway. Aim for a visual pattern interrupt every **8–14 seconds** (either B-roll, a tight zoom cut, or a minimal graphic).
- Never use cheesy corporate stock (fake handshakes, smiling office teams). Match the clip's dark/moody or editorial tone.

### Where to Source B-Roll
1. **Local Media Folders:** Check user-supplied B-roll folders first, especially `E:\Creatives\VIDEO - HUSTLE\WHOP CLIP\VIDEOS TO BE CLIPED\SOURCES\broll\` (and `SOURCES\` if present). Remember: movie B-roll is only allowed on organic posts, never on "real campaign footage only" briefs.
2. **Bespoke Minimal Editorial Stills (`image-generator`):** When no stock clip fits, generate dark minimal editorial artwork, architectural photography, or sleek abstract/conceptual visuals via `image-generator` (explicitly prompting: *dark moody minimalist editorial style, clean composition, zero random gibberish text*) and animate with `--broll-json` (`"ken_burns": true`), which smoothly scales and crops inside the exact `roundCorner: 0.18` rounded window!
3. **Framing Continuity:** Always place B-roll **inside the same rounded-corner window** (`980×1000`, `roundCorner: 0.18`) beneath the profile header so the layout never jumps awkwardly between aspect ratios.

---

## 4. Sound Design & Audio Polish

1. **Dialogue Loudness:** Normalize speech to **`-14 LUFS` / `-1 dBTP`** (`loudnorm`) so mobile viewers never strain or get blasted.
2. **Jump-Cut Smoothing:** Trim pauses longer than `0.45s` (`--cuts-json`) while keeping `0.08–0.15s` natural micro-breaths and full genuine laughs so speech never sounds robotic.
3. **Subtle Music Bed:** Music is ON by default (`assets/music/default_bed.mp3`). Normalize the music bed to **`-24 LUFS`** (range `-20 LUFS` louder to `-28 LUFS` quieter) with gentle 3–5 dB `sidechaincompress` ducking (`threshold=0.06:ratio=2.5`) triggered by voice—never push it below audibility. For maximum emotional punch, fade music out under a vulnerable closing line.
4. **Micro SFX (Optional):** Soft low-pass whooshes or subtle UI ticks (`-22 dB`) timed exactly to `stat_card` or B-roll entrances make minimal graphics feel tactile and high-budget.
