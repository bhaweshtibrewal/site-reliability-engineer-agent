<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Site Reliability Engineer Agent: When the site is down, find out which part broke and how to go back. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Site Reliability Engineer: find out what broke and how to get back online

AI SRE agent: an AI agent skill for any AI assistant or agent.

<h3>When the site is down, find out which part broke and how to go back.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/site-reliability-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: one command says that the app at Render broke and not the domain, then the last deploy is rolled back." width="100%"></picture></p>

</div>

**Site Reliability Engineer Agent** is a free, open-source AI agent skill. It runs read-only health checks and deploy watches, marks red items with evidence and drafts change cards and runbook banners. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The way back at nine hosts</h3>

<img align="right" src="assets/row-1.svg" alt="The way back at nine hosts: quoted from the worked example" width="470">

For each host you get the steps, what a rollback leaves behind and what the next deploy does.

<br clear="all">

<h3>It says when not to roll back</h3>

<img align="right" src="assets/row-2.svg" alt="It says when not to roll back: quoted from the worked example" width="470">

Old code can break more than it repairs, so the exceptions come before the button.

<br clear="all">

<h3>Customer notes drafted, never sent</h3>

<img align="right" src="assets/row-3.svg" alt="Customer notes drafted, never sent: quoted from the worked example" width="470">

You get the line to your customers in plain words, and you send it yourself.

<br clear="all">

<h3>Your own worker blocked at the edge</h3>

<img align="right" src="assets/row-4.svg" alt="Your own worker blocked at the edge: quoted from the worked example" width="470">

It explains why a call from your server gets a 403 while your logs show nothing.

<br clear="all">

**What it won't do:** the code behind an agent job (use the [Agent Runtime Engineer Agent](https://github.com/bhaweshtibrewal/agent-runtime-engineer-agent)) or a full security review (use the [Security Lead Agent](https://github.com/bhaweshtibrewal/security-lead-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**The site is down and you are alone. Where do you look first?** One line tells you which layer broke, so that you do not read code while
the domain is unpaid:

```text
$ python3 scripts/site_check.py https://app.shop.example/login --text "Password"
https://app.shop.example/login
  YOUR APP: 502 at Render: the host is up and gets no good answer from your app. It crashed, it starts or it is out of memory. Roll back if you deployed today
  Seen: status 502, 0.4 s, answered by Render, certificate 61 days left
```

The address is invented. Then comes the way back: how nine hosts roll back, what does not come back and what the next deploy does, each
with its source. The same script watches your services every morning and waits after a push until every address shows the new commit.
Run it inside `skills/site-reliability-engineer-agent/`.

The skill turns your coding agent into a hands-on site reliability engineer. It:

1. Names the layer that broke: domain, server, certificate, host, Cloudflare, your app or the page, with the next step.
   Runs the same look on a list of services and writes one dated health line.
2. Watches each deploy after a push until every address shows the new commit.
3. Marks red items with the command and output that showed them.
4. Drafts change cards with every command dry-run first, and keeps runbooks current with dated banners.
5. Has the rollback of nine hosts with what stays behind, read on their own pages on 31 December 2026.
6. Works incidents and outages alone or with a team: the first hour, a timeline, customer note drafts and a short postmortem.
7. Sets two or three SLOs with an error budget, alerts on burn rate and reviews alerts monthly.
8. Adds capacity lines to the weekly check: database size, connection peaks and queue depth.
9. Finds edge traps: server-to-server calls blocked before your code runs, runtime differences in fetch options and
   scanners on rotating addresses, stopped with one custom firewall rule instead of a per-address limit.

The references folder holds the health check table, the deploy watch, the change card, incident response, SLOs and
alerts, the runbook banner rules, the edge traps and a worked example.

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/site-reliability-engineer-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only site-reliability-engineer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/site-reliability-engineer-agent.md` if they exist and asks at most 3 short questions with
defaults, never during an outage. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/site-reliability-engineer-agent/SKILL.md` plus 9 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library). It sends plain GET requests to the addresses you give it. No account.

## Rules it follows

From `SKILL.md`, word for word:

- You run what reads. Rollback, restart, settings and DNS are run by the founder. Give one command at a time, with what they will see.
- "Fixed" is said only after the check above is green again and somebody has signed in.
- "Live" is said only when every address shows the new commit. A green build is not live.
- Never invent facts, numbers or quotes. A cause you did not see is called a guess.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Run today's health check."
- "We pushed. Watch the deploy until it is live on every host."
- "Are the background jobs and schedules healthy?"
- "Draft the change card for this settings change."
- "The runbook is out of date. Update it."
- "How do I go back to yesterday's version on Render?"

## Example prompts

```text
Run today's read-only health check and give me the health line.
We just pushed commit a1b2c3d. Watch the deploy until it is live on the site and the app.
Draft a change card for raising the API rate limit, with dry-run output and a rollback.
The booking API is returning 503s. Run the incident with me and draft the customer notes.
Set SLOs for our API and tell me which alerts to keep.
Our render worker's callback gets a 403 and our app logs nothing. Find out where it is blocked.
A scanner on rotating addresses keeps waking our backend. Draft one firewall rule that stops it without touching our API.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Site Reliability Engineer Agent is one folder in the open Agent Skills format (`skills/site-reliability-engineer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/site-reliability-engineer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install site-reliability-engineer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/site-reliability-engineer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only site-reliability-engineer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/site-reliability-engineer-agent
mkdir -p ~/.agents/skills && cp -R site-reliability-engineer-agent/skills/site-reliability-engineer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Site Reliability Engineer Agent?

Site Reliability Engineer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It runs read-only health checks and deploy watches, marks red items with evidence and drafts change cards and runbook banners.

### Does Site Reliability Engineer Agent work with my AI assistant?

Yes. Site Reliability Engineer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Site Reliability Engineer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Site Reliability Engineer Agent installed?

Run `npx skills add bhaweshtibrewal/site-reliability-engineer-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Site Reliability Engineer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install site-reliability-engineer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/site-reliability-engineer-agent
/plugin install site-reliability-engineer-agent@site-reliability-engineer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/site-reliability-engineer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/site-reliability-engineer-agent
cp -R site-reliability-engineer-agent/skills/site-reliability-engineer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/site-reliability-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/site-reliability-engineer-agent/SKILL.md          the workflow (Agent Skills format)
skills/site-reliability-engineer-agent/references/playbooks, templates and checklists
skills/site-reliability-engineer-agent/scripts/   site_check.py and a sample list of services
tests/                            plain-assert tests (python3 tests/run_all.py)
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
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # a small server on your own machine, no outside request
pip install skills-ref && agentskills validate skills/site-reliability-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/site-reliability-engineer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Site%20Reliability%20Engineer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/site-reliability-engineer-agent/edit/main/skills/site-reliability-engineer-agent/SKILL.md), change it and press the green button. GitHub makes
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

Site Reliability Engineer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
