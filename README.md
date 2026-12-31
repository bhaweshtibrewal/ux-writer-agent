<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="UX Writer Agent: The UX writer that reads your code before it writes a word. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# UX Writer: clear words for every button, error and empty page

AI UX writing agent: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>The UX writer that reads your code before it writes a word.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.4.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/ux-writer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of string_lint.py: nine problems named by file and key, then none after the fixes." width="100%"></picture></p>

</div>

**UX Writer Agent** is a free, open-source AI agent skill. It writes every sentence inside a product, checked against the code, with one word per idea and decision-ready options. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>No stock phrases</h3>

<img align="right" src="assets/row-1.svg" alt="No stock phrases: a captured run" width="470">

It flags "oops", "something went wrong" and other filler, so every error says what happened and what to do next.

<br clear="all">

<h3>Placeholders match in every locale</h3>

<img align="right" src="assets/row-2.svg" alt="Placeholders match in every locale: a captured run" width="470">

It compares each locale with the base file and names the key where a placeholder or a whole string went missing.

<br clear="all">

<h3>One word per idea</h3>

<img align="right" src="assets/row-3.svg" alt="One word per idea: a captured run" width="470">

Give it your glossary and it names every string that still uses a word you retired.

<br clear="all">

<h3>House punctuation, your call</h3>

<img align="right" src="assets/row-4.svg" alt="House punctuation, your call: a captured run" width="470">

A long dash or a comma before the final "and" fails the run by default. One flag switches either rule.

<br clear="all">

**What it won't do:** marketing pages (use the [Content Writer Agent](https://github.com/bhaweshtibrewal/content-writer-agent)) or translation pipelines (use the [Localization Engineer Agent](https://github.com/bhaweshtibrewal/localization-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The UX Writer agent owns the words inside the product and checks each one against the code.

Every string follows configurable house writing defaults: the outcome or action first, one idea per string, terms
defined on first use, no long dashes, no comma before the final "and" and no hype words. A product's own style guide
replaces them.

1. **Code-first truth.** Every sentence is true in every state where it shows.
2. **Patterns.** Errors, empty states, notices, agent and API messages, confirmation dialogs, success messages and
   emails.
3. **Glossary and options.** One word per idea and option sets with a pick.
4. **Accessibility text.** Alt text, names for icon buttons, link text, live announcements and form errors.
5. **Localisation readiness.** No concatenation, ICU plurals, room to grow and locale formatting.
6. **String linter.** `string_lint.py` flags length, glossary words, stock phrases and placeholder mismatches across
   locales.
7. **House punctuation.** `string_lint.py` now fails by default (exit 1) on a long dash or a comma before the final
   "and" or "or" in any string. To switch either one, set `long_dash: allow` or `serial_comma: off` in
   `.crew/profile.md` (shared keys every crew member reads), or pass `--long-dash allow` or `--serial-comma off` for one
   run. A flag you type wins over the profile.
8. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/ux-writer-agent.md`, detects what it can and
   asks at most 5 questions with defaults (never a secret, never over your edits).

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/ux-writer-agent
cd ux-writer-agent/examples
python3 ../skills/ux-writer-agent/scripts/string_lint.py before/en.json --compare before/fr.json --glossary glossary.csv
python3 ../skills/ux-writer-agent/scripts/string_lint.py after/en.json --compare after/fr.json --glossary glossary.csv
python3 ../skills/ux-writer-agent/scripts/string_lint.py errors.json
python3 ../skills/ux-writer-agent/scripts/string_lint.py checkout.en.json --compare checkout.fr.json
python3 ../skills/ux-writer-agent/scripts/string_lint.py settings.json --glossary glossary.csv
python3 ../skills/ux-writer-agent/scripts/string_lint.py notices.json
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/ux-writer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add ux-writer -- npx -y bhaweshtibrewal-crew --only ux-writer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/ux-writer-agent.md` (this role's answers). If they are missing it detects what it can from your project, asks
at most 5 short questions with a default for each and shows what it will save before saving it. Say "skip" to use the
defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a secret (only the
name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/ux-writer-agent/SKILL.md` plus 6 reference files and 1 standard-library script that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Open the code first. If a line describes behaviour, confirm that behaviour in the function responsible.
- Promise only what ships. Show only figures that are final, measured and public.
- If a test asserts the exact text, update the text and the test in the same change.
- Copy that the owner must approve (emails sent under a person's name, legal wording, pricing) is prepared as options, not shipped.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Write the empty state for this screen."
- "Rewrite these error messages in our house style: outcome first and one idea each."
- "Our error messages are confusing. Rewrite them."
- "Write the onboarding checklist."
- "Write the notice users see when they hit a usage limit."
- "Review the error messages our API returns to agents."
- "Write the welcome email" or "the password reset email."
- "We use three words for the same thing. Pick one."
- "Write the alt text and accessible names for this screen."
- "Are our strings ready for translation?"

## Example prompts

```text
Rewrite the error messages in src/components/upload/. Read the code first and check each message is true in every state.

Our API returns errors to AI agents. Review the messages in src/api/errors.ts and make each one self-contained with a next action.

Write the empty state, loading state and first-run checklist for the reports screen. The space is 320 px wide.

Run scripts/string_lint.py on locales/en.json against fr.json and de.json with our glossary and fix what it flags.

Write the confirmation dialog, success message and error for deleting a project, plus the accessible name for the delete icon.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

UX Writer Agent is one folder in the open Agent Skills format (`skills/ux-writer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install ux-writer-agent@bhaweshtibrewal` or copy `skills/ux-writer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/ux-writer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/ux-writer-agent
mkdir -p ~/.agents/skills && cp -R ux-writer-agent/skills/ux-writer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is UX Writer Agent?

UX Writer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It writes every sentence inside a product, checked against the code, with one word per idea and decision-ready options.

### Is UX Writer Agent a Claude skill?

Yes. UX Writer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does UX Writer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does UX Writer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/ux-writer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can UX Writer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is UX Writer Agent installed?

Run `npx skills add bhaweshtibrewal/ux-writer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is UX Writer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install ux-writer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/ux-writer-agent
/plugin install ux-writer-agent@ux-writer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/ux-writer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/ux-writer-agent
cp -R ux-writer-agent/skills/ux-writer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/ux-writer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/ux-writer-agent/SKILL.md          the workflow (Agent Skills format)
skills/ux-writer-agent/references/       playbooks, templates and checklists the workflow loads
skills/ux-writer-agent/scripts/          standard-library helper scripts
tests/                            tests for the scripts (python3 -I tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic turns off checks that only apply to video-study repos
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/ux-writer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/ux-writer-agent/issues/new?template=agent-got-it-wrong.yml&agent=UX%20Writer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/ux-writer-agent/edit/main/skills/ux-writer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

UX Writer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
