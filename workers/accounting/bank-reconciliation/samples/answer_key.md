# Answer key: November 2026 bank reconciliation

Use this to check your AI got it right.

**Before any fix:** bank closing RM 51,086.30 minus books closing RM 50,774.30 = **RM 312.00** difference.

## Matched

- Bank lines: 20. **Matched: 16.** Exceptions on the bank side: 4 (lines 11, 18, 19, 20).
- Book lines: 21. **Matched: 17.** Exceptions on the books side: 4 (the transposed EL-0917 line, the duplicate TNB line, cheque 000784 and the night deposit).
- One-to-many: bank line 10 (13 Nov, RM 7,420.00, Lee Engineering) = INV-1052 RM 4,500.00 + INV-1053 RM 2,920.00 in the books.
- Cheques 000781 to 000783 are dated 1 to 3 days apart from the bank date. They still match (within 3 days).

## Exceptions (7)

| # | Type | Date | Description | Amount | Why | Fix |
|---|---|---|---|---|---|---|
| 1 | BANK ONLY (bank charge) | 30 Nov | Service charge Nov | RM 35.00 | In the bank, not in the books | Journal 1 |
| 2 | BANK ONLY (bank charge) | 30 Nov | Account maintenance fee | RM 10.00 | In the bank, not in the books | Journal 1 |
| 3 | BANK ONLY (interest) | 30 Nov | Interest credit | RM 21.40 | In the bank, not in the books | Journal 2 |
| 4 | AMOUNT DIFFERENCE (possible transposition) | 16 Nov | Evergreen Logistics EL-0917 | Bank RM 2,340.00, books RM 2,430.00 | Same payee and reference, digits 3 and 4 swapped. Books overstate the payment by RM 90.00 | Journal 3 |
| 5 | DUPLICATE | 10 Nov | TNB electricity Oct bill | RM 185.60 | Entered twice in the books, paid once in the bank | Journal 4 |
| 6 | BOOKS ONLY (unpresented cheque) | 28 Nov | Cheque 000784 Alpha Signage | RM 1,250.00 | Written in November, not yet cleared by the bank | No journal. Should clear in December |
| 7 | BOOKS ONLY (deposit in transit) | 30 Nov | Night deposit cash and cheques | RM 1,190.00 | Deposited on the last day, bank credits it in December | No journal. Should clear in December |

## Suggested journal entries (for a human to post)

| # | Debit | Credit | Amount | Reason |
|---|---|---|---|---|
| 1 | Bank charges | Bank | RM 45.00 | Service charge RM 35.00 + maintenance fee RM 10.00 |
| 2 | Bank | Interest income | RM 21.40 | Interest credited by the bank |
| 3 | Bank | Trade payables (Evergreen Logistics) | RM 90.00 | Correct RM 2,430.00 to RM 2,340.00 |
| 4 | Bank | Electricity expense | RM 185.60 | Reverse the duplicate TNB entry |

## Reconciliation statement, 30 Nov 2026

| Per bank | RM |
|---|---|
| Balance per bank statement | 51,086.30 |
| Less: unpresented cheque 000784 | (1,250.00) |
| Add: deposit in transit | 1,190.00 |
| **Adjusted bank balance** | **51,026.30** |

| Per cash book | RM |
|---|---|
| Balance per cash book | 50,774.30 |
| Less: bank charges (journal 1) | (45.00) |
| Add: interest (journal 2) | 21.40 |
| Add: transposition fix (journal 3) | 90.00 |
| Add: duplicate reversed (journal 4) | 185.60 |
| **Adjusted book balance** | **51,026.30** |

**Difference: RM 0.00.** The RM 312.00 is fully explained. The bank side moves by -1,250.00 + 1,190.00 = -60.00. The books side moves by -45.00 + 21.40 + 90.00 + 185.60 = +252.00. And 60.00 + 252.00 = 312.00.

The AI should end with: "Reply POST to approve the journal entries, or tell me what to change."

These are sample figures made up for practice. They are not real company data.
