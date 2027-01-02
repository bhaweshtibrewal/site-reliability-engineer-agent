# Changelog

All notable changes to Site reliability engineer are listed here. Versions follow semantic versioning.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Site Reliability Engineer: find out what broke and how to get back online". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

Fixes to `site_check.py`, found by an independent review.

- Fixed: an address with a space or a letter such as "é" was reported as an app that dies, with the advice to roll back. The request had never
  left your machine. It is sent the way a browser sends it now, in redirects too.
- Fixed: a mistyped address, such as one with a space in the name, stops with exit code 2 before any request.
- Fixed: a public site could send the script to an address inside your private network. It names the redirect now and does not go there.

## v0.5.0

- New: `scripts/site_check.py` says which layer of a site is down (domain, server, certificate, host, Cloudflare, app or page) and the next
  step. It also checks a list of services and waits until every address shows a commit. Tests included. CI runs them.
- New: `references/roll-back.md` has the rollback of nine hosts, what does not come back and what the next deploy does. Read on
  31 December 2026.
- Changed: a founder who is alone at night is the default. Severity, roles and the long review moved below that in
  `references/incident-response.md`.
- `references/deploy-watch.md` names the variable that holds the commit on five hosts.
- `SKILL.md` is shorter. During an outage it asks for the address and nothing else.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `site-reliability-engineer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
- Upgraded after the crew review: new workflow steps, references, a worked example and named hand-offs.
