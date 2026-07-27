# Claude Code Skills

> Three custom Claude Code skills I built for daily use: fitness coaching, video editing, and project launching.

![Built with](https://img.shields.io/badge/built%20with-Claude%20Code-blueviolet)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

---

## About

[Claude Code skills](https://docs.anthropic.com/en/docs/claude-code/skills) are Markdown instruction files that teach Claude Code how to handle specific workflows. Drop a `SKILL.md` into `~/.claude/skills/` and Claude picks it up automatically whenever a matching request comes in — no plugin system, no API wiring, just a text file.

This repo contains three skills I wrote to automate things I was doing manually every week:

**1. Fitness Coach** — A personal diet coach that creates weekly meal plans with macro calculations (Mifflin-St Jeor equation), location-aware grocery shopping lists with web-verified prices, PowerPoint slide generation via `python-pptx`, email delivery, and weekly check-in loops that auto-adjust the plan based on progress.

**2. Video Use** — A conversational video editor. Transcribe, cut, color grade, generate HyperFrames motion graphics, and burn subtitles — all through natural language. Uses word-level ASR (Scribe) for frame-accurate cuts, 12 production-correctness hard rules, and parallel animation rendering. Works on talking heads, montages, tutorials, interviews, and travel videos.

**3. Project Launch** — A one-command project shipping pipeline. Creates GitHub repos with generated READMEs, updates a React portfolio site (`projects.json` + `About.js` + `Resume.js`), and posts to LinkedIn and X via Composio MCP. Go from "done building" to "live everywhere."

---

## Features

### Fitness Coach
- Full onboarding flow: age, weight, height, activity level, dietary restrictions
- TDEE calculation using the Mifflin-St Jeor equation
- Weekly meal plans with per-meal macro breakdowns (protein / carbs / fat / calories)
- Location-aware grocery lists with real prices verified via web search
- PowerPoint report generation (`python-pptx`)
- Email delivery of plans
- Weekly check-in loop that adjusts calories and macros based on progress

### Video Use
- Word-level verbatim transcription (Scribe ASR)
- Conversational cut planning — describe what to remove in plain English
- Frame-accurate cuts snapped to word boundaries
- Color grading via FFmpeg LUT/filter pipelines
- HyperFrames motion graphics overlays
- Subtitle generation and burn-in (always applied last in filter chain)
- 12 hard rules enforcing production correctness (no pops, no misaligned captions, no mid-word cuts)

### Project Launch
- GitHub repo creation with auto-generated README (`gh` CLI)
- Portfolio site update (React + GitHub Pages)
- LinkedIn post via Composio MCP
- X (Twitter) post via Composio MCP
- Social post templates with personal branding rules baked in

---

## Tech Stack

| Category | Technology |
|---|---|
| AI | Claude Code, Prompt Engineering |
| Languages | Python, JavaScript (React) |
| Video | FFmpeg, HyperFrames |
| Data/Office | python-pptx |
| Integrations | Composio MCP, gh CLI |
| Deployment | GitHub Pages |

---

## Getting Started

### Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed and authenticated
- Python 3.10+ (for fitness-coach scripts)
- FFmpeg (for video-use)
- Node.js 18+ (for project-launch portfolio updates)

### Installation

1. Clone this repo:
   ```bash
   git clone https://github.com/Mouner9360/claude-skills.git
   ```

2. Copy any skill folder into your Claude Code skills directory:
   ```bash
   # Copy all three
   cp -r claude-skills/fitness-coach ~/.claude/skills/
   cp -r claude-skills/video-use ~/.claude/skills/
   cp -r claude-skills/project-launch ~/.claude/skills/

   # Or just the one you want
   cp -r claude-skills/fitness-coach ~/.claude/skills/
   ```

3. Start Claude Code — the skills are picked up automatically.

### Usage

Each skill triggers on natural language. Examples:

- **Fitness Coach**: "Create a diet plan for me" / "Weekly check-in" / "I want to lose weight"
- **Video Use**: "Edit my video" / "Cut the filler from this recording" / "Add subtitles"
- **Project Launch**: "Launch my project" / "Ship this to GitHub and LinkedIn"

---

## Repository Structure

```
claude-skills/
├── README.md
├── fitness-coach/
│   ├── SKILL.md                  ← skill instructions
│   ├── generate_week2_pptx.py    ← PowerPoint report generator
│   ├── send_email.py             ← email delivery script
│   └── references/               ← food database, workout templates
├── video-use/
│   ├── SKILL.md                  ← skill instructions
│   ├── helpers/                  ← FFmpeg helper scripts
│   ├── skills/                   ← sub-skill modules
│   ├── static/                   ← static assets
│   └── ...
└── project-launch/
    ├── skill.md                  ← skill instructions
    └── references/               ← templates (README, social posts, LinkedIn)
```

---

## Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

## License

[MIT](LICENSE)

---

## Author

**Mouner Wissa**
- Portfolio: [mouner9360.github.io/portfolio](https://mouner9360.github.io/portfolio)
- LinkedIn: [linkedin.com/in/mouner-wissa-8493a1282](https://www.linkedin.com/in/mouner-wissa-8493a1282/)
- GitHub: [@Mouner9360](https://github.com/Mouner9360)
