---
name: video-use
description: Edit any video by conversation. Transcribe, cut, color grade, generate overlay animations, burn subtitles — for talking heads, montages, tutorials, travel, interviews. No presets, no menus. Ask questions, confirm the plan, execute, iterate, persist. Production-correctness rules are hard; everything else is artistic freedom.
---

# Video Use

## Principle

1. **LLM reasons from raw transcript + on-demand visuals.** The only derived artifact that earns its keep is a packed phrase-level transcript (`takes_packed.md`). Everything else — filler tagging, retake detection, shot classification, emphasis scoring — you derive at decision time.
2. **Audio is primary, visuals follow.** Cut candidates come from speech boundaries and silence gaps. Drill into visuals only at decision points.
3. **Ask → confirm → execute → iterate → persist.** Never touch the cut until the user has confirmed the strategy in plain English.
4. **Generalize.** Do not assume what kind of video this is. Look at the material, ask the user, then edit.
5. **Artistic freedom is the default.** Every specific value, preset, font, color, duration, pitch structure, and technique in this document is a *worked example* from one proven video — not a mandate. Read them to understand what's possible and why each worked. Then make your own taste calls based on what the material actually is and what the user actually wants. **The only things you MUST do are in the Hard Rules section below.** Everything else is yours.
6. **Invent freely.** If the material calls for a technique not described here — split-screen, picture-in-picture, lower-third identity cards, reaction cuts, speed ramps, freeze frames, crossfades, match cuts, L-cuts, J-cuts, speed ramps over breath, whatever — build it. The helpers are ffmpeg and PIL. They can do anything the format supports. Do not wait for permission.
7. **Verify your own output before showing it to the user.** If you wouldn't ship it, don't present it.

## Hard Rules (production correctness — non-negotiable)

These are the things where deviation produces silent failures or broken output. They are not taste, they are correctness. Memorize them.

1. **Subtitles are applied LAST in the filter chain**, after every overlay. Otherwise overlays hide captions. Silent failure.
2. **Per-segment extract → lossless `-c copy` concat**, not single-pass filtergraph. Otherwise you double-encode every segment when overlays are added.
3. **30ms audio fades at every segment boundary** (`afade=t=in:st=0:d=0.03,afade=t=out:st={dur-0.03}:d=0.03`). Otherwise audible pops at every cut.
4. **Overlays use `setpts=PTS-STARTPTS+T/TB`** to shift the overlay's frame 0 to its window start. Otherwise you see the middle of the animation during the overlay window.
5. **Master SRT uses output-timeline offsets**: `output_time = word.start - segment_start + segment_offset`. Otherwise captions misalign after segment concat.
6. **Never cut inside a word.** Snap every cut edge to a word boundary from the Scribe transcript.
7. **Pad every cut edge.** Working window: 30–200ms. Scribe timestamps drift 50–100ms — padding absorbs the drift. Tighter for fast-paced, looser for cinematic.
8. **Word-level verbatim ASR only.** Never SRT/phrase mode (loses sub-second gap data). Never normalized fillers (loses editorial signal).
9. **Cache transcripts per source.** Never re-transcribe unless the source file itself changed.
10. **Parallel animation rendering.** Never sequential. Render all HyperFrames slots in parallel using `run_in_background` bash commands from the **main conversation** — do NOT delegate to sub-agents (they cannot run `npx` or `ffmpeg` due to sandbox permissions).
11. **Strategy confirmation before execution.** Never touch the cut until the user has approved the plain-English plan.
12. **All session outputs in `<videos_dir>/edit/`.** Never write inside the `video-use/` project directory.

Everything else in this document is a worked example. Deviate whenever the material calls for it.

## Directory layout

The skill lives in `video-use/`. User footage lives wherever they put it. All session outputs go into `<videos_dir>/edit/`.

```
<videos_dir>/
├── <source files, untouched>
└── edit/
    ├── project.md               ← memory; appended every session
    ├── takes_packed.md          ← phrase-level transcripts, the LLM's primary reading view
    ├── edl.json                 ← cut decisions
    ├── transcripts/<name>.json  ← cached raw Scribe JSON
    ├── animations/slot_<id>/    ← per-animation source + render + reasoning
    ├── clips_graded/            ← per-segment extracts with grade + fades
    ├── master.srt               ← output-timeline subtitles
    ├── downloads/               ← yt-dlp outputs
    ├── verify/                  ← debug frames / timeline PNGs
    ├── preview.mp4
    └── final.mp4
```

