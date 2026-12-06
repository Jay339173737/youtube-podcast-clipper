# youtube-podcast-clipper

Antigravity skill for turning raw long-form podcasts into high-retention `1080×1920` YouTube Shorts styled with **Dark-Cinema Editorial** motion graphics, **Auto-Inbox mode** (`clip inbox`), strict **Campaign Compliance** checks, and **`Topic + Speaker Face`** thumbnails.

## Pipeline Highlights

- **Stage 0 — Campaign Compliance Gate:** Locks platform watermarks, logo/AI-footage bans, required hashtags, credits, and CTAs before rendering.
- **Auto-Inbox (`clip inbox`):** Scans `E:\Creatives\VIDEO - HUSTLE\Ai editor\podcast_Shorts\Inbox - Copy\`, detects briefs/watermarks/settings, outputs ready Shorts to `Ready_to_Post\`, and logs timestamps in `.done.json`.
- **Transcription & Captioning:** Whisper word-level timing (`transcribe_podcast.py`) + lowercase `Poppins ExtraBold` RGB-invert captions (`generate_ass_captions.py`).
- **Fast Word-Synced Kinetic Stacking + Analog Textures (`style=text_stack`, Default):** Locked/punch-cut speaker framing with `~3 pops/sec` `0.12s` optical blur-deblur stacked typography (`render_text_stack.py` + `build_kinetic_stacks.py`), matte `#ECECE6` cotton rag paper plates (`10 fps` micro-boil), `12 fps` 35mm emulsion grain, perimeter dust, and optional `10 fps` paper-grit textured real stock B-roll (`assets/textures/`).
- **Creative & Camera Controls:** Configurable via CLI (`--camera-mode locked|slow_push|punch_cuts|track_face`, `--crop-x`, `--crop-y`, `--safe-left`, `--safe-right`) and `settings.txt` (`style`, `broll=off`, `transitions=hard_cut`, `sfx=subtle`, `captions=text_stack`, `profile`).
- **Pre-Commit Privacy Guard:** Gitignored `local_brand.json` stores your private handle locally, while `sync_github.ps1` validates Conventional Commits and blocks accidental handle leaks in staged diffs.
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
│   ├── textures/                        # 22 procedural 980x1000 paper, 35mm grain, dust & B-roll wraps
│   ├── music/default_bed.mp3            # Default ducked ambient music bed
│   └── thumbnail_style_ref.jpg          # Dark monochrome + emerald/red rim style reference
├── references/
│   ├── broll-and-minimal-graphics.md    # Fast kinetic typography & analog texture guide
│   ├── capcut-preset-1204.md            # Editable CapCut draft cloning guide
│   └── trends-and-creator-playbooks.md  # 25-point viral clip scoring rubric & archetypes
└── scripts/
    ├── scan_inbox.py                    # Auto-Inbox job scanner
    ├── transcribe_podcast.py            # Whisper transcription & silence detector
    ├── generate_ass_captions.py         # Optional standalone ASS invert subtitle builder
    ├── generate_textures.py             # Procedural analog paper/film texture pack builder
    ├── build_kinetic_stacks.py          # Zero-drop word-synced kinetic JSON generator
    ├── render_podcast_clip.py           # Core 1080x1920 locked/punch-cut FFmpeg renderer
    ├── render_text_stack.py             # Fast cached kinetic stacking & texture compositor
    ├── render_cinematic_editorial.py    # Opt-in Garamond dark-cinema editorial pass
    ├── generate_thumbnail.py            # Topic + Speaker Face thumbnail compositor
    ├── render_inverted_thumbnail.py     # Legacy inverted thumbnail helper
    └── sync_github.ps1                  # Conventional Commit + leak-guard GitHub sync script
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
