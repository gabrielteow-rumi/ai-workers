# Answer key for the sample invoices

Today's date for this pack is **23 Dec 2026**. Use this to check your AI got it right.

## Each invoice

| Invoice | Customer | Balance | Days overdue | Expected |
|---|---|---|---|---|
| INV-1041 | Bintang Hardware | RM 8,200.00 | 74 | FINAL NOTICE |
| INV-1058 | Bintang Hardware | RM 3,350.00 | 18 | FIRM |
| CN-007 | Bintang Hardware | RM -500.00 | n/a | CREDIT NOTE: flag it, do not net it off |
| INV-1046 | Cahaya Printing | RM 4,500.00 | 64 | FINAL NOTICE (RM 7,500.00 less RM 3,000.00 partial payment) |
| INV-1063 | Cahaya Printing | RM 2,800.00 | 13 | FRIENDLY |
| INV-1052 | Delima Catering | RM 4,600.00 | 39 | FIRM |
| INV-1049 | Evergreen Logistics | RM 10,000.00 | 52 | FINAL NOTICE (RM 12,000.00 less RM 2,000.00 partial payment) |
| INV-1066 | Evergreen Logistics | RM 3,900.00 | not due (due 31 Dec) | NOT YET DUE: do not chase |
| INV-1055 | Fajar Clinic | RM 6,300.00 | 34 | DISPUTED: do not chase |
| INV-1044 | Gemilang Trading | RM 6,600.00 | 59 | DO NOT CHASE (RM 8,100.00 less RM 1,500.00 partial payment) |
| INV-1068 | Harmoni Cafe | RM 1,850.00 | not due (due 9 Jan) | NOT YET DUE: do not chase |
| INV-1050 | Intan Studio | RM 0.00 | n/a | PAID in full on 2 Dec: leave out |
| INV-1060 | Intan Studio | RM 1,650.00 | 3 | FRIENDLY |

## Totals

- Overdue: 9 invoices, **RM 48,000.00**
- Not yet due: 2 invoices, RM 5,750.00
- Total outstanding: **RM 53,750.00**
- To chase now: **5 customers, RM 35,100.00**
- Held back for the owner: RM 12,900.00 (Fajar Clinic RM 6,300.00 disputed, Gemilang Trading RM 6,600.00 do not chase)

By stage (invoices you are chasing):

| Stage | Invoices | Amount |
|---|---|---|
| Friendly (1 to 14 days) | 2 | RM 4,450.00 |
| Firm (15 to 44 days) | 2 | RM 7,950.00 |
| Final notice (45+ days) | 3 | RM 22,700.00 |

## Which customer gets which message

One message per customer, using the stage of their oldest overdue invoice.

| Customer | Contact | Message | Invoices in the message | Total |
|---|---|---|---|---|
| Bintang Hardware | Farid | FINAL NOTICE | INV-1041, INV-1058 | RM 11,550.00 |
| Cahaya Printing | Mei Chen | FINAL NOTICE | INV-1046, INV-1063 | RM 7,300.00 |
| Delima Catering | Siti | FIRM | INV-1052 | RM 4,600.00 |
| Evergreen Logistics | Raj | FINAL NOTICE | INV-1049 only (INV-1066 is not yet due and is not mentioned) | RM 10,000.00 |
| Intan Studio | Nadia | FRIENDLY | INV-1060 only (INV-1050 is paid) | RM 1,650.00 |

No message for Fajar Clinic, Gemilang Trading or Harmoni Cafe.

## Flags a human must handle

| Flag | Who | Detail |
|---|---|---|
| DISPUTED | Fajar Clinic | INV-1055, RM 6,300.00 |
| DO NOT CHASE | Gemilang Trading | INV-1044, balance RM 6,600.00 |
| UNMATCHED PAYMENT | Taman Jaya Enterprise | RM 2,000.00 received 20 Dec, matches no invoice |
| CREDIT NOTE | Bintang Hardware | CN-007, RM -500.00. Bintang's total may drop from RM 11,550.00 to RM 11,050.00 if the owner applies it |
| NOT YET DUE | Evergreen Logistics, Harmoni Cafe | INV-1066 (RM 3,900.00), INV-1068 (RM 1,850.00) |
| PARTIAL PAYMENT | Cahaya Printing, Evergreen Logistics, Gemilang Trading | Chase the balance only. Say thank you for the part already paid |

The reminders should end with: "Reply SEND to approve the messages, or tell me what to change."

These invoices are made up for practice. They are not real company data.
