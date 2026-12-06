# youtube-podcast-clipper

Antigravity skill for turning raw long-form podcasts into high-retention `1080×1920` YouTube Shorts styled with **Dark-Cinema Editorial** motion graphics, **Auto-Inbox mode** (`clip inbox`), strict **Campaign Compliance** checks, and **`Topic + Speaker Face`** thumbnails.

## Pipeline Highlights

- **Stage 0 — Campaign Compliance Gate:** Locks platform watermarks, logo/AI-footage bans, required hashtags, credits, and CTAs before rendering.
- **Auto-Inbox (`clip inbox`):** Scans `E:\Creatives\VIDEO - HUSTLE\Ai editor\podcast_Shorts\Inbox - Copy\`, detects briefs/watermarks/settings, outputs ready Shorts to `Ready_to_Post\`, and logs timestamps in `.done.json`.
- **Transcription & Captioning:** Whisper word-level timing (`transcribe_podcast.py`) + lowercase `Poppins ExtraBold` RGB-invert captions (`generate_ass_captions.py`).
- **Speaker-First Text Stacking (`style=text_stack`, Default):** Pure A-roll with locked/punch-cut speaker framing and Pinterest-style mixed-font text lockups (`Poppins-SemiBold` white sans + `#F5B82E` `Yellowtail` brush script via `render_text_stack.py`) — zero generated AI B-roll or boxy HUD clutter.
- **Creative & Camera Controls:** Configurable via CLI (`--camera-mode locked|slow_push|punch_cuts|track_face`, `--crop-x`, `--crop-y`, `--safe-left`, `--safe-right`) and `settings.txt` (`style`, `broll=off`, `transitions=hard_cut`, `sfx=subtle`, `captions=text_stack`, `profile`).
- **Opt-In Editorial & B-Roll Modes:** Dark-cinema Garamond overlays (`render_cinematic_editorial.py`), `kinetic_editorial` plates, and B-roll + sound design remain available whenever explicitly requested.
- **Portrait Thumbnails:** Dark monochrome + emerald/red rim aesthetic with RGB-inverted lowercase `Poppins ExtraBold` topic text (`generate_thumbnail.py`).

## Repository Layout

```text
youtube-podcast-clipper/
├── SKILL.md                             # Main Antigravity skill workflow & rules
├── README.md                            # Repository overview & Conventional Commits guide
├── .gitignore                           # Excludes __pycache__, local_brand.json, logs & media
├── assets/
│   ├── fonts/
│   │   ├── Yellowtail-Regular.ttf       # Primary brush-script accent font (OFL/Apache)
│   │   └── GreatVibes-Regular.ttf       # Secondary calligraphic script font (OFL)
│   ├── music/default_bed.mp3            # Default ducked ambient music bed
│   └── thumbnail_style_ref.jpg          # Dark monochrome + emerald/red rim style reference
├── references/
│   ├── broll-and-minimal-graphics.md    # Stacked typography guide & opt-in B-roll rules
│   ├── capcut-preset-1204.md            # Editable CapCut draft cloning guide
│   └── trends-and-creator-playbooks.md  # 25-point viral clip scoring rubric & archetypes
└── scripts/
    ├── scan_inbox.py                    # Auto-Inbox job scanner
    ├── transcribe_podcast.py            # Whisper transcription & silence detector
    ├── generate_ass_captions.py         # Optional standalone ASS invert subtitle builder
    ├── render_podcast_clip.py           # Core 1080x1920 locked/punch-cut FFmpeg renderer
    ├── render_text_stack.py             # Default mixed-font text-stacking compositor
    ├── render_cinematic_editorial.py    # Opt-in Garamond dark-cinema editorial pass
    ├── generate_thumbnail.py            # Topic + Speaker Face thumbnail compositor
    ├── render_inverted_thumbnail.py     # Legacy inverted thumbnail helper
    └── sync_github.ps1                  # Conventional Commit validator & GitHub sync script
```

## Tracking Changes with Conventional Commits

Every change to this skill uses **Conventional Commits** via `scripts/sync_github.ps1`:

| Prefix | When to Use | Example |
| --- | --- | --- |
| `feat(<scope>):` | New feature, script, or workflow stage | `feat(broll): add push-wipe concept card engine` |
| `fix(<scope>):` | Bug fix, alignment, path, or audio fix | `fix(editorial): adjust lower hairline margin` |
| `docs(<scope>):` | Documentation edits (`SKILL.md`, `README.md`, `references/`) | `docs(skill): clarify inbox watermark placement` |
| `refactor(<scope>):` | Code cleanup without behavior change | `refactor(render): simplify zoom filter builder` |
| `perf(<scope>):` | Speed, CPU, or token efficiency boost | `perf(transcribe): speed up chapter slicing` |
| `chore:` | `.gitignore`, tooling, housekeeping | `chore: ignore temporary qa frames` |

### Usage

```powershell
.\scripts\sync_github.ps1 "feat(broll): add reusable concept card engine"
```

Pass `-NoPush` to commit locally without pushing.

## Sync on Another Machine

```powershell
git clone https://github.com/Jay339173737/youtube-podcast-clipper.git "C:\Users\$env:USERNAME\.gemini\config\skills\youtube-podcast-clipper"
```

To pull latest updates:

```powershell
git -C "C:\Users\$env:USERNAME\.gemini\config\skills\youtube-podcast-clipper" pull
```
