# Daily use

Day to day, the team describes the task, checks what Claude asked, and takes the delivery to whoever approves.

## Ways to ask

| Way | When to use | Example |
|---|---|---|
| Plain language | Most of the time | "Prepare the collection for a rent that is 20 days overdue" |
| Direct skill | When you already know the process | `/rt-finance:collections` |
| Command | Recurring tasks with a defined input | `/rt-property-management:rt-screen-tenant` |
| Agent | A task that involves a whole role | "Use the rt-lease-admin agent to review the portfolio" |
| Router | When you do not know who handles it | `/rt-executive:router-executive` |
| Guide | When you do not know what exists or where to start | `/rt-executive:rt-guide` |

## A good request

Always give:

1. **Country and city**, or state.
2. **Goal**: what must come out ready.
3. **Data**: amounts, dates, index, guarantee and relevant clauses.
4. **Situation**: what has already happened and the deadline.

Compare:

| Vague request | Complete request |
|---|---|
| "Do the rent adjustment" | "Brazil. Fictitious contract adjusted by IPCA. Calculate the new rent from R$ 3,500.00, with cumulative change of 4.62%, and prepare the notice to the tenant for review" |

Use names and documents only when the task needs them. In tests, use fictitious data.

## Suggested routine

The cadences below are a starting point. The package does not define owners or deadlines: each company adjusts its own.

| When | Activity | Where to ask |
|---|---|---|
| Daily | Reconcile receipts and identify late payments | `rt-finance:accounts-receivable` |
| Daily | Qualify leads and schedule visits | `rt-pre-sales:lead-qualification`, `rt-pre-sales:visit-scheduling` |
| Daily | Triage maintenance requests | `rt-property-management:maintenance-requests` |
| Daily | Collect listings and see what changed | `/rt-property-management:rt-market-collect` |
| Weekly | Resume open contacts | `rt-pre-sales:follow-up-cadence` |
| Weekly | Update the cash projection | `rt-finance:cash-flow-forecast` |
| Weekly | Review published content | `/rt-marketing:rt-content-review` |
| Monthly | Pay out amounts to owners | `rt-finance:owner-payouts` |
| Monthly | Close the month and review KPIs | `rt-finance:financial-close`, `rt-executive:company-kpis` |
| On the lease anniversary | Adjust the rent | `rt-property-management:lease-administration` |
| When a property is sold, leased or changes price | Update or withdraw the content | `rt-marketing:content-maintenance` |
| When a company document changes | Update the knowledge base | `rt-knowledge:knowledge-ingest` |
| With each new lease | Screen the tenant, contract and inspect | `rt-property-management:tenant-screening`, `rt-legal:contract-drafting-review`, `rt-property-management:move-inspections` |

## Requests by area

| Area | Sample request |
|---|---|
| Leasing | "Brazil. Build the tenant screening file with the attached documents and point out what is missing" |
| Finance | "Brazil. Prepare the month's payout statement with a 10% management fee and an authorized repair of R$ 350.00" |
| Legal | "Brazil. Review this residential lease draft and list the clauses at risk" |
| Marketing | "Write the listing for property AP-101 for the portal and register it for approval" |
| Marketing | "AP-101 was leased: what needs to come down?" |
| Documents | "What does our legal practice say about the security deposit?" |
| Market | "Which auction properties under R$ 400k have a round in December?" |
| Sales | "Brazil. Simulate the financing under SAC and Price and show the income commitment" |
| Appraisal | "Do the comparative market analysis with these six samples" |
| Works | "Build the scope and budget for this property's renovation, with contingency" |
| Management | "Review the approval matrix and point out segregation-of-duties conflicts" |

## Example: overdue rent

Fictitious data: rent of R$ 2,500.00, due on 2026-11-05 and paid on 2026-11-15. Claude runs the receivables script:

```
python3 accounts_receivable.py --valor-principal 2500.00 --data-vencimento 2026-11-05 --data-pagamento 2026-11-15
```

| Result | Value |
|---|---|
| Days late | 10 |
| Fine | R$ 50.00 |
| Interest | R$ 8.33 |
| Updated amount | R$ 2,558.33 |

The script warns that it applied the default percentages of a 2% fine and 1% interest per month. **Check the contract before you use the amount.**

## Example: owner payout

Fictitious data: rent received of R$ 5,000.00, management fee of 10%, authorized repair of R$ 350.00 and clearing on 2026-11-10.

```
python3 owner_payout.py --aluguel-recebido 5000 --taxa-adm-pct 10 --reparos-autorizados 350 --data-compensacao 2026-11-10
```

| Result | Value |
|---|---|
| Management fee | R$ 500.00 |
| Total deductions | R$ 850.00 |
| Net payout | R$ 4,150.00 |
| Expected date | 2026-11-13 |

The default period is three business days. Holidays must be provided, or the date considers only weekends.

## How to read the delivery

| What appears | What to do |
|---|---|
| Pending items | Provide the data or record the decision |
| Items marked as a proposal | Choose and confirm before applying |
| Named approver | Take the delivery to that person |
| Draft reference | Ask for professional review on what is decisive |
| Calculation warnings | Check the contract and assumptions |
| Quoted passage from a company document | Open the original and check that it is approved |
| Content check errors | Fix the text before approving |

## Before you use a delivery

- [ ] The country and state are correct.
- [ ] The amounts and dates match the contract.
- [ ] The company decisions used are confirmed.
- [ ] The decisive legal rule was checked at the official source.
- [ ] The person with authority approved.
