# Remote access request form

[Arabic version](request-form.ar.md) · [Word version](../kit/request-form-en.docx) · Supports RA-⁠REQ-⁠01, RA-⁠REQ-⁠02

One form per session (or per series of identical sessions in the same week). The same fields are in the
**Requests** sheet of the Excel workbook, which also works out the risk and the approvers for you.

## 1. Request

| Field | Answer |
|---|---|
| Request ID | RA-[[YYYY]]-[[NNN]] |
| Sponsor (employee) | |
| Vendor company | |
| Named user(s) | |
| Purpose (plain words) | |
| Assets (tag / hostname) | |
| Target type | ☐ Historian / DMZ server ☐ HMI / SCADA server / EWS ☐ Controller (PLC, DCS, RTU) ☐ Safety system (SIS) |
| Type of work | ☐ View only ☐ Change (configuration, program, patch) ☐ Firmware or safety logic |
| Protocols / tools needed | |
| Window: start | [[date, time]] |
| Window: end (default limit 8 hours) | [[date, time]] |
| Change request number | |
| Files to transfer (names, direction) | |
| Emergency (break-glass)? | ☐ No ☐ Yes, phone approval by: ______ at ____ |

## 2. Checks by OT security

| Check | ✔ |
|---|:-:|
| Vendor active, contract not ended | ☐ |
| Each user has a named account, not expired, MFA enrolled | ☐ |
| Each user has signed the vendor rules | ☐ |
| Assets are in this vendor's scope | ☐ |
| Risk from the matrix: ☐ Low ☐ Medium ☐ High | |

## 3. Approvals

| Role | Needed for | Name | Signature | Date |
|---|---|---|---|---|
| Asset owner | All | | | |
| OT security | Medium, High | | | |
| Shift supervisor | Medium, High | | | |
| Plant manager | High | | | |

Live escort (High risk): name ______________________
