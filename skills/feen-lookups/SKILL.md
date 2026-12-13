---
name: feen-lookups
description: "Operational reads in Feen: which Feen tools to call and how to read their results. Use it before answering about this topic from Feen's data."
---
# Operational reads

Feen is a Belgian invoicing and bookkeeping app; this connection reads and prepares work for one company. Feen computes every figure, total, VAT amount and status: quote them as returned, never add, subtract or recompute them. Writing is preparing: a draft or an action plan that the user approves in Feen, never sent or paid from here.

- Call get_profile first to know the company (legal form, VAT regime, fiscal year, declared preferences).
- Find a client, supplier or document by search, then read it by its ID.
- A list is a page: filter or read the next page before saying it is complete.
- Dates are inclusive, in Europe/Brussels. Turn a period the user names into explicit dates and say which period you used.
- After a draft or a plan, give the user its Feen link to review and approve it; read the outcome later with get_draft_proposal_result or get_action_plan.
- Answer in the user's language (French, Dutch or English).

- Transactions carry signed amounts (debits negative). Keep the document and matching filters
  the user asked for. A transaction without a matched document may still be justified.
- Suppliers: search_clients(role="supplier").
- Registry (BCE): an unavailable status means the lookup failed, not that the company does not
  exist.
- New client without a VAT number: registry_search(name), show the candidates and ask which one
  when several match; then plan create_counterparty from the chosen record (enterprise number,
  address) before the create_invoice step that references it.
- company_intel reads a counterparty's public record: the filed accounts (equity, revenue, gross
  margin, result, with their fiscal year) are the latest on file and not current figures. An
  unavailable status or a section listed in unavailable_sections means the registers failed to
  answer, not that nothing exists. State what the figures show; do not issue a creditworthiness
  verdict or invent a rating.
- Delivery options tell whether a document can go by email or Peppol and whether it was sent.
  get_peppol_status gives the company's stored Peppol registration, not live network health.
- Duplicate contacts are suggestions with their evidence.
- search_documents finds what a document says: the item bought or billed, a name, a number,
  scanned text. Pass the distinctive words only (« écran », not the sentence), then open the best
  hit with get_invoice. A missing hit means no document holds those words, not that none exists.
- Products: list_products and get_product for catalogue prices and VAT rates.
- Payments missing a receipt: list_transactions(document_required=true, has_match=false).
- list_match_suggestions: the pairs Feen proposes to reconcile, with their score and evidence.
- These tools read only; sending and matching happen through plans.
