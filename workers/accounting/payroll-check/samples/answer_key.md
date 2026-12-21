# Answer key for the 10 sample employees (December 2026)

Use this to check your AI got it right.

| Employee | Expected | Why | Payroll net | Correct net |
|---|---|---|---|---|
| Aisha | OK | 4 OT hours = RM 112.50, all lines match | RM 3,611.25 | RM 3,611.25 |
| Bala | OK | 10 OT hours = RM 243.75, field staff so transport RM 150.00 is right | RM 3,396.37 | RM 3,396.37 |
| Chen | OK | No OT, no leave, no allowance | RM 4,680.00 | RM 4,680.00 |
| Dewi | OT PAY WRONG | 12 hours match the timesheet, but paid at 1.0x (RM 165.00). Rule is 1.5x = RM 247.50. Underpaid RM 82.50 gross | RM 2,857.50 | RM 2,931.75 |
| Emir | OT HOURS MISMATCH | Payroll has 8 OT hours (RM 255.00), timesheet has 6 (RM 191.25). Overpaid RM 63.75 gross | RM 4,207.50 | RM 4,150.12 |
| Farah | ALLOWANCE NOT ELIGIBLE | Office staff, but RM 150.00 transport allowance was paid | RM 2,943.00 | RM 2,808.00 |
| Gopal | UNPAID LEAVE NOT DEDUCTED | Timesheet shows 2 unpaid leave days. Deduction should be RM 280.00 (3,640 / 26 x 2), payroll shows 0 | RM 3,411.00 | RM 3,159.00 |
| Hui Min | OK | 5 OT hours = RM 168.75 | RM 4,363.87 | RM 4,363.87 |
| Ivan | OK | 1 unpaid leave day, RM 100.00 deducted correctly | RM 2,385.00 | RM 2,385.00 |
| Jun Wei | OK | Joined 10 Dec: 22 of 31 days, 3,000.00 x 22 / 31 = RM 2,129.03, pro-rated correctly | RM 1,916.13 | RM 1,916.13 |

## Corrected lines for the 4 flagged employees

| Employee | Gross (payroll) | Gross (correct) | Deductions (correct) | Net (correct) |
|---|---|---|---|---|
| Dewi | RM 3,175.00 | RM 3,257.50 | RM 325.75 | RM 2,931.75 |
| Emir | RM 4,675.00 | RM 4,611.25 | RM 461.13 | RM 4,150.12 |
| Farah | RM 3,270.00 | RM 3,120.00 | RM 312.00 | RM 2,808.00 |
| Gopal | RM 3,790.00 | RM 3,510.00 | RM 351.00 | RM 3,159.00 |

**Summary:** 10 employees checked. 6 OK, 4 flagged. Total net payroll in the draft: RM 33,771.62. Correct total net: RM 33,401.49. The draft is **RM 370.13 too high** (net), RM 411.25 too high (gross). Dewi is underpaid RM 74.25 net; Emir, Farah and Gopal are overpaid RM 57.38, RM 135.00 and RM 252.00.

This data is made up for practice. The contribution rate in `pay_rules.md` is a simplified practice rate, not an official rate. Always use the official rates for real payroll.
