---
name: project-launch
description: >
  Automates the full project launch workflow for Mouner Wissa. Use this skill
  whenever the user says anything like "launch a new project", "ship a project",
  "add project to portfolio", "new project: [name]", "publish my project", or
  "I finished a project". The skill handles: (1) creating and pushing the project
  repo to GitHub with a generated README, (2) updating the portfolio site at
  mouner9360.github.io/portfolio by injecting a new entry into projects.json,
  (3) posting an announcement on X (Twitter) via Composio MCP, and (4) posting
  an announcement on LinkedIn via Composio MCP. Trigger this skill for any
  multi-platform project publishing task, even if the user only mentions one or
  two of the steps.
---

# Project Launch Skill

Automates the full launch pipeline whenever Mouner finishes a project:
GitHub → Portfolio site → X post → LinkedIn post.

---

## Personal Branding Context

Mouner is actively building his personal brand to land a job. **Every post** — LinkedIn, X, GitHub,
portfolio, anywhere public — must serve that goal. This means:

- **Always mention the tech stack explicitly**: frameworks, programming languages, libraries, APIs.
  Use the actual technical names (e.g., "Dash 2.18" not just "Dash", "Plotly 5.24" not just "charts").
- **Always include challenges overcome**: What was hard? What design decisions were made and why?
  What tradeoffs were considered? This shows depth beyond just "I built a thing."
- **Include system design / architecture choices**: How components connect, why a certain approach
  was chosen over alternatives, data pipeline decisions, deployment strategy, etc.
- **Tone**: Professional but personable. Not overly technical to the point of being unreadable, but
  enough technical terms that a hiring manager or engineer can see real competence.
- **Goal of every post**: Show that Mouner can build, ship, and reason about real software —
  not just follow tutorials.

---

## Step 0 — Gather Project Info

