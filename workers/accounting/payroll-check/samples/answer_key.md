# Answer key for the 10 sample employees (December 2026)

Use this to check your AI got it right.

| Employee | Expected | Why | Payroll net | Correct net |
|---|---|---|---|---|
| Aisha | OK | 4 OT hours = $112.50, all lines match | $3,611.25 | $3,611.25 |
| Bala | OK | 10 OT hours = $243.75, field staff so transport $150.00 is right | $3,396.37 | $3,396.37 |
| Chen | OK | No OT, no leave, no allowance | $4,680.00 | $4,680.00 |
| Dewi | OT PAY WRONG | 12 hours match the timesheet, but paid at 1.0x ($165.00). Rule is 1.5x = $247.50. Underpaid $82.50 gross | $2,857.50 | $2,931.75 |
| Emir | OT HOURS MISMATCH | Payroll has 8 OT hours ($255.00), timesheet has 6 ($191.25). Overpaid $63.75 gross | $4,207.50 | $4,150.12 |
| Farah | ALLOWANCE NOT ELIGIBLE | Office staff, but $150.00 transport allowance was paid | $2,943.00 | $2,808.00 |
| Gopal | UNPAID LEAVE NOT DEDUCTED | Timesheet shows 2 unpaid leave days. Deduction should be $280.00 (3,640 / 26 x 2), payroll shows 0 | $3,411.00 | $3,159.00 |
| Hui Min | OK | 5 OT hours = $168.75 | $4,363.87 | $4,363.87 |
| Ivan | OK | 1 unpaid leave day, $100.00 deducted correctly | $2,385.00 | $2,385.00 |
| Jun Wei | OK | Joined 10 Dec: 22 of 31 days, 3,000.00 x 22 / 31 = $2,129.03, pro-rated correctly | $1,916.13 | $1,916.13 |

## Corrected lines for the 4 flagged employees

| Employee | Gross (payroll) | Gross (correct) | Deductions (correct) | Net (correct) |
|---|---|---|---|---|
| Dewi | $3,175.00 | $3,257.50 | $325.75 | $2,931.75 |
| Emir | $4,675.00 | $4,611.25 | $461.13 | $4,150.12 |
| Farah | $3,270.00 | $3,120.00 | $312.00 | $2,808.00 |
| Gopal | $3,790.00 | $3,510.00 | $351.00 | $3,159.00 |

**Summary:** 10 employees checked. 6 OK, 4 flagged. Total net payroll in the draft: $33,771.62. Correct total net: $33,401.49. The draft is **$370.13 too high** (net), $411.25 too high (gross). Dewi is underpaid $74.25 net; Emir, Farah and Gopal are overpaid $57.38, $135.00 and $252.00.

This data is made up for practice. The contribution rate in `pay_rules.md` is a simplified practice rate, not an official rate. Always use the official rates for real payroll.
