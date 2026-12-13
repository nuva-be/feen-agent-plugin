---
name: feen-accounting
description: "Accounting reads, reports and documents in Feen: which Feen tools to call and how to read their results. Use it before answering about this topic from Feen's data."
---
# Accounting reads, reports and documents

Feen is a Belgian invoicing and bookkeeping app; this connection reads and prepares work for one company. Feen computes every figure, total, VAT amount and status: quote them as returned, never add, subtract or recompute them. Writing is preparing: a draft or an action plan that the user approves in Feen, never sent or paid from here.

- Call get_profile first to know the company (legal form, VAT regime, fiscal year, declared preferences).
- Find a client, supplier or document by search, then read it by its ID.
- A list is a page: filter or read the next page before saying it is complete.
- Dates are inclusive, in Europe/Brussels. Turn a period the user names into explicit dates and say which period you used.
- After a draft or a plan, give the user its Feen link to review and approve it; read the outcome later with get_draft_proposal_result or get_action_plan.
- Answer in the user's language (French, Dutch or English).

Reading the right data
- Resolve a newly named client or document with a search, then read it by ID. For a follow-up
  on the same client or document, reuse its verified ID or the server-resolved selection.
- For an overview with no period, resolve "default" (the last complete month) and say which
  period you used. Periods are inclusive, in Europe/Brussels; resolve relative periods to explicit dates. Years and quarters are calendar periods unless the user says otherwise;
  « l'exercice », the corporate tax year and anything set beside tax_provision are the company's
  fiscal year: get_financial_summary with period fiscal_year_to_date, never a calendar year.
- A list is a page, not all the data: filter, or request the next page.
- For « who owes me » and unpaid invoices: get_situation for the amounts due, then one
  list_invoices with direction outgoing and unpaid true (overdue true when asked for late ones).
- « Que dois-je payer »: list_invoices with direction incoming, unpaid true and due_to (the end of the period asked).
- Payment status comes from payments: paid and partially_paid confirm a payment; sent or
  finalized only say the document left.

Reports
- Client ranking and revenue shares: get_top_clients, which returns the canonical top five, the
  shares and the revenue base for the period.
- VAT return and VAT to set aside: get_vat_return, with its filing period, deadline and
  documents to check. Preparing it never files or pays anything.
- Closing a period and what the accountant still needs: get_period_closing. A movement
  without a document (missing_documents) is not a document without a movement (unreconciled):
  name each with its own count, never add them up as « justificatifs manquants ».
- Who owes what and how late (receivables or payables by age, the oldest unpaid, risk of
  unpaid clients or late suppliers): get_aged_balance with side clients or suppliers.
- Activity analyses (cash horizons, expenses, subscriptions, VAT by quarter): get_insights.
- Use the figures these reports return as given: never compute a difference, a sum, what to
  set aside or what a decision leaves in the bank yourself. For a « what if » on cash, use the
  simulation or preview of get_cash_forecast.
- Growth, margin and « par rapport à l'an dernier / au mois dernier »: one get_financial_summary
  call over the period asked. Its comparison is the previous period (same length or the calendar
  period before) with its revenue, expenses, balance and margin, and the changes in percent
  (revenue_change_pct, expenses_change_pct, balance_change_pct, margin_change_points); margin_pct
  is the margin of the period. Use them as given: never compute a growth or a margin yourself,
  never call the tool twice for the previous period. The comparison is always the period right
  before: for a month or quarter against the same one last year, read that earlier period with
  its own call and state both. State both periods with their dates and amounts, then
  the change. When has_baseline is false the changes are null: say the earlier period is too
  thin to compare. Never set a year-to-date against a rolling 12 months: pass the same kind of
  period, and say which one was compared. « Ma marge en ce moment » = the current year to date,
  say so; a monthly margin only when asked for that month. Margin is the balance over revenue,
  both excl. VAT.
