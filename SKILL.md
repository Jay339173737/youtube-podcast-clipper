---
name: youtube-podcast-clipper
description: >-
  Use this skill when clipping or auto-editing long-form podcasts (such as 1-hour episodes)
  for YouTube Shorts or YouTube video clips. Supports Auto-Inbox mode ('clip inbox') for
  processing newly dropped podcast folders, always checks for a campaign brief first and enforces
  campaign compliance rules (watermarks, hashtags, no-AI-footage restrictions), then covers live
  YouTube trend and top-creator research, transcription and viral moment scoring, B-roll and
  minimal modern motion graphics design, and rendering to a Dark-Cinema Editorial CapCut 1204/1202 format
  or editable CapCut drafts.
---

# YouTube Podcast Clipper

End-to-end workflow for turning a raw long-form podcast into high-retention YouTube Shorts (and standalone YouTube clips) styled with **B-roll**, **minimal modern graphics**, and the **Dark-Cinema Editorial CapCut `1204`/`1202` format**, while strictly honoring any **campaign brief** rules.

---

## Workflow Overview

0. **Campaign Brief Check (Mandatory First Step)** — Always ask if there is a campaign brief (or organic post) and lock in compliance rules before doing anything else.
1. **Live Trend & Niche Audit** — Check current YouTube Shorts & creator packaging trends for the episode's topic.
2. **Transcribe & Detect Silences** — Run [transcribe_podcast.py](./scripts/transcribe_podcast.py) to get word-timed Whisper transcripts and dead-air timestamps.
3. **Score & Select Viral Clips** — Apply the 25-point rubric in [trends-and-creator-playbooks.md](./references/trends-and-creator-playbooks.md) and write 2-line editorial hooks.
4. **Plan B-Roll, Engagement & Sound Design** — Design active, never-dead B-roll using the 7-field scene plan, Dark-Cinema Editorial typography, topic-matched visual assets, and layered scene sound design per [broll-and-minimal-graphics.md](./references/broll-and-minimal-graphics.md), honoring all campaign footage bans.
5. **Render Clips (or Clone CapCut Drafts)** — Render `1080×1920` MP4s with [render_podcast_clip.py](./scripts/render_podcast_clip.py) (including full-duration non-corner campaign watermarks and word-synced captions), or clone into `E:\CAPCUT_DRAFTS\CapCut Drafts\` per [capcut-preset-1204.md](./references/capcut-preset-1204.md).
6. **Visual, Engagement, Audio & Compliance QA Gate** — Inspect verification frames and thumbnail contact sheets via `read_file`, run the 6-point B-roll/engagement/sound check, and verify every campaign rule, A/V sync, and audio loudness before delivering.
7. **Generate Viral Portrait Thumbnails (`Topic + Face`, `1080×1920`)** — Generate a dark monochrome + emerald/red rim studio base via `image-generator` referencing [thumbnail_style_ref.jpg](./assets/thumbnail_style_ref.jpg) (zero text/logos) and composite inverted lowercase `Poppins ExtraBold` topic text per clip via [generate_thumbnail.py](./scripts/generate_thumbnail.py).
8. **Deliver Campaign-Compliant Hook & Post Captions** — After all clips pass Stage 6 QA and Stage 7 thumbnail QA, save `<output-dir>\post_captions.txt` AND print copy-ready Title + Hook Caption + CTA + Required Hashtags + thumbnail link directly in the final chat response.

---

## Auto-Inbox Mode (`clip inbox`)

When the user says `"clip inbox"`, `"check for new podcasts"`, or drops a folder into `E:\Creatives\VIDEO - HUSTLE\Ai editor\podcast_Shorts\Inbox - Copy\`:

1. Run the Inbox scanner (add `--include-done` if the user asks for more clips from an already-processed podcast):
   ```powershell
   python C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\scan_inbox.py
   ```
2. For each pending job folder returned:
    - Auto-detect the video file, `settings.txt` (`clips`, `platform`, `style`, `camera`, `crop_x`/`y`, `safe_left`/`right`, `broll`, `transitions`, `sfx`, `music`, `music_lufs`, `captions`, `profile`), campaign brief (`briefs`), and `watermark` image.
   - **Stage 0 Compliance Auto-Check:** If a brief file is present, read it and lock in all campaign rules automatically (pause only if the brief mandates a watermark that is missing from the folder). If **no** brief file is present in the folder, ask once: *"No campaign brief found in `<folder>` — is this an organic post, or do you have a brief to attach?"* before rendering.
   - Run **Stages 1–8** automatically, outputting finished Shorts + `thumbnails\clip_0X_thumb.png` + `post_captions.txt` into `E:\Creatives\VIDEO - HUSTLE\Ai editor\podcast_Shorts\Ready_to_Post\<folder-name>\` and writing `<inbox-folder>\.done.json` with the rendered clip timestamps (so future *"5 more clips"* requests never repeat timestamps).
   - Print all Stage 8 copy-ready Titles, Hook Captions, Credits/CTAs, Required Hashtags, and the Ready-to-Post summary block (including the thumbnails) directly in chat.

---

## Creative Controls (`settings.txt` & Prompt Overrides)

Specify any of these controls in `<inbox-folder>\settings.txt` or in chat to steer style, camera framing, B-roll density, transitions, and sound without guesswork:

| Control | Options *(Default in Bold)* | CLI / Effect |
| --- | --- | --- |
| `style` | **`dark_cinema`**, `kinetic_editorial`, `concept_broll`, `campaign_strict` | Garamond minimalism vs. Premiere/AE dark grid + `#ECE7D5` parchment kinetic type (`kinetic_editorial`) vs. full concept cards vs. episode-only campaign |
| `camera` | `locked`, **`slow_push`**, `punch_cuts`, `track_face` | `render_podcast_clip.py --camera-mode`. Keep **`slow_push`** or **`punch_cuts`** on locked tripod studio podcasts; use `track_face` *only* if the speaker walks or shifts seats |
| `crop_x` / `crop_y` | **`auto`** (`0.50`..`0.65`) / **`0.48`** | `--crop-x` / `--crop-y` focal anchor after inspecting 1 raw source frame |
| `safe_left` / `safe_right` | **`0.0`** / **`1.0`** | `--safe-left` / `--safe-right` margin clamp (e.g., `safe_left=0.22` trims out corner studio logos) |
| `broll` | **`auto`**, `minimal`, `balanced`, `fast`, `off` | Pattern-interrupt frequency & stock/kinetic cutaway density (`off` disables cutaways) |
| `transitions` | `hard_cut`, `whip_blur`, `push_wipe`, **`mixed`** | Reserve `whip_blur`/`push_wipe` for max `2–3` major reveals; use clean `hard_cut` returning to speaker |
| `sfx` | `subtle`, **`cinematic`**, `punchy`, `off` | Ambient layers, `52 Hz` sub-breaths, transition whooshes & action-synced foley |
| `music_lufs` | `-20`..`-30` (**`-24`**) | Music bed target loudness (`--no-music` or `music=off` disables) |
| `captions` | **`invert`**, `editorial_small`, `off` | RGB-difference lowercase `Poppins ExtraBold` captions or muted editorial captions |
| `profile` | **`on`**, `off` | Top avatar + local handle + verified badge (`off` adds `--no-profile`) |

