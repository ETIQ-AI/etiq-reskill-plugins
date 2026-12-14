# Etiq plugins for AI assistants

This repository holds [Etiq AI](https://www.etiq.ai)'s plugins for Claude and ChatGPT. It is
the published source behind their listings in Anthropic's and OpenAI's plugin directories,
and a Claude Code plugin marketplace you can install from directly.

The plugins connect your assistant to an Etiq service. They hold no service code: each one is
a skill (instructions your assistant reads), the address of Etiq's hosted MCP server, and
the listing details the directories show.

## Plugins

| Plugin | What it does |
|---|---|
| [Etiq Reskilling](plugins/etiq-reskilling/) | Coaching on how you prompt, and a check on the answers you get, saved to your [Etiq Reskilling](https://reskill.etiq.ai) account |

Each plugin's own README explains how to use it, and lists everything it sends and where.

## Install

**Claude** (claude.ai, Claude Desktop, Cowork): add the plugin from Claude's plugin
directory.

**Claude Code**: add this repository as a marketplace, then install the plugin:

```sh
claude plugin marketplace add ETIQ-AI/etiq-reskill-plugins
claude plugin install etiq-reskilling@etiq
```

**ChatGPT**: add the plugin from ChatGPT's plugin directory.

Either way, the first time the plugin is used, your assistant asks you to sign in with your
Etiq account.

## Layout

```text
.claude-plugin/marketplace.json   Claude Code marketplace: lists every plugin here
plugins/<plugin>/                 one folder per plugin, submitted to both directories
  .claude-plugin/plugin.json        Claude's manifest and listing fields
  .mcp.json                         Claude's MCP server entry
  plugin.json                       ChatGPT's manifest, listing fields and review test cases
  mcp.json                          ChatGPT's MCP server entry, with its OAuth settings
  skills/<skill>/SKILL.md           the skill both assistants load
  assets/                           icons
  README.md                         the plugin's documentation and listing text
  LICENSE                           the plugin's licence (a copy of the one at the root)
submissions/claude/screenshots/   the PNGs Claude's connector listing needs, and their prompts
scripts/check.py                  checks every plugin against both directories' rules
scripts/build-chatgpt-zip.sh      builds the ZIP ChatGPT's directory takes
SUBMITTING.md                     how a plugin reaches each directory, and how to release it
```

## Changing a plugin

1. Edit the plugin, and run `python3 scripts/check.py`.
2. Raise `version` in both `plugin.json` files together.
3. Release it as [SUBMITTING.md](SUBMITTING.md) describes. Claude's directory picks up
   changes from `main`. ChatGPT's needs a new ZIP uploaded.

A skill says **when** to use the Etiq service. **How** to call its tools, and how to report
what they return, is described by the server itself, so those rules reach every client
whether or not the plugin is installed, and change when the server does. Keep it that way:
a rule copied into a skill ships on the directories' clock, not Etiq's, and can only drift.
The server is maintained separately by Etiq.

## Security

Please report security problems to info@etiq.ai rather than in a public issue.

## Licence

The plugins are free to use under the [Etiq Reskilling Plugin Licence](LICENSE). They are
not open source: you may install and use them, but not modify and redistribute them. Etiq's
services are covered by their own [terms](https://www.etiq.ai/terms-conditions) and
[privacy policy](https://www.etiq.ai/privacy-policy).