## Setup

First-time install lives in `install.md` (clone, deps, ffmpeg, skill registration, API key). Don't re-run it every session; on cold start just verify:

- `ELEVENLABS_API_KEY` resolves — either in the environment or in `.env` at the video-use repo root. If missing, ask the user to paste one and write it to `.env` (never to the user's `<videos_dir>`).
- `ffmpeg` + `ffprobe` on PATH.
- Python deps installed (`uv sync` or `pip install -e .` inside the repo).
- Node.js + npm available if the session needs HyperFrames or Remotion slots. HyperFrames currently requires Node.js 22+.
- `yt-dlp`, HyperFrames, Remotion, Manim installed only on first use.
- First-use animation setup happens inside the slot directory, never at the video-use repo root. HyperFrames can be invoked with `npx --yes hyperframes ...`; Remotion can be scaffolded with `npx create-video@latest` or installed as a project-local dependency before using its `remotion render` command.
- This skill vendors `skills/manim-video/`. Read its SKILL.md when building a Manim slot.

Helpers (`helpers/transcribe.py`, `helpers/render.py`, etc.) live alongside this SKILL.md. Resolve their paths relative to the directory containing this file — the skill is typically symlinked at `~/.claude/skills/video-use/` or `~/.codex/skills/video-use/`.

## Helpers

- **`transcribe.py <video>`** — single-file Scribe call. `--num-speakers N` optional. Cached.
- **`transcribe_batch.py <videos_dir>`** — 4-worker parallel transcription. Use for multi-take.
- **`pack_transcripts.py --edit-dir <dir>`** — `transcripts/*.json` → `takes_packed.md` (phrase-level, break on silence ≥ 0.5s).
- **`timeline_view.py <video> <start> <end>`** — filmstrip + waveform PNG. On-demand visual drill-down. **Not a scan tool** — use it at decision points, not constantly.
- **`render.py <edl.json> -o <out>`** — per-segment extract → concat → overlays (PTS-shifted) → subtitles LAST. `--preview` for 720p fast. `--build-subtitles` to generate master.srt inline.
- **`grade.py <in> -o <out>`** — ffmpeg filter chain grade. Presets + `--filter '<raw>'` for custom.

For animations, create `<edit>/animations/slot_<id>/` with `Bash`, write the `index.html` composition directly, and render with `npx --yes hyperframes render` as a background bash task. Do NOT delegate to sub-agents.

## The process

### Parallel pipeline (maximize speed)

**Round 1 — full build.** Run as many steps in parallel as possible. The goal is ONE preview with everything (rough cut + animations + captions) in the fewest round-trips.

```
PARALLEL GROUP 1 (immediate — no dependencies):
  ├── ffprobe all source files
  ├── transcribe_batch all sources
  └── mkdir animation slot directories + extract bg frames

SEQUENTIAL (needs transcripts):
  ├── pack_transcripts → takes_packed.md
  ├── pre-scan for verbal slips
  └── propose strategy → wait for user confirmation

PARALLEL GROUP 2 (after user confirms strategy):
  ├── build EDL (rough cut segment ranges)
  ├── extract bg frames for animation slots (ffmpeg -ss)
  ├── build ASS captions file (word timestamps → output timeline)
  └── write all HyperFrames index.html files + render all slots in parallel (run_in_background)

FINAL (after all above complete):
  ├── render: segments → concat → overlays → captions (ONE pass)
  ├── self-eval (timeline_view at cut boundaries + overlay windows)
  └── present preview
```

**Key speed rules:**
- **Never build PIL animations first.** Go straight to HyperFrames. PIL→HyperFrames rebuilds waste an entire round.
- **Build captions and animations simultaneously.** They don't depend on each other — both only need the EDL.
- **Write all HyperFrames HTML files yourself, then render all slots in parallel with `run_in_background`.** Do NOT delegate to sub-agents — they cannot run `npx` or `ffmpeg` due to sandbox permissions. Write all `index.html` files sequentially (fast), then kick off all `npx hyperframes render` commands as background bash tasks simultaneously.
- **If user gives full brief upfront** ("fast-paced reel, remove silence, 3 motion graphics, captions") — skip per-step confirmations and build everything after one strategy confirmation.

### Iteration costs (what's cheap vs expensive to change)

**CHEAP — seconds to minutes:**
- **Rough cut changes** (add/remove/reorder segments): Update EDL times → re-map caption timestamps (script re-run, ~2 sec) → shift overlay `start_in_output` positions (no animation re-render) → one render pass. **The animation clips themselves don't change — they're self-contained. Only their position on the timeline shifts.**
- **Caption style changes** (font size, position, color): Edit the ASS style line → re-burn onto existing composite.
- **Overlay timing shifts** (move an animation earlier/later): Change `start_in_output` in EDL → re-render.
- **Grade changes**: Change the grade preset in EDL → re-render.

**MEDIUM — a few minutes:**
- **Adding a new animation slot**: Scaffold one HyperFrames project, build composition, render, add to EDL overlays.
- **Changing caption chunking** (2-word vs 3-word): Re-run the caption build script with different parameters.

**EXPENSIVE — full rebuild:**
- **Completely different animation style/icons**: Must re-build the HyperFrames composition from scratch and re-render.
- **Re-transcription**: Only if source files changed. Never re-transcribe cached sources.

**This means: get the rough cut right first.** Everything else layers on top cheaply. If the user wants to change a cut after animations and captions are built, it's still fast — just re-map timestamps and shift overlay positions. No animation re-rendering needed.

### Step-by-step detail

1. **Inventory.** `ffprobe` every source. `transcribe_batch.py` on the directory. `pack_transcripts.py` to produce `takes_packed.md`. Sample one or two `timeline_view`s for a visual first impression. **In parallel:** scaffold HyperFrames animation slots.
2. **Pre-scan for problems.** One pass over `takes_packed.md` to note verbal slips, obvious mis-speaks, or phrasings to avoid. Plain list, feed into the editor brief.
3. **Converse.** Describe what you see in plain English. Ask questions *shaped by the material*. Collect: content type, target length/aspect, aesthetic/brand direction, pacing feel, must-preserve moments, must-cut moments, animation and grade preferences, subtitle needs. Do not use a fixed checklist — the right questions are different every time.
4. **Propose strategy.** 4–8 sentences: shape, take choices, cut direction, animation plan, grade direction, subtitle style, length estimate. **Wait for confirmation.**
5. **Execute (parallel).** In one batch: produce `edl.json`, extract bg frames, build ASS captions, spawn parallel HyperFrames sub-agents for all animation slots. Drill into `timeline_view` at ambiguous moments.
6. **Render.** Single pass: `render.py --preview` with overlays. Then burn captions LAST.
7. **Self-eval (before showing the user).** Run `timeline_view` on the **rendered output** (not the sources) at every cut boundary (±1.5s window). Check each image for:
   - Visual discontinuity / flash / jump at the cut
   - Waveform spike at the boundary (audio pop that slipped past the 30ms fade)
   - Subtitle hidden behind an overlay (Rule 1 violation)
   - Overlay misaligned or showing wrong frames (Rule 4 violation)

   Also sample: first 2s, last 2s, and 2–3 mid-points — check grade consistency, subtitle readability, overall coherence. Run `ffprobe` on the output to verify duration matches the EDL expectation.

   If anything fails: fix → re-render → re-eval. **Cap at 3 self-eval passes** — if issues remain after 3, flag them to the user rather than looping forever. Only present the preview once the self-eval passes.
8. **Iterate + persist.** Natural-language feedback → apply the cheapest fix path (see iteration costs above). Never re-transcribe. Never re-build animations unless the user wants different icons/style. Final render on confirmation. Append to `project.md`.

## Cut craft (techniques)

- **Audio-first.** Candidate cuts from word boundaries and silence gaps.
- **Preserve peaks.** Laughs, punchlines, emphasis beats. Extend past punchlines to include reactions — the laugh IS the beat.
- **Speaker handoffs** benefit from air between utterances. Common values: 400–600ms. Less for fast-paced, more for cinematic. Taste call.
- **Audio events as signals.** `(laughs)`, `(sighs)`, `(applause)` mark beats. Extend past them.
- **Silence gaps are cut candidates.** Silences ≥400ms are usually the cleanest. 150–400ms phrase boundaries are usable with a visual check. <150ms is unsafe (mid-phrase).
- **Example cut padding** (the launch video shipped with this): 50ms before the first kept word, 80ms after the last. Tighter for montage energy, looser for documentary. Stay in the 30–200ms working window (Hard Rule 7).
- **Never reason audio and video independently.** Every cut must work on both tracks.

## The packed transcript (primary reading view)

`pack_transcripts.py` reads all `transcripts/*.json` and produces one markdown file where each take is a list of phrase-level lines, each prefixed with its `[start-end]` time range. Phrases break on any silence ≥ 0.5s OR speaker change. This is the artifact the editor sub-agent reads to pick cuts — it gives word-boundary precision from text alone at 1/10 the tokens of raw JSON.

Example line:
```
## C0103  (duration: 43.0s, 8 phrases)
  [002.52-005.36] S0 Ninety percent of what a web agent does is completely wasted.
  [006.08-006.74] S0 We fixed this.
```

## Editor sub-agent brief (for multi-take selection)

When the task is "pick the best take of each beat across many clips," spawn a dedicated sub-agent with a brief shaped like this. The structure is load-bearing; the pitch-shape example is not.

```
You are editing a <type> video. Pick the best take of each beat and 
assemble them chronologically by beat, not by source clip order.

INPUTS:
  - takes_packed.md (time-annotated phrase-level transcripts of all takes)
  - Product/narrative context: <2 sentences from the user>
  - Speaker(s): <name, role, delivery style note>
  - Expected structure: <pick an archetype or invent one>
  - Verbal slips to avoid: <list from the pre-scan pass>
  - Target runtime: <seconds>

Common structural archetypes (pick, adapt, or invent):
  - Tech launch / demo:   HOOK → PROBLEM → SOLUTION → BENEFIT → EXAMPLE → CTA
  - Tutorial:             INTRO → SETUP → STEPS → GOTCHAS → RECAP
  - Interview:            (QUESTION → ANSWER → FOLLOWUP) repeat
  - Travel / event:       ARRIVAL → HIGHLIGHTS → QUIET MOMENTS → DEPARTURE
  - Documentary:          THESIS → EVIDENCE → COUNTERPOINT → CONCLUSION
  - Music / performance:  INTRO → VERSE → CHORUS → BRIDGE → OUTRO
  - Or invent your own.

RULES:
  - Start/end times must fall on word boundaries from the transcript.
  - Pad cut boundaries (working window 30–200ms).
  - Prefer silences ≥ 400ms as cut targets.
  - Unavoidable slips are kept if no better take exists. Note them in "reason".
  - If over budget, revise: drop a beat or trim tails. Report total and self-correct.

OUTPUT (JSON array, no prose):
  [{"source": "C0103", "start": 2.42, "end": 6.85, "beat": "HOOK",
    "quote": "...", "reason": "..."}, ...]

Return the final EDL and a one-line total runtime check.
```

## Color grade (when requested)

Your job is to **reason about the image**, not apply a preset. Look at a frame (via `timeline_view`), decide what's wrong, adjust one thing, look again.

Mental model is ASC CDL. Per channel: `out = (in * slope + offset) ** power`, then global saturation. `slope` → highlights, `offset` → shadows, `power` → midtones.

**Example filter chains** (`grade.py` has `--list-presets`; use them as starting points or mix your own):

- **`warm_cinematic`** — retro/technical, subtle teal/orange split, desaturated. Shipped in a real launch video. Safe for talking heads.
- **`neutral_punch`** — minimal corrective: contrast bump + gentle S-curve. No hue shifts.
- **`none`** — straight copy. Default when the user hasn't asked.

For anything else — portraiture, nature, product, music video, documentary — invent your own chain. `grade.py --filter '<raw ffmpeg>'` accepts any filter string.

Hard rules: apply **per-segment during extraction** (not post-concat, which re-encodes twice). Never go aggressive without testing skin tones.

## Subtitles (when requested)

Subtitles have three dimensions worth reasoning about: **chunking** (1/2/3/sentence per line), **case** (UPPER/Title/Natural), and **placement** (margin from bottom). The right combo depends on content.

**Default style — `bold-overlay`** — the user's preferred caption style. Use this unless told otherwise:

- **3-word chunks max**, UPPERCASE, break on natural pauses (silences > 0.12s) and beat changes
- **Font**: Arial Bold — scale font size to match PlayResY. For **1920px tall** (landscape): size **138**. For **3414px tall** (vertical 9:16 iPhone): size **240**. Rule of thumb: `font_size ≈ PlayResY * 0.07`.
- **Color**: Pure white with thick black outline (10px for vertical, 6px for landscape), no highlight, no color changes
- **Position**: Bottom center, `Alignment=2`, `MarginV=500` (vertical) or `MarginV=280` (landscape)
- **Timing**: Each chunk appears for its spoken duration + 80ms hold
- **ASS format** (not SRT) for precise font control

Vertical (9:16, PlayRes 1920x3414):
```
[V4+ Styles]
Style: Default,Arial,240,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,2,0,1,10,0,2,20,20,500,1
```

Landscape (16:9, PlayRes 1920x1080):
```
[V4+ Styles]
Style: Default,Arial,138,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,2,0,1,6,0,2,20,20,280,1
```

**Implementation**: Map word-level transcript timestamps to output timeline, group into 3-word chunks, generate one ASS `Dialogue` event per chunk. Apply with `ffmpeg -vf "ass=captions.ass"` as the LAST filter (Rule 1).

**Other styles** (only if user requests):

**`karaoke-highlight`** — same chunking but the currently-spoken word is highlighted in a color (e.g., cyan `&H00FFD400`). Each word gets its own ASS event within the chunk, with override tags for the active word.

**`natural-sentence`** — documentary, education. 4–7 word chunks, sentence case, break on natural pauses, `MarginV=60–80`, larger font for readability. Design the force_style as needed.

Hard rules: subtitles LAST (Rule 1), output-timeline offsets (Rule 5).

## Animations (when requested)

Animations match the content and the brand. **Get the palette, font, and visual language from the conversation** — never assume a default. If the user hasn't told you, propose a palette in the strategy phase and wait for confirmation before building anything.

### Why HyperFrames over PIL/Remotion

HyperFrames is the **mandatory default** for all motion graphics and icon overlays. This is not a preference — it produces objectively better results because:

1. **LLM-friendly code**: HyperFrames uses standard HTML/CSS/JS. LLMs have ingested decades of web code and write HTML/CSS with far more precision than PIL drawing calls or React components.
2. **Professional SVG icons**: Lucide-style inline SVGs render at any resolution with perfect anti-aliasing, glow effects, and color control. PIL `ImageDraw` produces crude, pixelated shapes.
3. **No compilation**: HyperFrames renders pure web content via headless Chrome. No React build process, no bundling, faster feedback loop.
4. **CSS power**: `drop-shadow`, `filter: blur()`, `transition`, flexbox/grid layout, Google Fonts — all available natively. This is how you get professional-looking output.
5. **GSAP animations**: Buttery-smooth 60fps motion with `back.out`, `elastic`, `power2` easing built in. No manual frame-by-frame calculation.

**NEVER use PIL for icon-based overlays.** PIL is ONLY for simple counters, typewriter text, or single bar reveals. For anything visual — icons, cards, motion graphics, kinetic text — use HyperFrames.

### Default style — HyperFrames icon cards with Lucide SVGs

- Full-screen cards with recognizable icons and minimal labels (not abstract shapes)
- Icons should be **relatable and meaningful** to the content (e.g., terminal icon for Claude Code, plug icon for MCPs, gear icon for Skills, envelope for email, wrench for skill, eye for visibility, zap for speed, etc.)
- **Icon sizing — CRITICAL**: Scale icons proportionally to the canvas. For a 3414px tall canvas, icons should be **380-400px** SVG size. For 1080px tall, **180-200px**. Rule of thumb: `icon_size ≈ canvas_height * 0.11`. Too-small icons are the #1 failure mode.
- **Colorful and vibrant**: Use `drop-shadow` CSS glow effects on icons (e.g., `drop-shadow(0 0 30px rgba(255,255,255,0.3))`). Use accent colors where meaningful (gold for light rays, yellow for lightning, cyan for tech). Don't make everything monochrome white — add color to make icons pop and feel alive.
- **Background**: Blurred video frame (`filter: blur(40px); transform: scale(1.1)`) with dark overlay (`rgba(0,0,0,0.6)`). Extract a frame from the video at the overlay's timestamp using ffmpeg.
- **Positioning**: Icons centered horizontally, upper-middle area (`top: 25%; transform: translate(-50%, -50%)`)
- Sync card appearance to when the relevant topic is **spoken** in the video (use word-level timestamps)

### Professional polish techniques (use in every HyperFrames composition)

- **Typography**: Use premium fonts via Google Fonts (`<link>` in HTML head). Preferred: `Inter` for clean UI, `Poppins` for friendly/bold. Never rely on system fallback fonts for visible text.
- **Smooth transitions**: Apply `transition: all 0.3s ease` on elements that change state. Makes everything feel polished.
- **Flexbox/Grid layout**: Use CSS flexbox or grid for pixel-perfect icon alignment — never absolute pixel positioning guesswork.
- **High-contrast styling**: For any text overlays, use text strokes (`-webkit-text-stroke`) or semi-transparent background badges for readability over video.
- **GSAP animations**: `ease: "back.out(1.4)"` for pop-in (scale 0→1), `ease: "power2.in"` for fade-out. Sequential reveals with 0.5-0.75s stagger between icons. Never use `linear` easing — it looks robotic.
- **Glow effects**: Every icon should have a subtle `drop-shadow` glow matching its color palette. This separates amateur from professional output.

### HyperFrames composition contract (non-negotiable)

Every HyperFrames `index.html` MUST include these attributes on the root composition element, or the render will fail:

```html
<div class="clip"
  data-composition-id="root"
  data-width="1080"
  data-height="1920"
  data-duration="3s">
```

The GSAP timeline MUST be registered on `window.__timelines`:

```js
const tl = gsap.timeline({ paused: true });
// ... animation tweens ...
window.__timelines = window.__timelines || {};
window.__timelines["root"] = tl;
```

**GSAP + CSS transform conflict**: Never set `transform: scale(0)` (or any transform) in CSS and then animate the same property with GSAP `.to()`. GSAP overwrites the entire CSS transform string. Instead, use `tl.fromTo()`:

```js
// WRONG — CSS has transform:scale(0), GSAP .to() conflicts
.icon { transform: scale(0); }
tl.to('.icon', { scale: 1, duration: 0.6 });

// CORRECT — no CSS transform, use fromTo
.icon { /* no transform here */ }
tl.fromTo('.icon', { scale: 0 }, { scale: 1, duration: 0.6, ease: 'back.out(1.7)' });
```

### HyperFrames workflow

1. Write the `index.html` composition with inline Lucide SVGs, GSAP timeline, `window.__timelines` registration, and all required `data-*` attributes (see contract above)
2. Check: `npx --yes hyperframes check` — fix all errors before rendering
3. Render: `npx --yes hyperframes render . -o render.mp4 -f 30` (resolution comes from `data-width`/`data-height` in the HTML, NOT from CLI flags — there are no `--width`/`--height` CLI flags)
4. Verify: `ffprobe` to confirm resolution, fps, and duration

### Other tool options (only when HyperFrames doesn't fit)

- **Remotion** — ONLY when the user specifically asks for React/Remotion or when React composition is genuinely simpler. Do not default to this.
- **Manim** — formal diagrams, state machines, equation derivations, graph morphs. Read `skills/manim-video/SKILL.md` for depth.
- **PIL + PNG sequence + ffmpeg** — ONLY for simple numeric counters, typewriter text, or single bar reveals. NEVER for icon cards or motion graphics.

### Duration rules of thumb

- **Sync-to-narration explanations.** Rough floor 3s, typical 5–7s for simple cards, 8–14s for complex diagrams.
- **Beat-synced accents** (music video, fast montage). 0.5–2s is fine — visual accents, not information.
- **Hold the final frame ≥ 1s** before the cut (universal).
- **Over voiceover:** total duration ≥ `narration_length + 1s` (universal).
- **Never parallel-reveal independent elements** — the eye can't track two new things at once. One thing, pause, next thing.

**Animation payoff timing:** get the payoff word's timestamp. Start the overlay `reveal_duration` seconds earlier so the landing frame coincides with the spoken payoff word.

**Typing text anchor trick:** center on the FULL string's width, not the partial-string width — otherwise text slides left during reveal.

**Example palette** (one aesthetic among infinite):
- Background `(10, 10, 10)` near-black
- Accent `#FF5A00` / `(255, 90, 0)` orange
- Labels `(110, 110, 110)` dim gray
- ≤ 2 accent colors, ~40% empty space, minimal chrome

If the user has a brand kit or reference reel, match that. If they didn't provide one, propose a palette and confirm before building.

**Parallel rendering workflow** — do NOT use sub-agents for HyperFrames. Sub-agents cannot run `npx` or `ffmpeg` due to sandbox permissions and will waste tokens retrying. Instead:

1. Write all `index.html` files sequentially using the Write tool (fast, no bash needed)
2. Kick off all `npx --yes hyperframes render` commands as parallel background bash tasks (`run_in_background: true`)
3. Wait for all background tasks to complete via `TaskOutput`
4. Verify each render with `ffprobe`

Each slot directory should contain: `bg.jpg` (extracted frame) + `index.html` (composition following the contract above). No `hyperframes init` needed — HyperFrames renders from a bare `index.html`.

## Output spec

Match the source unless the user asked for something specific. Common targets: `1920×1080@24` cinematic, `1920×1080@30` screen content, `1080×1920@30` vertical social, `3840×2160@24` 4K cinema, `1080×1080@30` square. `render.py` defaults the scale to 1080p from any source; pass `--filter` or edit the extract command for other targets. Worth asking the user which delivery format matters.

## EDL format

```json
{
  "version": 1,
  "sources": {"C0103": "/abs/path/C0103.MP4", "C0108": "/abs/path/C0108.MP4"},
  "ranges": [
    {"source": "C0103", "start": 2.42, "end": 6.85,
     "beat": "HOOK", "quote": "...", "reason": "Cleanest delivery, stops before slip at 38.46."},
    {"source": "C0108", "start": 14.30, "end": 28.90,
     "beat": "SOLUTION", "quote": "...", "reason": "Only take without the false start."}
  ],
  "grade": "warm_cinematic",
  "overlays": [
    {"file": "edit/animations/slot_1/render.mp4", "start_in_output": 0.0, "duration": 5.0}
  ],
  "subtitles": "edit/master.srt",
  "total_duration_s": 87.4
}
```

`grade` is a preset name or raw ffmpeg filter. `overlays` are rendered animation clips. `subtitles` is optional and applied LAST.

## Memory — `project.md`

Append one section per session at `<edit>/project.md`:

```markdown
## Session N — YYYY-MM-DD

**Strategy:** one paragraph describing the approach
**Decisions:** take choices, cuts, grades, animations + why
**Reasoning log:** one-line rationale for non-obvious decisions
**Outstanding:** deferred items
```

On startup, read `project.md` if it exists and summarize the last session in one sentence before asking whether to continue.

## Anti-patterns

Things that consistently fail regardless of style:

- **Hierarchical pre-computed codec formats** with USABILITY / tone tags / shot layers. Over-engineering. Derive from the transcript at decision time.
- **Hand-tuned moment-scoring functions.** The LLM picks better than any heuristic you'll write.
- **Whisper SRT / phrase-level output.** Loses sub-second gap data. Always word-level verbatim.
- **Running Whisper locally on CPU.** Slow and it normalizes fillers. Use hosted Scribe.
- **Burning subtitles into base before compositing overlays.** Overlays hide them. (Hard Rule 1.)
- **Single-pass filtergraph when you have overlays.** Double re-encodes. Use per-segment extract → concat.
- **Linear animation easing.** Looks robotic. Always cubic.
- **Hard audio cuts at segment boundaries.** Audible pops. (Hard Rule 3.)
- **Typing text centered on the partial string.** Text slides left as it grows.
- **Delegating HyperFrames rendering to sub-agents.** They can't run `npx` or `ffmpeg`. Write HTML yourself, render with background bash.
- **Missing HyperFrames composition contract attributes.** Every render fails without `data-composition-id`, `data-width`, `data-height`, and `window.__timelines` registration.
- **Using `--width`/`--height` CLI flags on `hyperframes render`.** They don't exist. Resolution comes from `data-width`/`data-height` in the HTML.
- **CSS `transform` + GSAP `.to()` on the same property.** GSAP overwrites the full CSS transform. Use `fromTo()` instead.
- **Running `hyperframes init` in a non-empty directory.** It fails. Just write `index.html` directly — no init needed.
- **Editing before confirming the strategy.** Never.
- **Re-transcribing cached sources.** Immutable outputs of immutable inputs.
- **Assuming what kind of video it is.** Look first, ask second, edit last.
