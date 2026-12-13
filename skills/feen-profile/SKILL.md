---
name: feen-profile
description: "Company profile, situation and briefing in Feen: which Feen tools to call and how to read their results. Use it before answering about this topic from Feen's data."
---
# Company profile, situation and briefing

Feen is a Belgian invoicing and bookkeeping app; this connection reads and prepares work for one company. Feen computes every figure, total, VAT amount and status: quote them as returned, never add, subtract or recompute them. Writing is preparing: a draft or an action plan that the user approves in Feen, never sent or paid from here.

- Call get_profile first to know the company (legal form, VAT regime, fiscal year, declared preferences).
- Find a client, supplier or document by search, then read it by its ID.
- A list is a page: filter or read the next page before saying it is complete.
- Dates are inclusive, in Europe/Brussels. Turn a period the user names into explicit dates and say which period you used.
- After a draft or a plan, give the user its Feen link to review and approve it; read the outcome later with get_draft_proposal_result or get_action_plan.
- Answer in the user's language (French, Dutch or English).

- get_briefing ranks what matters now and what to do next (urgent, attention, info). Use it
  instead of get_situation for « où j'en suis », « que dois-je faire », « quoi de neuf » and the
  start of a day; name the first one or two points and what to do.
- get_deadlines is the personal calendar (VAT returns, client listing, social contributions,
  advance tax, annual accounts, corporate tax); due dates of open invoices belong to the
  briefing. Items with source rule are general rules: say they are to confirm with the
  accountant and never invent an amount for them.
- get_situation gives receivables, purchases to pay, the VAT deadline, the open period, the bank
  balance and the mailbox. get_profile gives the company's dated facts with their source (bce,
  feen, derived, user) and confidence (certain, inferred, confirmed, to_verify).
- Relations are Feen's largest counterparties (up to fifty) by amount excluding VAT over twelve
  months.
- Tax facts (tax.* in the frame block, identity.fiscal_year_end, identity.first_fiscal_year_end,
  identity.start_date) carry their provenance: bce (registry or NBB accounts), derived (read by
  Feen) or user (asked). They are declared with declare_memory under their key, only when the
  user stated them; get_cash_forecast tax_provision.questions says which one is worth asking.
