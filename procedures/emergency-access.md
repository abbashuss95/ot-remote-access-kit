# Procedure: emergency (break-glass) remote access

[Arabic version](emergency-access.ar.md) · Supports RA-⁠EMG-⁠01 and RA-⁠EMG-⁠02

Use this only when waiting for the normal approval would put people, the environment or production at real
risk, for example a process upset that only the vendor can diagnose. Inconvenience is not an emergency.

## What changes, and what never changes

| | Normal | Emergency |
|---|---|---|
| Approval | Written, per the approval matrix | By phone from the **[[on-call role, e.g. duty manager]]** |
| Paperwork | Before the session | Within **24 hours** after |
| MFA | Required | **Still required** |
| Recording | Required | **Still required** |
| Gateway and jump host | Required | **Still required** (no direct connections, no personal tools) |
| Live escort | High risk only | **Always** |

## Steps

```mermaid
flowchart TB
    A([Urgent problem]) --> B{Can it wait for<br/>normal approval?}
    B -->|Yes| N[Use the normal procedure]
    B -->|No| C[Call the on-call approver]
    C --> D{Approved by phone?}
    D -->|No| X([No remote access])
    D -->|Yes| E[Admin enables the account<br/>for 4 hours maximum]
    E --> F[Vendor connects with MFA<br/>recorded, escort watching]
    F --> G[Work done, account disabled]
    G --> H[Request form completed<br/>within 24 hours]
    H --> I[OT security reviews<br/>the recording]
```

1. The shift supervisor or asset owner calls the on-call approver and explains the problem and who needs access.
2. If approved, the on-call approver tells the platform admin, who enables the named account for the shortest
   possible time ([[4 hours]] maximum).
3. The vendor connects through the gateway with MFA. A site engineer watches the whole session live.
4. When the work is done, the account is disabled at once.
5. Within 24 hours the sponsor completes the request form and marks it **Emergency** in the **Requests** sheet.
6. OT security reviews the recording within [[5 working days]]. Repeated emergencies for the same issue are
   treated as a problem to fix, not a normal way of working.

## Kill switch: cutting all remote access during an incident

If remote access may be part of an attack, OT cybersecurity can cut it completely:

1. Disable all vendor accounts on the gateway (or the gateway itself).
2. Block the remote access rules on the OT DMZ firewall.
3. Tell operations and the incident response lead.
4. Check the inventory of remote paths for anything that bypasses the gateway (modems, cellular routers).

Write down who can do this, how long it takes, and test it at least once a year. Record the test in the
**Audit** sheet under RA-⁠EMG-⁠02. Your incident response plan should point to this section.
