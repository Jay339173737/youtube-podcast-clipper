---
name: youtube-podcast-clipper
description: >-
  Use this skill when clipping or auto-editing long-form podcasts (such as 1-hour episodes)
  for YouTube Shorts or YouTube video clips. Supports Auto-Inbox mode ('clip inbox') for
  processing newly dropped podcast folders, ALWAYS asks which podcast brand profile to render for
  first (from gitignored local_brand.json) and checks for a campaign brief before editing,
  enforcing brand templates (Dark-Cinema Editorial vs. Red & Black Editorial Layout) and campaign
  compliance rules (watermarks, hashtags, no-AI-footage restrictions), then applies intelligent
  story-driven meaning-based cutting and non-linear narrative reconstruction (Hook -> Context ->
  Development -> Payoff) across ALL configured brands alongside live YouTube trend research,
  transcription, kinetic typography, and rendering to vertical Shorts or editable CapCut drafts.
---

# YouTube Podcast Clipper

End-to-end workflow for turning a raw long-form podcast into high-retention YouTube Shorts (and standalone YouTube clips) styled with **B-roll**, **minimal modern graphics**, and the **Dark-Cinema Editorial CapCut `1204`/`1202` format**, while strictly honoring any **campaign brief** rules.

---

## Workflow Overview

