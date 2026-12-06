# CapCut `1204` / `1202` Preset Specification

Verified directly from `E:\CAPCUT_DRAFTS\CapCut Drafts\1204\draft_content.json` and `1202\draft_content.json`.

---

## 1. Verified Local Assets & Paths

| Asset | Purpose | Verified Path |
|---|---|---|
| **Draft 1204** | Header preset template (`My presets14`) | `E:\CAPCUT_DRAFTS\CapCut Drafts\1204` |
| **Draft 1202** | Full reference edit (header + rounded video + audio) | `E:\CAPCUT_DRAFTS\CapCut Drafts\1202` |
| **Draft Registry** | CapCut Desktop draft index | `C:\Users\jayro\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\root_meta_info.json` |
| **Avatar Image** | Circular bust w/ red sunglasses (`626×470`) | `C:\Users\jayro\AppData\Local\CapCut\User Data\Presets\Combination\Resources\c000e74334afaf146e9c9ca5656e666d.jpg` |
| **Verified Badge** | Blue checkmark badge (`1000×1000`) | `C:\Users\jayro\AppData\Local\CapCut\User Data\Presets\Combination\Resources\ab984babbeffb9ebe0e608d461f6734a.jpg` |
| **Font (`TikTokSans-Medium` / `SemiBold`)** | Bundled readable header handle & 2-line hook text (replaces volatile CapCut cache font) | `./assets/fonts/TikTokSans-Medium.ttf` (`Inter-Medium.ttf` fallback) |

---

## 2. Canvas & Geometry Mapping (`1080×1920`, `29.97 fps`)

CapCut stores transforms in normalized coordinates (`[-1, 1]` from canvas center, `y` up) and `common_mask` dimensions as fractions of canvas width/height.

### Header (Profile Handle + 2-Line Hook)
- **Background:** Solid black `#000000` (`1080×1920`).
- **Avatar (`c000e743...jpg`):** Circular mask, positioned upper-left (`138×138 px` at `x = 88, y = 194` in `render_podcast_clip.py`, or `~142×142` at `x ≈ 90, y ≈ 322` in `1204` high-centered framing).
- **Handle Text:** Channel handle (configured via gitignored `local_brand.json`, `PODCAST_CLIPPER_HANDLE`, or `--handle`) in crisp `#F2F2F2` using `TikTokSans-SemiBold.ttf` (`46 px`), aligned vertically with avatar center (`x = 246, y = 240`).
- **Blue Verified Badge (`ab984bab...jpg`):** Circularly masked to strip white square background, `42×42 px` immediately right of the channel handle (`y = 242`).
- **2-Line Hook Text:** Airy `#FFFFFF` (`--hook-style clean`, or soft `#D4D4D8` setup + `#FFFFFF` SemiBold punchline via `--hook-style punch`), `TikTokSans-Medium.ttf`, `58 px` auto-fitting down to `44 px` for longer lines, balanced 2-line wrap, left-aligned on the avatar rail (`x = 88, y = 388` / `404` with `--no-profile`, generous `1.46×` line pitch).

### Rounded Video Window (`1202` `common_mask` Geometry)
From `1202/draft_content.json`:
- `width: 0.9068` (`~980 px` on `1080 px` canvas)
- `height: 0.6210` (`~1192 px` on `1920 px` canvas; `980×1000`–`980×1080` keeps generous safe bottom margin for YouTube Shorts UI)
- `roundCorner: 0.18` (`~52 px` corner radius on `980 px` width)
- Centered horizontally (`x = 50` for `980 px` width) right underneath the 2-line hook text (`y ≈ 565`).

---

## 3. Generating an Editable CapCut Draft (When Requested)

If the user asks for **editable CapCut drafts** in `E:\CAPCUT_DRAFTS\CapCut Drafts\` (instead of or in addition to rendered MP4s):
1. **Never overwrite** `1204` or `1202`. Create a new folder `E:\CAPCUT_DRAFTS\CapCut Drafts\<clip_name>\`.
2. **Clone `1204` or `1202` structure** with fresh uppercase UUIDs (`uuid.uuid4().hex` formatted `8-4-4-4-12` uppercase) for `draft_id`, tracks, segments, and materials.
3. **Update microsecond durations** (`int(seconds * 1_000_000)`) across `duration`, `target_timerange`, `source_timerange`, and `materials.videos[].duration`.
4. **Update hook text JSON** inside the text material `content` string (`text` + `styles[].range` covering `[0, len(text)]`).
5. **Back up & register in `root_meta_info.json`:** Copy `root_meta_info.json` to `root_meta_info.json.bak` first, then prepend the new draft entry to `all_draft_store` with `tm_draft_create` / `tm_draft_modified` in microseconds. Close CapCut Desktop before editing `root_meta_info.json` so CapCut does not overwrite it on exit.
