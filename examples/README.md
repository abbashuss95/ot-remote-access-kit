# Example: a fictional water utility

[Arabic version](README.ar.md) · Workbook: [`example-water-utility.xlsx`](example-water-utility.xlsx)

Everything here is invented: the utility, the vendors, the people, the assets and the dates. The example is
deliberately imperfect, so you can see what the kit catches. Use it to learn the workbook, or to show management what
a monthly report looks like.

## The scenario

**Example Water Utility** is an OTCC **Level 2** facility: a treatment plant, five pumping stations (PS-01 to PS-05)
and a historian in the OT DMZ. It is 20 December 2026 (the **As-of date** on the Start sheet).

| Vendor | Supports | Status in the workbook |
|---|---|---|
| V01 Example PLC Integrator Co. | Pumping station PLCs | OK |
| V02 Example SCADA Vendor Ltd. | SCADA servers and HMIs | Review due (last assessed September 2025) |
| V03 Example Analyzer Services | Chlorine and turbidity analyzers | Contract ended on 30 November 2026 |
| V04 Example Historian Support | Historian in the DMZ | No security annex in the contract |

Six requests and six sessions happened in December, including one emergency at night.

## What a monthly reconciliation looks like

This is the kind of short report OT security would send after the monthly check (RA-⁠AUD-⁠01). Every number comes from
the workbook's **Dashboard**.

> **Remote access, December 2026**
>
> 6 sessions by 4 vendor users. 2 requests were high risk (PLC change, PLC firmware).
>
> **Fix now**
>
> 1. `v03.john` is still enabled 20 days after the analyzer contract ended, and connected on 16 December without
>    any request. Disable the account, review the recording, and ask the vendor why.
> 2. The SCADA patch session on 18 December (`RA-2026-043`) was not recorded: the recording service stopped after
>    the server reboot. Fix the service start-up and add a check to the session checklist.
> 3. After the emergency on 19 December (`RA-2026-045`), `v01.khalid` was left enabled. The asset owner approval for
>    that emergency is also still missing.
>
> **Fix this month**
>
> 4. `RA-2026-044` (PLC firmware) was approved without the plant manager and ran 40 minutes past its window.
> 5. `RA-2026-043` was approved for 10 hours, above the 8-hour limit.
> 6. Shared account `v02.support`, `v04.sara` without MFA, `v01.omar` without signed vendor rules, and dormant
>    `v01.maria` (last used in June).
> 7. Exception EX-02 (no password injection for PLC software) expired on 31 October 2026: renew or close it.
>
> **Programme status:** 60% compliant with the kit's 36 requirements. Weakest areas: vendor management (25%) and
> review and audit (33%).

## Sheet by sheet

<p align="center"><img src="../docs/images/excel-dashboard.png" width="100%" alt="Dashboard"></p>

<p align="center"><img src="../docs/images/excel-vendors.png" width="100%" alt="Vendors sheet"></p>

<p align="center"><img src="../docs/images/excel-accounts.png" width="100%" alt="Accounts sheet"></p>

<p align="center"><img src="../docs/images/excel-requests.png" width="100%" alt="Requests sheet"></p>

<p align="center"><img src="../docs/images/excel-sessions.png" width="100%" alt="Sessions sheet"></p>

<p align="center"><img src="../docs/images/excel-audit.png" width="100%" alt="Audit sheet"></p>

Some columns are hidden in these pictures so they stay readable; the workbook itself shows all of them.

## Try changing it

- On **Start**, change the level to 1: the **Audit** sheet's *Applies to my level?* column updates.
- In **Accounts**, set `v03.john` *Enabled now?* to `No`: the status turns green and the dashboard count drops.
- In **Requests**, type a name under *Plant manager* for `RA-2026-044`: the missing approval disappears.
