# Portfolio React Integration Guide

This file explains how to wire up `src/data/projects.json` into the React portfolio
at `https://github.com/Mouner9360/portfolio`.

---

## projects.json Schema

Location: `src/data/projects.json`

```json
[
  {
    "id": "ai-flashcard-generator",
    "name": "AI Flashcard Generator",
    "description": "A tool that uses the Claude API to transform notes and PDFs into smart flashcards for studying.",
    "tech": ["React", "Node.js", "Claude API", "CSS"],
    "skills": ["Frontend Development", "API Integration"],
    "category": "AI Tool",
    "github": "https://github.com/Mouner9360/ai-flashcard-generator",
    "live": "https://mouner9360.github.io/ai-flashcard-generator",
    "video": "",
    "image": "",
    "featured": false,
    "date": "2026-05-19"
  }
]
```

**Field rules:**
- `id`: kebab-case slug, unique, used as React key
- `tech`: array of strings, keep to 4–6 max for clean display
- `skills`: array of conceptual skills demonstrated (e.g., "Data Visualization", "API Design")
- `category`: free text — "AI Tool", "Web App", "CLI Tool", "Game", "API", "Browser Extension"
- `live`: empty string `""` if no live URL
- `video`: empty string `""` if no video; YouTube link if available (renders as "Watch Video" button)
- `image`: empty string `""` if no image; gradient placeholder with project initial is shown automatically
- `featured`: set `true` for the 2–3 best projects to highlight them

---

## React Component Pattern

If the Projects component doesn't import from `projects.json` yet, add this pattern.

### In the Projects component (e.g. `src/components/Projects.js` or similar):

```jsx
import React from 'react';
import projectsData from '../data/projects.json';

function Projects() {
  return (
    <section id="projects">
      <h2>Projects</h2>
      <div className="projects-grid">
        {projectsData.map(project => (
          <div key={project.id} className="project-card">
            {project.image && (
              <img src={project.image} alt={project.name} />
            )}
            <h3>{project.name}</h3>
            <p>{project.description}</p>
            <div className="tech-tags">
              {project.tech.map(t => (
                <span key={t} className="tag">{t}</span>
              ))}
            </div>
            <div className="project-links">
              <a href={project.github} target="_blank" rel="noopener noreferrer">
                GitHub
              </a>
              {project.live && (
                <a href={project.live} target="_blank" rel="noopener noreferrer">
                  Live Demo
                </a>
              )}
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

export default Projects;
```

---

## First-Time Setup Checklist

When running this skill for the very first time on a fresh portfolio repo:

1. Check if `src/data/` directory exists — create it if not
2. Check if `src/data/projects.json` exists — create it as `[]` if not
3. Check if a Projects component exists — if not, create one using the pattern above
4. Check if the Projects component is imported and rendered in `App.js`
5. After any component changes, commit with: `git commit -m "Add projects data structure"`

For subsequent runs (adding a new project), only Step 1 of the main skill is needed —
just append to the JSON array.

---

## Checking Existing Structure

When cloning the portfolio, quickly scan the structure:

```bash
find src -name "*.js" -o -name "*.jsx" | head -20
cat src/App.js
```

This tells you what components exist before deciding whether to create new ones.
