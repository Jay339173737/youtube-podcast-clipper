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
| **Font (`TikTok-Display-Medium`)** | Header handle & 2-line white hook text | `C:\Users\jayro\AppData\Local\CapCut\User Data\Cache\effect\7291877133331206658\db445fa3da0c1ede16100ae398ee64c2\TikTok-Display-Medium.ttf` |

---

## 2. Canvas & Geometry Mapping (`1080×1920`, `29.97 fps`)

CapCut stores transforms in normalized coordinates (`[-1, 1]` from canvas center, `y` up) and `common_mask` dimensions as fractions of canvas width/height.

### Header (Profile Handle + 2-Line Hook)
- **Background:** Solid black `#000000` (`1080×1920`).
- **Avatar (`c000e743...jpg`):** Circular mask, positioned upper-left (`~150×150 px` at `x ≈ 84, y ≈ 205` in `1202` framing, or `~142×142` at `x ≈ 90, y ≈ 322` in `1204` high-centered framing).
- **Handle Text:** Channel handle (configured via gitignored `local_brand.json`, `PODCAST_CLIPPER_HANDLE`, or `--handle`) in white `#FFFFFF` using `TikTok-Display-Medium.ttf` (`~52–56 px`), aligned vertically with avatar center (`x ≈ 258, y ≈ 252`).
- **Blue Verified Badge (`ab984bab...jpg`):** Circularly masked to strip white square background, `~48×48 px` immediately right of the channel handle (`x ≈ 612, y ≈ 256`).
- **2-Line Hook Text:** White `#FFFFFF`, `TikTok-Display-Medium.ttf`, `~48–52 px`, 2 lines max, starting around `x = 112, y = 395` (`line_spacing = 12`).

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
