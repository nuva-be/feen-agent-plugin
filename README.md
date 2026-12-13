<div align="center">

<img src=".claude-plugin/icon.png" alt="Feen" width="96" height="96">

# Feen for Claude

**Your Belgian bookkeeping, in Claude.**<br>
Read your invoices, payments, VAT and cash, then prepare work that you approve in Feen.

[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-2454E6?style=flat-square)](#install)
[![MCP](https://img.shields.io/badge/MCP-mcp.feen.be-101B3D?style=flat-square)](#what-you-get)
[![License: MIT](https://img.shields.io/badge/license-MIT-101B3D?style=flat-square)](LICENSE)

[Website](https://www.feen.be) · [Install](#install) · [What you get](#what-you-get) · [Privacy](https://www.feen.be/privacy)

</div>

---

> [!NOTE]
> Feen's MCP server is not open yet. You can install the plugin today; it connects as soon as the server goes live.

## Install

In Claude Code:

```text
/plugin marketplace add nuva-be/feen-agent-plugin
/plugin install feen@feen
```

Then run `/mcp`, pick **feen** and sign in to Feen. On Feen's consent screen you choose the company and what Claude may do. You can revoke access at any time in Feen, under **Connected apps**.

## What you get

| | Name | What it does |
|---|---|---|
| **MCP server** | `feen` | Feen's tools: company profile, documents, clients and suppliers, bank, VAT, cash forecast, drafts and action plans |
| **Skills** | `feen-accounting` · `feen-plans` · `feen-profile` · `feen-lookups` · `feen-graph` | How to answer each kind of question from Feen's data |
| **Commands** | `/feen:briefing` · `/feen:unpaid-invoices` · `/feen:vat-return` · `/feen:period-closing` · `/feen:pay-myself` | Common requests, ready to run |
| **Agent** | `feen-bookkeeper` | Answers bookkeeping questions and prepares work, following Feen's rules |

## Try it

```text
/feen:briefing
/feen:vat-return Q4 2026
/feen:period-closing March 2026
Who owes me money, and how late are they?
Prepare a quote for Acme: 3 days of consulting at €650 a day.
```

## You stay in control

- **Feen computes, Claude quotes.** Every figure, total, VAT amount and status comes from Feen, as returned.
- **Nothing leaves without you.** Claude never sends, pays or files anything. A write is a draft or an action plan that you approve in Feen.
- **Scoped access.** One company, the permissions you granted. Access ends when you revoke it or change your Feen password.

## For maintainers

Skills and commands are generated from Feen's catalog, the same text that Feen's in-app assistant and MCP server use. Don't edit them by hand:

```bash
python scripts/generate.py --source path/to/assistant-tools.json          # write
python scripts/generate.py --source path/to/assistant-tools.json --check  # fail on drift
```

`agents/`, `.mcp.json` and `.claude-plugin/` are written by hand.

---

<div align="center">
<sub>Made in Belgium by <a href="https://www.feen.be">Feen</a> · <a href="LICENSE">MIT</a> · <a href="https://www.feen.be/privacy">Privacy</a></sub>
</div>