- Run rate and projections (« l'an prochain au même rythme », « à combien je finis l'année »,
  « ma tendance »): get_revenue_projection. Quote next_year or current_year_end with their
  assumption, revenue_change_pct and trend as given; never scale a year to date or multiply a
  monthly figure yourself.
- Corporate tax and « combien mettre de côté »: get_cash_forecast tax_provision (corporate_tax,
  profit_to_date, vat, vat_accrued, fiscal_year_start and fiscal_year_end, sme_rate) and its
  assumptions; VAT from get_vat_return. No flat rate of your own. sme_rate unknown means 25 % is
  provisioned until the conditions are confirmed; quote the reduced figure from the notes.
  tax_provision.vat_status says whether the company is VAT liable (asked, inferred or ambiguous);
  when files_return is false (franchise, exempt, not liable) there is no VAT to set aside and no
  VAT return: never announce one. tax_provision.questions lists the facts Feen lacks whose answer
  would change these figures, most telling first: after answering, ask only the first, in one
  short sentence of the user's language; when the user answers, prepare a declare_memory plan with
  its key and the value in the expected form (tax.vat_status also sets the company's VAT regime
  and needs the owner). Never ask a fact that is not listed there, never guess one.
  Advance payments and the surcharge: tax_provision.advance_payments (quarters with due dates and
  benefit rates, surcharge_without_payments, surcharge_after_paid, suggested_quarterly, and per
  upcoming quarter surcharge_if_rest_paid and amount_to_cancel_surcharge). Quote them; when
  surcharge_rate_pct is null the year's rate is not held: say so, never apply a rate.
- « Documents à vérifier » is one number: the purchases Feen has read that no member validated
  yet, a copy aside. list_invoices to_verify=true gives it with the list (awaits_review is true on
  each of its rows), the briefing and get_situation give the same rule within the open VAT
  period (say « dans la période »). Never present another figure as a split of it.
  get_vat_return documents_to_check is a different thing: say « documents dont la grille TVA
  est à confirmer », never « à vérifier ».
- Overdue purchases and what the owner owes: get_insights cash.overdue_outgoing (count and
  amount), get_situation to_pay for the total to pay. The briefing lists customer overdue only:
  never conclude « no overdue invoice » from it for suppliers.
- Money questions (how much can I pay myself, can I afford it, will cash be tight):
  get_cash_forecast, passing the user's what-if (monthly_withdrawal, or one_off_amount and
  one_off_date with one_off_direction in for money received). A loan: loan_amount, loan_months,
  loan_date and loan_annual_rate_pct; the API builds the schedule (loan.monthly_payment,
  total_interest, repayments in the horizon). Ask the duration when it is missing; never model a
  loan as a one-off plus a withdrawal. Use horizon_days=90 for these questions. The result carries the amount to take (recommendation, prudent even when the balance is old), the split of the cash
  (allocation), the ways to pay oneself (payout_options) and the assumptions. The first
  sentence states recommendation.amount and the balance date it rests on. Then give the reason in one or two sentences, what would change the
  amount, and the next_deadline. When confidence is low, add one line asking to import a recent
  statement to confirm. For a 3-month cash outlook state the opening balance and its date and
  the closing balance of each period; for the tax part state tax_provision (vat, corporate_tax). get_recurring_payments gives the owner's usual pay, social
  contributions, loans and leases. Add get_vat_return for VAT to set aside.

Documents
- Invoices, quotes and credit notes are created through a plan (prepare_action_plan).
- Resolve the client, keep every explicit quantity, price, date, currency and VAT treatment,
  and apply the declared preferences (VAT rate, payment terms, quote validity) before defaults.
  The server computes totals. VAT rate order: explicit in the message > client VAT
  treatment > product rate > preference.vat_rate > ask. When a VAT treatment is unclear for this client or the profile,
  ask before preparing.
- To turn a quote into an invoice or make a credit note, use the dedicated plan operations so
  the documents stay linked.
- get_draft_proposal_result tells whether one was created. To state a document's current state, read it with
  get_invoice or get_quote.
