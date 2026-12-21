# Running an AI worker on autopilot: the honest list

Pasting a worker into Claude or ChatGPT works. But **you** are still the one collecting receipts, pasting them in and pressing go. That's a tool, not a worker.

A worker that runs by itself, with no one managing it, needs all of this:

| # | Piece | What it does | Example |
|---|---|---|---|
| 1 | **An inbox** | Where staff send claims and receipts | WhatsApp number, email address, a form |
| 2 | **File storage** | Keeps every receipt, named and findable | Google Drive, S3 |
| 3 | **Reading receipts** | Turns photos and PDFs into numbers | A vision model API |
| 4 | **The worker** | Runs the checks in `worker.md` | An LLM API with your policy loaded |
| 5 | **A scheduler** | Runs it every day without anyone pressing go | n8n, cron |
| 6 | **A results table** | Every claim, its flags and its history, so duplicates are caught across months | Baserow, Airtable, Google Sheets |
| 7 | **An approval button** | You tap approve on your phone; nothing is paid without it | WhatsApp, Slack, email |
| 8 | **A link to your accounts** | Approved claims go straight into your accounting software | Xero, AutoCount, SQL Account |
| 9 | **Messages back to staff** | "Please attach the hotel receipt" goes out automatically | WhatsApp, email |
| 10 | **Error handling** | When a file is blurry or an API is down, someone is told | Alerts, retries |
| 11 | **Upkeep** | Policy changes, new staff, new categories, API updates | Someone has to own it |

Pieces 1 to 4 you can try today with this repo. Pieces 5 to 11 are where most DIY projects stall.

## Or let us run it

[RUMI](https://www.rumigroup.co) sets up and runs the whole thing for you: all 11 pieces, connected to the tools you already use, with no one on your team managing it.