0. **Brand Selection & Campaign Brief Check (Mandatory First Step)** — Always ask which **podcast brand** from `local_brand.json` you are posting for first (unless explicitly specified), then ask if there is a campaign brief (or organic post) and lock in compliance rules before doing anything else.
1. **Live Trend & Niche Audit** — Check current YouTube Shorts & creator packaging trends for the episode's topic.
2. **Transcribe & Detect Silences** — Run [transcribe_podcast.py](./scripts/transcribe_podcast.py) to get word-timed Whisper transcripts and dead-air timestamps.
3. **Score Clips, Reconstruct Story & Write Editorial Hooks** — Apply [story-driven-editing.md](./references/story-driven-editing.md) (mandatory for **every brand**: meaning-based cutting, non-linear Connect-the-Dots narrative flow, `HOOK → CONTEXT → DEVELOPMENT → PAYOFF`) and the 25-point rubric in [trends-and-creator-playbooks.md](./references/trends-and-creator-playbooks.md), saving `<work-dir>\clip_0X_story_plan.md` before rendering.
4. **Plan Clean Framing, `text_stack` Typography & Subtle Audio** — Design crisp mixed-font stacked phrases (`render_text_stack.py`, `broll=off` by default unless explicitly requested), rock-solid speaker framing, and clean `-14 LUFS` voice + `-24 LUFS` music per [broll-and-minimal-graphics.md](./references/broll-and-minimal-graphics.md), honoring all campaign rules.
5. **Render Clips (or Clone CapCut Drafts)** — Render locked `1080×1920` base MP4s with [render_podcast_clip.py](./scripts/render_podcast_clip.py) then apply clean stacked typography via [render_text_stack.py](./scripts/render_text_stack.py) (or clone into `E:\CAPCUT_DRAFTS\CapCut Drafts\` per [capcut-preset-1204.md](./references/capcut-preset-1204.md)).
6. **Visual, Framing, Audio & Compliance QA Gate** — Inspect contact sheets via `read_file` to verify clean speaker centering, sharp legible mixed-font text stacks, zero logo leaks, A/V sync, and audio loudness before delivering.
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
    - Auto-detect the video file, `settings.txt` (`brand`, `clips`, `platform`, `style`, `camera`, `crop_x`/`y`, `safe_left`/`right`, `broll`, `transitions`, `sfx`, `music`, `music_lufs`, `captions`, `profile`), campaign brief (`briefs`), and `watermark` image.
   - **Stage 0A Brand Selection (Always Ask First):** Unless `brand=<slug>` was explicitly set in `settings.txt` (default `brand=ask`) or specified in the user's prompt, list the `available_brands` from `scan_inbox.py` / `local_brand.json` (showing each brand's name and handle) and **ask the user which brand to render for** before starting edits.
   - **Stage 0B Compliance Auto-Check:** If a brief file is present, read it and lock in all campaign rules automatically (pause only if the brief mandates a watermark that is missing from the folder). If **no** brief file is present in the folder, ask once (together with Stage 0A): *"No campaign brief found in `<folder>` — is this an organic post, or do you have a brief to attach?"* before rendering.
   - Run **Stages 1–8** automatically using `--brand <selected-brand-id>`, outputting finished Shorts + `thumbnails\clip_0X_thumb.png` + `post_captions.txt` into `E:\Creatives\VIDEO - HUSTLE\Ai editor\podcast_Shorts\Ready_to_Post\<output_subdir>\<folder-name>\` (when `output_subdir` is configured on the selected brand, keeping brands cleanly separated) and writing `<inbox-folder>\.done.json` with the rendered clip timestamps (so future *"5 more clips"* requests never repeat timestamps).
   - Print all Stage 8 copy-ready Titles, Hook Captions, Credits/CTAs, Required Hashtags, and the Ready-to-Post summary block (including the thumbnails) directly in chat.

---

## Creative Controls (`settings.txt` & Prompt Overrides)

Specify any of these controls in `<inbox-folder>\settings.txt` or in chat to steer style, camera framing, B-roll density, transitions, and sound without guesswork:

| Control | Options *(Default in Bold)* | CLI / Effect |
| --- | --- | --- |
| `brand` | **`ask`**, `<brand-id>` from `local_brand.json` | `--brand` on `render_podcast_clip.py` & `generate_thumbnail.py` (sets handle, avatar, template, thumbnail grade, and output folder) |
| `style` | **`text_stack`**, `dark_cinema`, `kinetic_editorial`, `campaign_strict` | Speaker-first Pinterest mixed-font text stacking (`render_text_stack.py`) vs. opt-in Garamond wall overlays / Premiere dark-grid plates |
| `camera` | `locked`, `slow_push`, **`punch_cuts`**, **`multi_cam`**, `track_face` | `render_podcast_clip.py --camera-mode`. Use **`multi_cam`** on any multi-angle podcast so every shot snaps cleanly onto the visible speaker with **zero empty-wall frames**; use `punch_cuts`/`slow_push` on single-cam tripod podcasts; `track_face` *only* if speaker walks |
| `crop_x` / `crop_y` | **`auto`** (`0.50`..`0.65`) / **`0.48`** | `--crop-x` / `--crop-y` focal anchor measured from 1 raw source frame |
| `safe_left` / `safe_right` | **`0.0`** / **`1.0`** | `--safe-left` / `--safe-right` margin clamp (e.g., `safe_left=0.22` trims out corner studio logos) |
| `broll` | **`off`**, `minimal`, `auto` | Stay cleanly on speaker by default (`off`); add external/custom B-roll ONLY when explicitly requested |
| `transitions` | **`hard_cut`**, `subtle`, `mixed` | Clean cuts & motivated lens punch-ins on speaker; zero repetitive elevator wipes |
| `sfx` | **`subtle`**, `cinematic`, `off` | `subtle`: clean `-14 LUFS` voice + `-24 LUFS` ducked music + optional whisper `52 Hz` sub-breaths on hero words (`cinematic` = full opt-in B-roll SFX) |
| `music_lufs` | `-20`..`-30` (**`-24`**) | Music bed target loudness (`--no-music` or `music=off` disables) |
| `captions` | **`text_stack`**, `invert`, `off` | Mixed-font stacked lockups replace bottom captions (`invert` = standalone ASS captions) |
| `profile` | **`on`**, `off` | Top avatar + local handle + verified badge (`off` adds `--no-profile`) |

---

## Stage 0: Brand Selection & Campaign Brief Check (Mandatory First Step)

### Stage 0A — Always Ask Which Brand First
Every time this skill is triggered—even if you are only clipping one episode—read gitignored `local_brand.json` (or `scan_inbox.py`'s `available_brands`) and **ask the user first which brand they are posting for** (unless they already named the brand in their request or locked `brand=<slug>` in `settings.txt`):
> *"Which podcast brand are we creating this for?"* *(List every configured brand name & handle from `local_brand.json`.)*

Lock in the selected brand's `--brand <brand-id>` (which automatically sets its handle, avatar, visual template such as `dark_cinema` vs. `red_editorial`, thumbnail grade, and `Ready_to_Post\<output_subdir>` folder so brands never get mixed up).

### Stage 0B — Campaign Brief Check
Before researching, transcribing, or planning edits, **also ask the user**:
> *"Do you have a campaign brief (PDF, text, or payout rules) for this podcast, or is it an organic post?"*

When a campaign brief is provided, extract and lock in a **Campaign Compliance Checklist**:
- **Target platform(s)** (`YouTube`, `Instagram`, `TikTok`) and exact platform-specific watermark file(s).
- **Watermark placement & duration rule** (e.g., visible **100% of clip duration** and placed **away from corners**).
- **Footage restrictions** (e.g., *"Use real campaign footage"* / *"No AI-generated footage"* → strictly disable `image-generator` B-roll).
- **Required post caption elements** (exact hashtags, host/channel credit, and platform CTAs such as telling YouTube Shorts viewers to watch the full episode on the host's channel).
- **Payout / KPI thresholds** (e.g., engagement rate `(likes + comments) ÷ views ≥ 0.8%`, country filters, minimum views).

**Hard Stop:** Never start rendering campaign clips until required platform watermark assets (when mandated by the brief) are downloaded and verified on disk.

### Stage 0C — Visual Variety & B-Roll Ask (Mandatory Before Rendering/Publishing)
Before rendering or publishing (together with Stage 0A/0B, unless already specified in `settings.txt` or blocked by a campaign brief's "real campaign footage only" rule), **always ask the user**:
> *"Would you like to add B-roll / visual variety (Movie B-roll, Anime B-roll, Vector Animation / motion graphics, or Real-world B-roll), or keep these clips clean speaker-only?"*

When visual variety is enabled (organic posts or allowed briefs), mix purposeful **Movie B-roll**, **Anime B-roll**, **Vector Animation**, and **Real-world B-roll** matched directly to the speaker's words (from `E:\Creatives\VIDEO - HUSTLE\WHOP CLIP\VIDEOS TO BE CLIPED\SOURCES\Broll\` or custom assets) — never repeating one single visual style across the whole clip.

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

## Stage 3: Score Clips, Reconstruct Story & Write Editorial Hooks

Read [story-driven-editing.md](./references/story-driven-editing.md) and apply its **Intelligent Story-Driven Video Editor** workflow to **every configured brand** (both Dark-Cinema Editorial and Red & Black Editorial). From `transcript_segments.txt` and `silences.json`, shortlist **5–10 candidate clips** (`22–58s` for YouTube Shorts; `3–8 min` if user also asks for standalone horizontal clips) scoring **18+ / 25** on [trends-and-creator-playbooks.md](./references/trends-and-creator-playbooks.md):
- **Think Like a Storyteller, Not a Silence Remover:** Understand the full conversation first. Cut filler, repetition, stutters, tangents, and dead air—and rearrange non-linear segments via `--cuts-json` (`[{"start": ..., "end": ...}, ...]`) when connecting related thoughts (`HOOK → CONTEXT → DEVELOPMENT → PAYOFF`) creates a stronger narrative without distorting original meaning or creating jarring audio jumps.
- **Keep Natural Human Cadence:** Preserve crisp `0.1s` micro-breaths and genuine emotional pauses; never rewrite or invent spoken words.
- **Save Story Edit Plan (`<work-dir>\clip_0X_story_plan.md`):** Before rendering, document **A. Final Story**, **B. Editing Timeline** (exact source timestamps + removed/stitched phrases), **C. Editing Reason**, **D. Emotional Direction**, and **E. Final 5-Point Quality Check** (makes sense, sounds natural, meaning preserved, zero fluff, satisfying payoff).
- Write a crisp **2-line hook** (`~45–65 chars` total) that opens a curiosity loop without spoiling the payoff.
- **Campaign KPI weighting:** When a brief sets an engagement-rate minimum (e.g., `≥ 0.8%` likes + comments), prioritize polarizing/contrarian claims, relatable confessions, and save-worthy frameworks that spark discussion.

---

## Stage 4: Plan Fast Word-Synced Text Stacking, Analog Textures & Camera

Read [broll-and-minimal-graphics.md](./references/broll-and-minimal-graphics.md) and apply the clean **Fast Kinetic `text_stack` + Analog Texture format** by default while keeping the **brand header locked** (circular avatar, local channel handle from gitignored `local_brand.json` / `PODCAST_CLIPPER_HANDLE` / `--handle`, blue verified badge, `TikTok-Display-Medium.ttf` 2-line hook, pure black `#000000` canvas, and rounded video window):
- **Design Restraint (Zero "AI Slop"):** Do **NOT** generate AI illustrations, vector icons, slot machines, floating coin particles, or sci-fi HUD boxes. Rely on **rapid word-by-word kinetic typography** (`~2.8–3.2` pops/sec), `12 fps` 35mm emulsion grain + `10 fps` subtle perimeter film dust across A-roll, **`1–2` matte off-white `#ECECE6` cotton rag paper typography plates** (`1.5–2.2s` each), and optional **`1–2` ultra-short (`1.8–2.2s`) logo-free real stock B-roll cuts** wrapped in `10 fps` paper grit/relief.
- **Fast Word-Synced Kinetic Captions (`clip_0X_stacks.json` via [build_kinetic_stacks.py](./scripts/build_kinetic_stacks.py)):**
  - Generate zero-drop word-level timings directly from `.ass` or Whisper JSON so every word enters cleanly on its spoken millisecond via a `0.12s` optical blur-deblur (`8px → 0px` + `0% → 100%` opacity, subtle `3px` vertical settle—zero scale-bounce overshoot and zero `>0.75s` frozen gaps).
  - **2.1× Hierarchy Makes the Style:** Tuck small `Poppins-Medium` (`40–44px`) connectors top-left / bottom-right (`align: left/right`, interlocking leading) around bold `Poppins-ExtraBold` (`96–112px`) hero words (zero boxes, zero strokes, soft dark shadow on footage, crisp `#141518` ink on `#ECECE6` cotton rag plates, crimson **`#D9382E`** reserved strictly for `≤ 5%` of words). Also supports subtle warm gold `#F5B82E` or `Yellowtail` brush script accents when desired, and `blur_bg_at` spatial-scatter depth-blur blooms.
  - Anchor lockups at chest/mic height (`--anchor-y 675`) on footage and optical center (`y ≈ 495`) on paper plates.
- **Camera & Framing Discipline (Never Erratic & Zero Empty Frames):**
  - **Inspect raw `16:9` source frames across multiple timestamps first** to check whether the podcast is single-cam or multi-cam (Guest Cam, Host Cam, Wide 2-shot) and measure `--crop-x` / `--safe-left` / `--safe-right`.
  - **On ANY multi-angle podcast, ALWAYS use `--camera-mode multi_cam`:** It detects every camera cut and snaps `crop_x` cleanly onto the visible speaker's face/person in each shot so there is **NEVER an empty-wall frame with no person in view** (and logs warnings if any shot has 0 people detected). On single-cam tripod podcasts, use `--camera-mode punch_cuts`.
- **Clean Audio (`-14 LUFS`), Varied Mood-Matched Music & Silent-Intro Fix:**
  - Speech normalized to `-14 LUFS`; **never leave the opening (`0:00`) unintentionally silent or with delayed music.** Always inspect the first `1.5s` of every clip (`silencedetect`) so fitting background music is audible right from `0:00`, ducked cleanly (`-24 LUFS`) under speech while preserving intentional dramatic pauses.
  - **Vary music tracks across clips** according to mood (suspenseful, emotional, inspirational, energetic, documentary) using the curated library in `E:\Creatives\VIDEO - HUSTLE\WHOP CLIP\VIDEOS TO BE CLIPED\SOURCES\music\podcast music\` (or job `music\`), instead of repeating `default_bed.mp3` identically on every Short.
  - Add only `2–4` whisper-subtle `52 Hz` sub-breaths (`-18.5 dB`) on peak words and soft high-passed transition air/whooshes (`-12 dB`) strictly on major plate/B-roll cuts—never per-word click/tick spam.

---

## Stage 5: Render Clips (`text_stack` Default Format)

First render the clean captionless base MP4 via [render_podcast_clip.py](./scripts/render_podcast_clip.py) passing `--brand <selected-brand-id>` (which auto-loads handle, avatar, badge/anchor style, hook style, and frame template from gitignored `local_brand.json`; add `--no-profile` only when asked, and omit `--watermark` when a campaign brief bans logos; pass `--broll-json` only if explicitly including 1–2 short logo-free real stock B-roll cuts):

```powershell
python C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\render_podcast_clip.py `
  --brand <selected-brand-id> `
  --input "<path-to-podcast.mp4>" `
  --cuts-json "<work-dir>\clip_01_cuts.json" `
  --hook "line one hook here\nline two hook here" `
  --beats-json "<work-dir>\clip_01_beats.json" `
  --camera-mode punch_cuts `
  --crop-x 0.50 `
  --safe-left 0.0 `
  --music "<selected-music-track>" `
  --music-lufs -24.0 `
  --watermark "<path-to-platform-watermark.png>" `
  --watermark-pos top_center `
  --watermark-width 235 `
  --watermark-opacity 0.96 `
  --output "<work-dir>\clip_01_clean_base.mp4"
```

Next generate a word-synced kinetic plan via [build_kinetic_stacks.py](./scripts/build_kinetic_stacks.py) (verifying `0 dropped words`) and composite the fast kinetic typography + `10–12 fps` analog paper/film textures via [render_text_stack.py](./scripts/render_text_stack.py) (pass `--watermark` + `--watermark-dark` here whenever light `offwhite_paper` plates are used on a watermarked campaign so the dark logo auto-swaps onto paper frames):

```powershell
python C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\build_kinetic_stacks.py `
  --ass "<work-dir>\clip_01_invert.ass" `
  --plates "8.40-10.35:offwhite_paper" `
  --output "<work-dir>\clip_01_stacks.json"

python C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\render_text_stack.py `
  --input "<work-dir>\clip_01_clean_base.mp4" `
  --stacks-json "<work-dir>\clip_01_stacks.json" `
  --output "<output-dir>\clip_01.mp4"
```

*(Opt-in fallback: if the user explicitly requests standalone ASS invert captions or Garamond wall overlays instead of `text_stack`, run `generate_ass_captions.py --style invert` + `--subtitles` on `render_podcast_clip.py`, then optionally pass through `render_cinematic_editorial.py`.)*

- Always write a matching `<work-dir>\post_captions.txt` containing ready-to-paste captions per clip/platform with all **required hashtags, channel credits, and episode watch-full CTAs** from Stage 0.
- If the user wants **editable CapCut drafts** instead of (or alongside) rendered MP4s, follow [capcut-preset-1204.md](./references/capcut-preset-1204.md). Never overwrite `1204` or `1202`.

---

## Stage 6: Verification Gate (Required)

Before presenting finished clips to the user:
1. Extract 6–8 key moments per rendered clip (start, B-cam punch-in, hero script lockups, end) and stitch them into **1 tiled contact-sheet PNG per clip** (e.g., `scale=540:960,tile=3x2` or `4x2` via FFmpeg) instead of reading many separate PNGs (saves vision tokens).
2. Inspect each clip's **contact sheet** via `read_file` to confirm:
   - Circular avatar, channel handle, and blue verified badge align cleanly with zero white-square artifacts (unless `--no-profile` was explicitly requested).
   - 2-line hook text uses the bundled clean `TikTokSans-Medium.ttf` standard (`x=88`, `~56–58px` auto-fit, airy `1.46×` line pitch, `#FFFFFF`, zero heavy bold fallback) and fits comfortably inside horizontal margins.
   - Video stays cleanly masked inside `roundCorner: 0.18`, speaker remains rock-solid centered, and zero corner source logos leak in.
   - Mixed-font text stacks sit cleanly at speaker chest/mic height (clear of face/mouth/eyes), white tight-tracked sans + golden `#F5B82E` brush script render sharply with soft shadows and zero letter clipping, and zero AI-slop clutter was added.
   - **Story Quality Check:** Confirm all 5 checks from [story-driven-editing.md](./references/story-driven-editing.md) pass (`clip_0X_story_plan.md`): makes complete sense, speech sounds natural across every stitch, original meaning is preserved, zero fluff remains, and the ending delivers a satisfying payoff.
   - **Campaign Compliance Audit:** If a brief applies, verify watermark/no-logo rules on every frame, zero banned AI footage was included, and `post_captions.txt` contains every required hashtag, credit, and CTA.
   - **Opt-In B-Roll Check (only if `broll` was enabled):** Confirm no B-roll feels static/dead and every B-roll scene has motivated audio.
   - **Thumbnails Check:** Inspect a contact sheet of `<output-dir>\thumbnails\clip_0X_thumb.png` via `read_file` to verify `1080×1920`, sharp monochrome + emerald/red rim aesthetic, clean `#000000` top fade, and crisp lowercase `Poppins ExtraBold` topic text sitting cleanly above the speaker's face.
3. Verify output duration, `1080×1920`, `48000 Hz` stereo audio, and A/V sync (`diff < 0.05s`) with `ffprobe`.

---

## Stage 7: Viral Portrait Thumbnails (`Topic + Real Clip Frame`, Automatic)

Run this stage alongside/after Stage 6 QA unless the user explicitly asks to skip thumbnails:

1. **Extract One Distinct Real Frame Per Clip:** From each rendered clip's actual `cuts.json` source footage, extract an expressive `16:9` close-up/medium frame of the speaker (`thumb_raw_clip_01.png`, `thumb_raw_clip_02.png`, ...) with a **different pose, expression, or hand gesture per clip**—preserving **the video's real studio setting** (real chair, backdrop, mic). **NEVER** reuse one identical picture across all clips and **never** replace the real studio room with an AI-invented background unless explicitly requested.
2. **Apply Signature Brand Colors & Topic Headline Per Clip:** Pass `--brand <selected-brand-id>` and each clip's unique raw frame into [generate_thumbnail.py](./scripts/generate_thumbnail.py) (automatically choosing the brand's `thumbnail_grade` from `local_brand.json`—e.g. `bw_emerald_red` for legacy vs. `bw_crimson_editorial` for red editorial—with `--grade-bw` available as an explicit override):
   ```powershell
   python C:\Users\jayro\.gemini\config\skills\youtube-podcast-clipper\scripts\generate_thumbnail.py `
     --brand <selected-brand-id> `
     --portrait "<work-dir>\thumb_raw_clip_03.png" `
     --topic "the cost\nof fame" `
     --crop-x 0.50 `
     --output "<output-dir>\thumbnails\clip_03_thumb.png"
   ```
   *(Landscape `16:9` frames automatically scale into the lower `1080×1340` area with seamless black top fade so the 2-line topic sits cleanly above the speaker's face; adjust `--frame-height` or `--text-y` if a head sits too high/low.)*
3. **Visual Thumbnail Check:** Inspect a single tiled contact sheet of `<output-dir>\thumbnails\clip_0X_thumb.png` via `read_file` to verify `1080×1920`, **every clip shows a unique frame in its real studio setting**, signature emerald/red monochrome aesthetic, zero forehead blackout, and crisp `Poppins ExtraBold` topic text kissing the top of the speaker's hair.

---

## Stage 8: Post-Render Hook & Post Captions (Mandatory Final Output)

Only run this stage **after** every rendered MP4 passes Stage 6 QA and Stage 7 thumbnail QA.

Cross-check the **Stage 0 Campaign Compliance Checklist** before writing any post caption:
- **Required hashtags:** Exact spelling and casing from the campaign brief (missing even one required hashtag causes instant payout rejection).
- **Required credits / mentions:** Host name, podcast/channel name, and guest name as mandated by the brief.
- **Platform-specific CTAs:** E.g., for YouTube Shorts, explicitly tell viewers where to watch the full episode (channel name); for Instagram/TikTok, match the brief's exact credit & CTA wording.
- **Engagement-rate booster:** Lead each caption with a punchy **hook caption** (1–2 lines that amplify curiosity without spoiling the punchline) followed by a **1-line comment-trigger question** designed to push likes + comments above campaign minimums (e.g., `≥ 0.8%`).

**Required Output Format (Do BOTH):**
1. Save all captions to `<output-dir>\post_captions.txt` (and keep each clip's `<work-dir>\clip_0X_story_plan.md` available for review if asked).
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
