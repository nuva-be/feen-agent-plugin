# Feen for Claude

A Claude Code plugin for [Feen](https://www.feen.be), the Belgian invoicing and bookkeeping app. It connects Feen's MCP server and teaches Claude how to use it: read your invoices, payments, VAT and cash, and prepare drafts and action plans that you approve in Feen.

> The Feen MCP server (`https://mcp.feen.be/mcp`) is not open yet. The plugin installs today and connects once the server is live.

## Install

```text
/plugin marketplace add nuva-be/feen-agent-plugin
/plugin install feen@feen
```

Then run `/mcp`, choose **feen** and sign in to Feen. You choose the company and what Claude may do (read, prepare drafts) on Feen's consent screen; you can revoke access anytime in Feen, under Connected apps.

## What you get

| Kind | Name | What it does |
|---|---|---|
| MCP server | `feen` | Feen's tools: profile, documents, clients and suppliers, bank, VAT, cash forecast, drafts and action plans |
| Skills | `feen-accounting`, `feen-plans`, `feen-profile`, `feen-lookups`, `feen-graph` | How to answer each kind of question from Feen's data |
| Commands | `/feen:briefing`, `/feen:unpaid-invoices`, `/feen:vat-return <period>`, `/feen:period-closing <period>`, `/feen:pay-myself` | Common requests, ready to run |
| Agent | `feen-bookkeeper` | Answers bookkeeping questions and prepares work, following Feen's rules |

## What Claude can and cannot do

- Feen computes every figure, total, VAT amount and status; Claude quotes them as returned.
- Claude never sends, pays or files anything. A write is a draft or an action plan that you approve in Feen.
- Access covers one company and the permissions you granted, and ends when you revoke it or change your Feen password.

## Maintainers

Skills and commands are generated from Feen's catalog, the same text Feen's in-app assistant and MCP server use. Do not edit them by hand:

```bash
python scripts/generate.py --source path/to/assistant-tools.json          # write
python scripts/generate.py --source path/to/assistant-tools.json --check  # fail on drift
```

`agents/`, `.mcp.json` and `.claude-plugin/` are written by hand.

## License

MIT. Privacy: https://www.feen.be/privacy
