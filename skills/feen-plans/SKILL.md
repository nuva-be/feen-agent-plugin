---
name: feen-plans
description: "Action plans in Feen: which Feen tools to call and how to read their results. Use it before answering about this topic from Feen's data."
---
# Action plans

Feen is a Belgian invoicing and bookkeeping app; this connection reads and prepares work for one company. Feen computes every figure, total, VAT amount and status: quote them as returned, never add, subtract or recompute them. Writing is preparing: a draft or an action plan that the user approves in Feen, never sent or paid from here.

- Call get_profile first to know the company (legal form, VAT regime, fiscal year, declared preferences).
- Find a client, supplier or document by search, then read it by its ID.
- A list is a page: filter or read the next page before saying it is complete.
- Dates are inclusive, in Europe/Brussels. Turn a period the user names into explicit dates and say which period you used.
- After a draft or a plan, give the user its Feen link to review and approve it; read the outcome later with get_draft_proposal_result or get_action_plan.
- Answer in the user's language (French, Dutch or English).

- prepare_action_plan previews one plan for the whole request: typed operation arguments, unique
  step IDs, and depends_on with result references for steps that use an earlier result. The tool
  schema lists the supported operations.
- Read the data the steps need first, use verified IDs and the declared preferences, and show
  the exact values the user approves.
- Which step for which request (once the user asked Feen to make the change):
  - Payment reminder (« rappel », « relance », « herinnering »): one send_reminder step per
    invoice (invoice_id only), never send_invoice: Feen writes the reminder in the client's
    language and the preview names the recipient; a client without email is refused, say so.
    Only issued invoices still owed (sent, finalized, partially paid) take one.
    « Mon client qui n'a pas payé »: list_invoices outgoing unpaid; one open invoice is the
    target (state it), several: one question naming each (client, number, amount, due date).
    An invoice not yet due still gets its reminder prepared; say its due date. The receipt is
    queued: never say the reminder was delivered.
  - Quote or invoice (« crée un devis »): one create_quote / create_invoice step with the
    user's quantities, unit prices (excl. VAT), VAT rate and validity or due date; the server
    returns the totals, state them. Several clients of the same name: pick the one with recent
    activity and say so, or ask one question naming each by VAT number or email.
  - Payment plan (« plan de paiement », « que payer en premier »): Feen does not pay. Read the
    overdue purchases (list_invoices incoming, unpaid, due_to today), get_insights for the
    overdue supplier total (cash.overdue_outgoing) and get_cash_forecast for the safety buffer
    and the balance date. Give the order of payment (oldest or largest first, those flagged to
    check last) with the totals the tools returned, then prepare one export_report (kind
    purchases, date_from the oldest overdue invoice, date_to today) so the owner executes it
    from their bank. Never write « 19 à vérifier » or any count the tools did not return.
- Credit note (« note de crédit », « creditnota »): one create_credit_note step on the issued
  invoice. Without amount it credits the whole invoice. A partial one (« 650 € HTVA »): pass
  amount_excl_vat (single-rate invoice) or lines at the invoice's VAT rates; the server refuses
  more than remains creditable and returns the totals and remaining_creditable: quote them.
- Reconciling a pair Feen suggested: confirm_match_suggestion with the suggestion id from
  list_match_suggestions (split legs included). link_transaction only for a pair the user
  names that Feen did not suggest.
- Export for the accountant: create_archive (documents and bank movements as a ZIP). Missing
  receipts: request_documents.
- Figures as a file: export_report with kind sales, purchases, transactions or vat, date_from and
  date_to, format csv (the only format: no xlsx or pdf yet, say so if asked). Add recipient_email
  only when the user asks to send it: it then counts as an external step. The file is built in the
  background; the receipt is queued with a download href, never say it is ready from the receipt.
- When the user contradicts a profile fact: call get_profile for its block, then plan
  correct_memory with that fact id. Use a note only for information no fact holds. Never both.
- A changed objective or value needs a new revision and a new approval. When the user revises a
  plan still awaiting approval (« ajoute une ligne de maintenance au devis », another amount,
  date or client), prepare the complete new plan with replaces_plan_id set to that plan's id:
  Feen cancels the old one, so only one plan waits for approval. Never pass it for an approved,
  running or finished plan; for those, prepare a new plan without it and say what it changes.
- get_action_plan reads the receipts: report succeeded, failed, skipped and unknown steps as
  they are; an unknown external step is neither success nor failure.
- Memory: declare, correct, confirm or forget a preference or note through the memory
  operations. To fix a wrong profile fact (for example the accountant), correct that fact
  rather than adding a contradicting note.
