---
name: feen-graph
description: "Counterparty relation in Feen: which Feen tools to call and how to read their results. Use it before answering about this topic from Feen's data."
---
# Counterparty relation

Feen is a Belgian invoicing and bookkeeping app; this connection reads and prepares work for one company. Feen computes every figure, total, VAT amount and status: quote them as returned, never add, subtract or recompute them. Writing is preparing: a draft or an action plan that the user approves in Feen, never sent or paid from here.

- Call get_profile first to know the company (legal form, VAT regime, fiscal year, declared preferences).
- Find a client, supplier or document by search, then read it by its ID.
- A list is a page: filter or read the next page before saying it is complete.
- Dates are inclusive, in Europe/Brussels. Turn a period the user names into explicit dates and say which period you used.
- After a draft or a plan, give the user its Feen link to review and approve it; read the outcome later with get_draft_proposal_result or get_action_plan.
- Answer in the user's language (French, Dutch or English).

- get_counterparty_relation gives Feen's relation with one counterparty: role, rhythm, invoices
  and amount excluding VAT over twelve months, billing email, average payment days and Peppol
  registration. Resolve the counterparty ID first.
- Use it when the user asks who a client is or how the relation goes.
- A null relation means no invoice in twelve months. Average payment days describe past
  behaviour, which you can compare with the agreed terms.
