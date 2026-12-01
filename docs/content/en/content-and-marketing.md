# Content and marketing

The company records its brand, produces pieces with Claude's help, approves each text and follows what is published until it is withdrawn.

> **Publishing is the company's decision.** By default, a person publishes and the package records it. The company can authorize publishing through an [external tool](marketing-tools.md), always with approved text and an explicit request.

## Set up the brand

```
/rt-marketing:brand-setup
```

The same step is offered in the [company setup](getting-started.md).

| Record | Content |
|---|---|
| Brand profile | Positioning, audience, tone of voice, vocabulary, visual identity, channels and approvers |
| Rules | Mandatory texts, banned terms, character limit per channel and review period by type |
| Materials | Brand guide, previous listings and campaigns, sent to the [knowledge base](company-documents.md) |

The knowledge base is optional. Without it, the content library works normally.

## The cycle of a piece

1. **Request.** The team describes the piece and gives the real property data.
2. **Drafting.** Claude writes following the brand and the country's rules.
3. **Check.** The program points out errors and warnings.
4. **Approval.** The responsible person approves that specific text.
5. **Publication.** The team publishes, or uses an authorized tool, and the place is recorded.
6. **Maintenance.** Deadlines, property changes and reviews are followed.
7. **Withdrawal.** The piece is removed from the channels and archived.

| Status | Meaning |
|---|---|
| Draft | Being written |
| In review | Awaiting a decision |
| Approved | Cleared to publish |
| Published | Recorded in at least one channel |
| Needs update | The property changed |
| Archived | Closed |

## What is checked

| Check | Result |
|---|---|
| Unfilled fields | Error |
| Exclusionary language and terms banned by the company | Error |
| Missing mandatory text and character limit | Error |
| Brazil: CRECI number in advertising and owner authorization in property listings | Error |
| Personal document number in the text | Error |
| Expired deadline or image right | Error |
| A phrase that describes the ideal resident, and unsupported promises | Warning |
| United States: broker identification and equal housing. Europe: energy class | Warning |

An error blocks approval, unless the approver records the reason for accepting it.

> **Limit of the check.** It looks for patterns in a starter list. Passing does not mean the text is legally correct or free of discrimination. Human review is still needed.

## Maintenance

```
/rt-marketing:rt-content-review
```

The review first shows what is published and wrong, then what expires soon, what awaits approval and what needs to be reassessed.

When a property is sold, leased, withdrawn or changes price, every piece with the same reference is flagged:

| Request | Effect |
|---|---|
| "Property AP-101 was leased" | Lists where each piece is still published, for withdrawal |
| "The price of AP-205 changed" | Flags the pieces for a new version and approval |

Pieces without a property reference are not found this way. The review does not run by itself: set a day and an owner.

## Everyday requests

| Request | Expected result |
|---|---|
| "Brazil. Write the listing for property AP-101 for the portal" | Text, check and pending items |
| "Prepare three posts for the December campaign" | Drafts registered for review |
| "What expires in the next 30 days?" | List by deadline |
| "Update the listing with the new price" | A new version, which needs new approval |

## Where the files live

| Path in the project | Content |
|---|---|
| `marketing-content/brand.md` | Brand profile |
| `marketing-content/rules.json` | The company's rules |
| `marketing-content/items/` | All versions of each piece |
| `marketing-content/approved/` | Approved, current text |
| `marketing-content/registry.json` | Status, approvals, publications and history |

Messages sent to many people by pre-sales, CRM and post-sales follow the same cycle.

## Care

- Do not use anyone's image, testimonial or name without recorded permission.
- The approver is recorded by the name given; the program does not confirm identity.
- Changing the file of an approved piece cancels the approval.
