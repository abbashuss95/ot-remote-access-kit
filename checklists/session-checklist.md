# Session checklist: before, during, after

[Arabic version](session-checklist.ar.md) · [Word version](../kit/session-checklist-en.docx) · Supports RA-⁠REQ-⁠03, RA-⁠SES-⁠01 to RA-⁠SES-⁠04, RA-⁠FILE-⁠01, RA-⁠FILE-⁠02

The sponsor (or site engineer) ticks this for every session and keeps it with the request form.

Request ID: ____________ Vendor user: ____________ Date: ____________

## Before the session

| # | Check | Who | ✔ |
|---|---|---|:-:|
| B1 | The request is approved by everyone the risk level needs | Sponsor | ☐ |
| B2 | The account and firewall rule are scheduled for this window only | Platform admin | ☐ |
| B3 | Target passwords are in the vault (vendor will not see them) | Platform admin | ☐ |
| B4 | A backup of the target exists from before the work (for changes) | Site engineer | ☐ |
| B5 | The vendor called the shift supervisor and the plant is ready | Shift supervisor | ☐ |
| B6 | For high risk: the escort is on the session and can end it | Site engineer | ☐ |

## During the session

| # | Check | Who | ✔ |
|---|---|---|:-:|
| D1 | Connected through the gateway with MFA (no other tool) | Escort / admin | ☐ |
| D2 | Recording is running | Escort / admin | ☐ |
| D3 | Work stays on the approved assets and task | Escort | ☐ |
| D4 | Files only through the transfer point, scanned clean | Escort | ☐ |
| D5 | Nothing unusual (unexpected alarms, other hosts, new tools) | Escort | ☐ |

## After the session

| # | Check | Who | ✔ |
|---|---|---|:-:|
| A1 | Vendor reported what changed; change record updated | Sponsor | ☐ |
| A2 | Shift supervisor confirmed the plant is in a normal state | Shift supervisor | ☐ |
| A3 | A new backup was taken if the program or configuration changed | Site engineer | ☐ |
| A4 | Account disabled and firewall rule closed (or automatic expiry checked) | Platform admin | ☐ |
| A5 | Recording saved and linked to the request ID | Platform admin | ☐ |
| A6 | Session row filled in the **Sessions** sheet | Sponsor | ☐ |

Anything unusual (write it here and tell OT security):

______________________________________________________________________

Sponsor signature: ____________ Shift supervisor signature: ____________