---

## Stage 0: Campaign Brief Check (Always Ask First)

Before researching, transcribing, or planning edits, **always ask the user**:
> *"Do you have a campaign brief (PDF, text, or payout rules) for this podcast, or is it an organic post?"*

When a campaign brief is provided, extract and lock in a **Campaign Compliance Checklist**:
- **Target platform(s)** (`YouTube`, `Instagram`, `TikTok`) and exact platform-specific watermark file(s).
- **Watermark placement & duration rule** (e.g., visible **100% of clip duration** and placed **away from corners**).
- **Footage restrictions** (e.g., *"Use real campaign footage"* / *"No AI-generated footage"* → strictly disable `image-generator` B-roll).
- **Required post caption elements** (exact hashtags, host/channel credit, and platform CTAs such as telling YouTube Shorts viewers to watch the full episode on the host's channel).
- **Payout / KPI thresholds** (e.g., engagement rate `(likes + comments) ÷ views ≥ 0.8%`, country filters, minimum views).

**Hard Stop:** Never start rendering campaign clips until required platform watermark assets (when mandated by the brief) are downloaded and verified on disk.

---

## Stage 1: Live Trend & Niche Audit

Before selecting timestamps, read [trends-and-creator-playbooks.md](./references/trends-and-creator-playbooks.md) and run `search_web` for the episode's specific niche and current year. Identify:
- Which **hook angle** is outperforming right now (contrarian truth, confession, data paradox, tactical framework).
- Which **creator archetype** fits best (*Dan Koe* minimalist, *DOAC* high-tension, *Modern Wisdom* curiosity gap, *Alex Hormozi* value-dense, *Ali Abdaal* clean educational, or *Vox/Johnny Harris* documentary B-roll).

---

## Stage 2: Transcribe & Detect Silences

Run the transcription helper into a working folder (never pollute the code workspace with huge media artifacts) and redirect Whisper stdout to a log file so raw word timestamps don't bloat context:

```powershell
python C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\transcribe_podcast.py `
  "<path-to-podcast.mp4>" `
  --out-dir "<work-dir>\transcript" `
  --model base > "<work-dir>\transcript\whisper.log" 2>&1
```

Use `--model small` or `turbo` if speech is fast or accented. Review only the compact `transcript_segments.txt` and `silences.json` to locate strong moments and exact cut points (never dump the full word-timestamp JSON into chat; pass its file path directly to `generate_ass_captions.py`).

---

## Stage 3: Score Clips & Write Editorial Hooks

From `transcript_segments.txt`, shortlist **5–10 candidate clips** (`22–58s` for YouTube Shorts; `3–8 min` if user also asks for standalone horizontal clips) scoring **18+ / 25** on the rubric in [trends-and-creator-playbooks.md](./references/trends-and-creator-playbooks.md):
- Start mid-tension on a falling/clean opening word (never *"Welcome back"*).
- Trim dead air (`>0.45s`) using `--cuts-json` (`[{"start": ..., "end": ...}, ...]`) while preserving natural `0.1s` micro-breaths and laughs.
- Write a crisp **2-line hook** (`~45–65 chars` total) that opens a curiosity loop without spoiling the payoff.
- **Campaign KPI weighting:** When a brief sets an engagement-rate minimum (e.g., `≥ 0.8%` likes + comments), prioritize polarizing/contrarian claims, relatable confessions, and save-worthy frameworks that spark discussion.

---

## Stage 4: Plan B-Roll, Dark-Cinema Editorial Motion & Audio

Read [broll-and-minimal-graphics.md](./references/broll-and-minimal-graphics.md) and apply the **Dark-Cinema Editorial + Poppins RGB-Invert** style by default while keeping the **brand header locked** (circular avatar, local channel handle from gitignored `local_brand.json` / `PODCAST_CLIPPER_HANDLE` / `--handle`, blue verified badge, `TikTok-Display-Medium.ttf` 2-line hook, pure black `#000000` canvas, and rounded video window):
- **Design Restraint (No Boxy "AI Slop"):** Do **NOT** use boxy SaaS dashboard cards (`--graphics-json`), colored checkboxes, notification pills, progress bars, or app-click SFX unless the user explicitly asks for them. Keep 90% of the frame clean on the speaker's face, using restrained **Garamond Italic** (`GARAIT.TTF`) optical-defocus reveals, `1px` ivory hairlines, muted film grading, and soft edge vignettes via [render_cinematic_editorial.py](./scripts/render_cinematic_editorial.py).
- **Campaign Footage Rule Check:** If the Campaign Compliance Checklist forbids AI-generated footage, **do NOT use `image-generator` B-roll**—use only real campaign footage (zoom cuts, reaction framing, verified non-AI assets) plus clean editorial typography.
- **B-Roll Must Never Feel Dead (`--broll-json`, when allowed by the brief/organic post):**
  - **Source & Assets:** Check the job's `Broll\` folder first, then `E:\Creatives\VIDEO - HUSTLE\WHOP CLIP\VIDEOS TO BE CLIPED\SOURCES\broll\`, or source/custom-generate copyright-safe topic assets (money/coins, smoke/particles, tech/digital interfaces, charts/stats/animated numbers, arrows/infographics, clean transparent PNG overlays) matching the narration and dark-cinema aesthetic—never random clutter. Visually inspect clips via a contact sheet before using (zero logos/watermarks when briefs ban logos).
  - **Keep Every Scene Visually Active:** Never hold a motionless still or prolonged static shot; use crisp `1.8–3.5s` cutaways on stressed nouns/verbs, trigger visual changes on new narration points, highlight important words/numbers/names/statistics, and add subtle motion (zooms, pans, smooth transitions, animated elements, angle shifts) even during explanatory stretches without repetitive clutter. Keep opening hooks, editorial pillars, and climax payoffs on the speaker's face.
- **7-Field B-Roll Scene Output Format (Required When Planning B-Roll):** For every planned B-roll scene, specify all 7 items: `(1)` Narration or script segment, `(2)` Recommended B-roll footage, `(3)` Suggested movement or animation, `(4)` Sound effects and ambient audio, `(5)` Additional graphics or assets needed, `(6)` Suggested duration, `(7)` Transition to next scene.
- **Camera & Framing Discipline (Never Erratic or "Confusing"):**
  - **Inspect 1 raw `16:9` source frame first** to measure the speaker's horizontal center (`--crop-x`, e.g., `0.60` if seated right) and set `--safe-left` / `--safe-right` so any corner podcast watermark (e.g. `MODERN | WISDOM` at `x ≤ 0.20`) is excluded before rendering.
  - **NEVER use `--camera-mode track_face` on locked-off tripod studio podcasts:** Haar cascade face-tracking swims sideways on subtle gesture shifts and pulls corner logos into frame. Default to `--camera-mode slow_push` (gentle 1-way creep `1.04 → 1.09`) or `--camera-mode punch_cuts` (1-way creeps + clean B-cam tight punch-in cuts via `ramps` in `--beats-json`). Avoid repetitive zoom-in/zoom-out yo-yo pulses on talking heads.
  - **Transition Discipline:** Mix transitions purposefully — use snappy `0.18s` directional motion-blur whips or `0.22s` push-wipes ONLY for major plate/B-roll reveals (max `2–3` per Short), and return back to the speaker via **clean hard cuts** so viewers never feel dizzy.
- **Editorial Typography Plan (`clip_0X_editorial.json`):** Author a restrained `--editorial-json` for [render_cinematic_editorial.py](./scripts/render_cinematic_editorial.py) containing:
  - `credit` (`0.6–4.2s`, `y=1308`): `1px` ivory hairline + tracked `Poppins-Medium` speaker name + `Poppins-Light` show/role.
  - `pillar` / `accent` (`2–4` moments max): tracked `Poppins-Light` eyebrow + `1px` hairline + `Garamond Italic` optical-defocus title placed in clean dark negative space away from faces, mic arms, B-roll cutaways, watermarks, and bottom captions.
  - `closing` (`y=1615`, `line_w=460..540`): centered `1px` ivory hairline + tracked `Poppins-Light` summary in the pure-black lower OLED margin.
  - `dims` & `sub_breaths`: optional `16%` edge dim on 1–2 dramatic beats + subtle `52 Hz` cinema sub-breaths (`-17 dB`).
- **Required Sound Design & Music (`--sfx-json`):**
  - Speech is normalized to `-14 LUFS`; background music is **ON by default** using [default_bed.mp3](./assets/music/default_bed.mp3) (or a matched track from the job's `music\` folder) normalized around `--music-lufs -24.0` (or `settings.txt` value) matching emotion/pacing with gentle sidechain ducking under dialogue. Use `--music <file>` to swap tracks or `--no-music` to disable.
  - **Never leave B-roll silent or rely only on music:** Pair each scene with ambient/environmental audio, high-passed transition whooshes (`E:\Creatives\VIDEO - HUSTLE\Ai editor\Commentary_Shorts\sound effects\woosh_CgcHxGh.mp3`, `highpass: 140`, `-4.0 dB` on zoom-in / `-5.5 dB` on zoom-out), `bass_hit` / `52 Hz` sub-breaths, or subtle clicks/interface accents *when motivated by an on-screen digital UI element*, all timed cleanly to visual motion.

---

## Stage 5: Render Clips (Dark-Cinema Editorial Format)

First generate **Poppins ExtraBold 1-word lowercase captions** (`--style invert` for RGB difference blend) from the Whisper word-timestamp JSON (omit `--floating-json` when applying the default Dark-Cinema Editorial pass):

```powershell
python C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\generate_ass_captions.py `
  --whisper-json "<work-dir>\transcript\<stem>_16k.json" `
  --slice-offset 0 `
  --cuts-json "<work-dir>\clip_01_cuts.json" `
  --style invert `
  --output "<work-dir>\clip_01_invert.ass"
```

Then render the clean base MP4 via [render_podcast_clip.py](./scripts/render_podcast_clip.py) (keeping the **profile header by default**, reading your private handle automatically from gitignored `local_brand.json` or `--handle`; add `--no-profile` only when asked, and omit `--watermark` when a campaign brief bans logos; when using a top watermark, pass `--watermark-pos top_center` so it never collides with bottom invert captions):

```powershell
python C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\render_podcast_clip.py `
  --input "<path-to-podcast.mp4>" `
  --cuts-json "<work-dir>\clip_01_cuts.json" `
  --hook "line one hook here\nline two hook here" `
  --broll-json "<work-dir>\clip_01_broll.json" `
  --beats-json "<work-dir>\clip_01_beats.json" `
  --camera-mode slow_push `
  --crop-x 0.50 `
  --safe-left 0.0 `
  --sfx-json "<work-dir>\clip_01_sfx.json" `
  --subtitles "<work-dir>\clip_01_invert.ass" `
  --caption-blend invert `
  --music "<selected-music-track>" `
  --music-lufs -24.0 `
  --watermark "<path-to-platform-watermark.png>" `
  --watermark-pos top_center `
  --watermark-width 235 `
  --watermark-opacity 0.96 `
  --output "<work-dir>\clip_01_clean_base.mp4"
```

Next apply the **Dark-Cinema Editorial pass** via [render_cinematic_editorial.py](./scripts/render_cinematic_editorial.py) to produce the final `1080×1920` MP4:

```powershell
python C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\render_cinematic_editorial.py `
  --input "<work-dir>\clip_01_clean_base.mp4" `
  --editorial-json "<work-dir>\clip_01_editorial.json" `
  --output "<output-dir>\clip_01.mp4"
```

- Always write a matching `<work-dir>\post_captions.txt` containing ready-to-paste captions per clip/platform with all **required hashtags, channel credits, and episode watch-full CTAs** from Stage 0.
- If the user wants **editable CapCut drafts** instead of (or alongside) rendered MP4s, follow [capcut-preset-1204.md](./references/capcut-preset-1204.md). Never overwrite `1204` or `1202`.

---

## Stage 6: Verification Gate (Required)

Before presenting finished clips to the user:
1. Extract 6 key moments per rendered clip (start, zoom-in peak, zoom-out, B-roll cutaway, floating emphasis word, climax) and stitch them into **1 tiled contact-sheet PNG per clip** (e.g., `scale=540:960,tile=3x2` via FFmpeg) instead of reading many separate PNGs (saves vision tokens).
2. Inspect each clip's **contact sheet** via `read_file` to confirm:
   - Circular avatar, channel handle, and blue verified badge align cleanly with zero white-square artifacts (unless `--no-profile` was explicitly requested).
   - 2-line hook text fits comfortably inside margins with `TikTok-Display-Medium.ttf`.
   - Video and B-roll stay cleanly masked inside the `roundCorner: 0.18` window, and zoom pulses keep the speaker's full face inside the frame without clipping.
   - **Poppins ExtraBold** lowercase invert captions exhibit true RGB color inversion (no green tint, no box/outline), and floating kinetic emphasis words sit cleanly in dark negative space without overlapping the speaker's face or bottom captions.
   - **Campaign Compliance Audit:** If a brief applies, verify watermark/no-logo rules on every frame, zero banned AI footage was included, and `post_captions.txt` contains every required hashtag, credit, and CTA.
   - **Engagement, B-Roll & Sound Design Quality Check (6 Points):** Confirm no B-roll holds static/too long without movement, no B-roll scene lacks motivated SFX/ambient audio, zero awkward visual dead air remains, SFX match visual action, added graphics/assets support the story cleanly, and every scene keeps viewer interest.
   - **Thumbnails Check:** Inspect a contact sheet of `<output-dir>\thumbnails\clip_0X_thumb.png` via `read_file` to verify `1080×1920`, sharp monochrome + emerald/red rim aesthetic, clean `#000000` top fade, and crisp lowercase `Poppins ExtraBold` topic text sitting cleanly above the speaker's face.
3. Verify output duration, `1080×1920`, `48000 Hz` stereo audio, and A/V sync (`diff < 0.05s`) with `ffprobe`.

---

## Stage 7: Viral Portrait Thumbnails (`Topic + Speaker Face`, Automatic)

Run this stage alongside/after Stage 6 QA unless the user explicitly asks to skip thumbnails:

1. **Extract Speaker Reference Frame:** Save a crisp close-up talking frame of the guest (`speaker_ref.png`) from the episode.
2. **Generate Textless `9:16` Studio Base (`image-generator`):** Invoke `image-generator` referencing **both** `speaker_ref.png` and [thumbnail_style_ref.jpg](./assets/thumbnail_style_ref.jpg):
   - Lower ~58% shows the speaker in high-contrast monochrome B&W speaking passionately at a wooden podcast table with a Shure SM7B boom mic; blurred cinema camera in a deep **emerald-teal glow** (`#064E3B`); vertical **neon red rim light** along the far right edge; upper ~42% fading smoothly to pure `#000000`. **Zero baked-in text or logos.** *(If a campaign strictly bans AI cover thumbnails, pass `speaker_ref.png` directly to `generate_thumbnail.py --grade-bw`.)*
3. **Render Per-Clip Inverted Topic Thumbnails:** Run [generate_thumbnail.py](./scripts/generate_thumbnail.py) once per clip with a crisp 2-line all-lowercase topic headline (`2–4 words` total, left-aligned in `Poppins ExtraBold` with `--blend invert`, kissing the top of the speaker's head):
   ```powershell
   python C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\generate_thumbnail.py `
     --portrait "<work-dir>\speaker_thumb_base.jpg" `
     --topic "the cost\nof fame" `
     --output "<output-dir>\thumbnails\clip_03_thumb.png"
   ```
4. **Visual Thumbnail Check:** Inspect a contact sheet of `<output-dir>\thumbnails\clip_0X_thumb.png` via `read_file` to verify `1080×1920`, monochrome + emerald/red rim aesthetic, likeness, and crisp `Poppins ExtraBold` topic text sitting cleanly above the speaker's face (adjust `--text-y` if needed).
   - *Campaign Brief Heads-Up:* If Stage 0 locked a strict no-AI-content campaign brief, keep the MP4 clips 100% real footage and add a 1-line note so the user can decide whether to use AI-stylized covers on organic vs. campaign uploads.

---

## Stage 8: Post-Render Hook & Post Captions (Mandatory Final Output)

Only run this stage **after** every rendered MP4 passes Stage 6 QA and Stage 7 thumbnail QA.

Cross-check the **Stage 0 Campaign Compliance Checklist** before writing any post caption:
- **Required hashtags:** Exact spelling and casing from the campaign brief (missing even one required hashtag causes instant payout rejection).
- **Required credits / mentions:** Host name, podcast/channel name, and guest name as mandated by the brief.
- **Platform-specific CTAs:** E.g., for YouTube Shorts, explicitly tell viewers where to watch the full episode (channel name); for Instagram/TikTok, match the brief's exact credit & CTA wording.
- **Engagement-rate booster:** Lead each caption with a punchy **hook caption** (1–2 lines that amplify curiosity without spoiling the punchline) followed by a **1-line comment-trigger question** designed to push likes + comments above campaign minimums (e.g., `≥ 0.8%`).

**Required Output Format (Do BOTH):**
1. Save all captions to `<output-dir>\post_captions.txt`.
2. **Paste the copy-ready Title, Hook Caption, Credit/CTA, and Required Hashtags for every rendered clip directly inside your final chat response** (in clean copyable blocks) so the user can post immediately without opening extra files.

**Pre-Delivery Self-Check:** Confirm every required hashtag, credit, and platform CTA from the Stage 0 brief appears in **every single clip's** caption before sending.

---

## Git & GitHub Versioning (Conventional Commits)

This skill folder is tracked as a Git repository (`main` branch). Whenever any file in `youtube-podcast-clipper` is added, modified, or fixed:

1. **Use Conventional Commits** so every change is organized and traceable:
   - `feat(<scope>): ...` — new capability, renderer, B-roll engine, or workflow stage
   - `fix(<scope>): ...` — bug fix, framing/caption/audio/path correction
   - `docs(<scope>): ...` — updates to `SKILL.md`, `README.md`, or `references/`
   - `refactor(<scope>): ...` — code cleanup without behavior change
   - `perf(<scope>): ...` — speed, memory, or token-efficiency improvement
   - `chore(<scope>): ...` — `.gitignore`, tooling, or housekeeping
2. **Commit & push automatically** after finishing a skill edit (keep commits atomic—one logical change per commit):
   ```powershell
   powershell -ExecutionPolicy Bypass -File "C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\sync_github.ps1" "feat(scope): short summary of change"
   ```
3. **Never commit** `__pycache__/`, `.pyc`, temporary logs, or rendered episode `.mp4`/`.wav` clips.
