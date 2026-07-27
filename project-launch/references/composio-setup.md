# Composio Setup Guide (One-Time)

You only need to do this once. After setup, the skill will use these MCP connections
automatically every time you launch a project.

---

## What is Composio?

Composio is a service that handles OAuth for external APIs (Twitter/X, LinkedIn, etc.)
and exposes them as MCP servers that Claude Code can call. You connect your accounts
once, and Claude Code can post on your behalf from the terminal.

---

## Step 1 — Create a Composio Account

1. Go to https://composio.dev
2. Sign up for a free account
3. Go to **API Keys** in your dashboard
4. Copy your **Composio API Key** — you'll need this in Step 3

---

## Step 2 — Connect Your Accounts

### Connect Twitter/X
1. In Composio dashboard → **Apps** → search "Twitter"
2. Click **Connect** → authorize with your X account
3. Confirm the connection shows as **Active**

### Connect LinkedIn
1. In Composio dashboard → **Apps** → search "LinkedIn"
2. Click **Connect** → authorize with your LinkedIn account
3. Confirm the connection shows as **Active**

---

## Step 3 — Add MCP Servers to Claude Code

Open your terminal and run these two commands (replace `YOUR_COMPOSIO_API_KEY`):

```bash
# Add Twitter/X MCP
claude mcp add --transport http twitter-composio \
  "https://mcp.composio.dev/twitter/YOUR_COMPOSIO_API_KEY" \
  --headers "X-API-Key:YOUR_COMPOSIO_API_KEY"

# Add LinkedIn MCP
claude mcp add --transport http linkedin-composio \
  "https://mcp.composio.dev/linkedin/YOUR_COMPOSIO_API_KEY" \
  --headers "X-API-Key:YOUR_COMPOSIO_API_KEY"
```

Then restart Claude Code:
```bash
exit
claude
```

---

## Step 4 — Verify the Connections

In Claude Code, run:
```bash
claude mcp list
```

You should see both `twitter-composio` and `linkedin-composio` listed.

---

## Step 5 — Install GitHub CLI (if not already)

The skill uses `gh` (GitHub CLI) to create repos:

```bash
# macOS
brew install gh

# Ubuntu/Debian
sudo apt install gh

# Then authenticate:
gh auth login
```

Follow the prompts — choose "GitHub.com", "HTTPS", and log in via browser.

---

## Troubleshooting

**"MCP server not found"**: Make sure you restarted Claude Code after adding the servers.

**"Authentication failed" on Twitter/X**: Go back to Composio → Apps → disconnect and reconnect Twitter.

**"Unauthorized" on LinkedIn**: Same — reconnect LinkedIn in Composio dashboard.

**`gh` command not found**: Install GitHub CLI (Step 5 above).

---

## You're Done!

Once this setup is complete, the `project-launch` skill handles everything automatically.
No more manual setup needed for future projects.