Before doing anything, collect this info (ask only for what's missing):

| Field | Required | Example |
|---|---|---|
| `name` | ✅ | "AI Flashcard Generator" |
| `description` | ✅ | "A tool that uses Claude to turn notes into flashcards" |
| `tech_stack` | ✅ | ["React", "Node.js", "Claude API"] |
| `github_repo` | ✅ | `Mouner9360/ai-flashcard-generator` (or create new) |
| `live_url` | optional | `https://mouner9360.github.io/ai-flashcard-generator` |
| `image_url` | optional | URL to a screenshot or thumbnail |
| `category` | optional | "AI Tool" / "Web App" / "CLI" / "Game" / etc. |
| `challenges` | **✅ REQUIRED** | Technical challenges overcome during the project |
| `linkedin_note` | optional | Extra context for the LinkedIn post |
| `x_note` | optional | Extra context for the X post |

### Challenges — ALWAYS ASK

**Before writing any post or public-facing content**, you MUST ask Mouner:

> "Are there specific challenges you faced or overcame during this project that you want to highlight?"

Examples of good challenges to surface:
- Data cleaning / quality issues (e.g., "280K rows with missing values that needed imputation")
- Architecture decisions (e.g., "chose Dash callbacks over client-side JS for unified state management")
- Performance problems solved (e.g., "optimized query from 12s to 200ms")
- Deployment hurdles (e.g., "configured Gunicorn workers for Render's memory limits")
- Design tradeoffs (e.g., "dark theme with Space Grotesk for readability on data-dense layouts")

If Mouner provides challenges, weave them naturally into **all** posts (LinkedIn, X, README, portfolio).
If he says "none" or "skip", still mention at least one technical decision from the tech stack.

If `github_repo` doesn't exist yet, create it in Step 1. If it already exists, skip repo creation.

---

## Step 1 — GitHub: Create Repo + README

### 1a. Create the repo (if new)
```bash
gh repo create Mouner9360/<repo-name> --public --description "<description>"
```

### 1b. Generate README
Use the template at `references/readme-template.md` — fill in all fields from Step 0.

### 1c. Push README
```bash
cd /path/to/project
git init  # if not already a git repo
git add README.md
git commit -m "Add README"
git remote add origin https://github.com/Mouner9360/<repo-name>.git
git branch -M main
git push -u origin main
```

If the project already has a repo and README, update the README with any new info and push.

---

## Step 2 — Portfolio Site: Update Projects, About Me Skills, and Resume Skills

The portfolio lives at `https://github.com/Mouner9360/portfolio` (React app, GitHub Pages).
It has **three sections** that may need updating when a new project is launched:

1. **Projects section** — `src/data/projects.json` (JSON data file)
2. **About Me section** — `src/About.js` (skills hardcoded in JSX `<span className="skill-tag">`)
3. **Resume section** — `src/Resume.js` (skills organized by category, hardcoded in JSX)

### 2a. Clone (or pull) the portfolio repo
```bash
git clone https://github.com/Mouner9360/portfolio.git /tmp/portfolio
cd /tmp/portfolio
git pull origin master
```

### 2b. Add the project to `src/data/projects.json`

This file is the **single source of truth** for portfolio projects. It is a JSON array — check if
the project already exists (match by `id` or `github` URL). If not, append a new entry:

```json
{
  "id": "<slug>",
  "name": "<project name>",
  "description": "<one-paragraph description>",
  "tech": ["React", "Node.js"],
  "skills": ["Skill 1", "Skill 2"],
  "category": "Web App",
  "github": "https://github.com/Mouner9360/<repo-name>",
  "live": "<live URL or empty string>",
  "image": "<image URL or empty string>",
  "featured": false,
  "date": "YYYY-MM-DD"
}
```

The `id` field is a kebab-case slug of the project name (e.g. `"ai-flashcard-generator"`).
The `skills` array should list conceptual skills demonstrated (e.g., "Data Visualization",
"API Design"), while `tech` lists specific technologies used (e.g., "Dash", "Plotly").

If the project already exists, update its entry with any new info (live URL, description, etc.).

### 2c. Update About Me skills in `src/About.js`

**Read** `src/About.js` and find the `<div className="skills-tags">` section. It contains
`<span className="skill-tag">` elements — one per skill.

**Compare** the current project's tech stack and skills against the existing skill tags.
If the project introduces **any new skills or technologies not already listed**, add them
as new `<span className="skill-tag">New Skill</span>` entries.

Rules:
- Only add skills that are genuinely new (don't duplicate existing ones)
- Use concise, recognizable names (e.g., "React" not "React.js framework")
- Keep the list reasonable — group very similar items (e.g., don't add both "Dash" and
  "Dash 2.18", just "Dash")
- Order doesn't matter but try to keep related skills adjacent

### 2d. Update Resume skills in `src/Resume.js`

**Read** `src/Resume.js` and find the skills section. Skills are organized by **category**
(e.g., "Programming Languages", "AI & Data Science", "Tools & Technologies").

**Compare** the current project's tech stack against the existing resume skills.
If the project introduces **any new skills not already listed**, add them to the
appropriate category.

Rules:
- Place each new skill in the most logical category
- If no existing category fits, it's OK to skip (don't create new categories without asking)
- Use the same naming conventions as existing entries in that category
- Don't add overly granular entries (e.g., don't add "Gunicorn" — it's too niche for a resume)

### 2e. Commit and push all changes
```bash
cd /tmp/portfolio
git add src/data/projects.json src/About.js src/Resume.js
git commit -m "Add project: <project name> + update skills"
git push origin master
```

Only stage files that were actually modified. If About.js or Resume.js didn't need changes
(no new skills), don't include them in the commit.

### 2f. Rebuild and deploy the portfolio site

**ALWAYS run this step after pushing changes to master.** This builds the React app and
deploys it to the `gh-pages` branch so the updates go live immediately.

```bash
cd /tmp/portfolio
npm install
npm run deploy
```

This runs `react-scripts build` (via the `predeploy` script) and then pushes the build
output to the `gh-pages` branch using `gh-pages -d build`. The site should be live at
https://mouner9360.github.io/portfolio within a minute.

If `npm install` fails, ensure Node.js is available. If `npm run deploy` fails, check
that the `gh-pages` npm package is installed and that `gh` CLI is authenticated.

---

## Step 3 — X (Twitter) Post via Composio

Use the Composio Twitter MCP tool to post. Compose the tweet using the template in `references/social-templates.md` (X section).

Key rules:
- Max 280 characters
- **Must mention at least 1-2 specific technologies** (e.g., "Python + Dash + Plotly" not "a dashboard")
- **Must hint at a challenge or technical depth** when space allows (e.g., "cleaned 280K+ rows" or "real-time filtered visualizations")
- Include the GitHub or live link
- Include relevant hashtags (see template)
- Sound human and confident, not robotic — Mouner is a builder shipping real projects
- Prefer Template C (thread) for complex projects so there's room for technical detail

After composing, call the Composio MCP `twitter_create_tweet` tool with the text.

---

## Step 4 — LinkedIn Post via Composio

Use the Composio LinkedIn MCP tool to post. Compose using the template in `references/social-templates.md` (LinkedIn section).

### 4a. Ask for media BEFORE posting

**Before composing the LinkedIn post**, ask Mouner:

> "Do you have a picture or video you'd like to include with the LinkedIn post? (screenshot, demo GIF, architecture diagram, etc.)"

If yes, include the media in the post via the Composio tool's media/image parameters.
If no, proceed with a text-only post.

### 4b. Tone — Write as Mouner, NOT as AI

The LinkedIn post **MUST sound like a real person wrote it**. Write in first person using "I".
Do NOT use generic AI phrases. Specifically:

- **Use "I"** throughout — "I built", "I ran into", "I decided to", "I learned"
- **Be specific and personal** — reference real decisions, real frustrations, real moments from the build
- **Avoid these AI red flags**: "In today's world...", "I'm thrilled to announce...", "Excited to share...",
  "I'm happy to unveil...", "This project showcases...", "Leveraging the power of...",
  "In an era of...", "Delighted to present..."
- **Good openers**: "I just finished building...", "Spent the last week wrestling with...",
  "Built something I've been wanting to make for a while —", "This one was tricky."
- **Sound like a dev talking to other devs**, not a press release
- **Short punchy sentences** mixed with longer technical ones — vary the rhythm
- **OK to be casual** — contractions, sentence fragments, even mild self-deprecation are fine

### 4c. Content rules

- 200–500 words, professional but personable
- **Lead with the problem it solves** — frame it as a question or bold statement
- **Dedicated "Challenges" or "What I learned" section** — include 2-4 bullet points drawn from
  the challenges Mouner provided in Step 0. Each bullet should name a specific technical problem
  and how it was solved.
- **Mention the full tech stack with version numbers or specifics** — not just "Python" but
  "Python + Dash 2.18 + Plotly 5.24 + Pandas" etc.
- **Include at least one architecture/design decision** — why a framework was chosen, how
  components interact, deployment strategy, data pipeline design, etc.
- End with a call to action (GitHub link, live URL, feedback request)
- No hashtag spam — max 4 relevant hashtags, always include `#opentowork`
- Always include `#opentowork` as one of the hashtags

After composing, call the Composio MCP `linkedin_create_post` tool with the text.

---

## Step 5 — Summary Report

After all steps complete, print a clean summary:

```
✅ GitHub: https://github.com/Mouner9360/<repo-name>
✅ Portfolio: https://mouner9360.github.io/portfolio (live in ~2 min)
✅ X post: published
✅ LinkedIn post: published

⚠️  LinkedIn Projects section: paste the entry below manually
    → Go to: https://www.linkedin.com/in/mouner-wissa-8493a1282/
    → Edit Profile → Add section → Projects
    [paste the pre-filled entry]
```

Always generate the LinkedIn Projects section entry even if it can't be posted automatically. See `references/linkedin-projects-template.md`.

---

## Error Handling

- **gh CLI not authenticated**: Run `gh auth login` first
- **Composio MCP not connected**: Remind user to run setup from `references/composio-setup.md`
- **Portfolio repo clone fails**: Check SSH keys with `ssh -T git@github.com`
- **Tweet too long**: Trim to 280 chars, drop hashtags if needed
- **projects.json merge conflict**: Pull latest master first, then re-apply change

---

## References

- `references/readme-template.md` — README boilerplate
- `references/social-templates.md` — X and LinkedIn post templates
- `references/portfolio-integration.md` — React component pattern for projects.json
- `references/linkedin-projects-template.md` — Manual LinkedIn Projects entry format
- `references/composio-setup.md` — One-time Composio + MCP setup instructions
