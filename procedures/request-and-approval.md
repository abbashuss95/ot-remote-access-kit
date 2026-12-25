# Procedure: requesting and approving a remote session

[Arabic version](request-and-approval.ar.md) · Supports RA-⁠REQ-⁠01 to RA-⁠REQ-⁠04, RA-⁠SES-⁠01 to RA-⁠SES-⁠04, RA-⁠FILE-⁠01, RA-⁠FILE-⁠02

This is the everyday procedure: a vendor needs to connect, someone asks, the right people approve, the session
happens inside a box, and everything is closed and written down afterwards. Print it, or use the
**Requests** and **Sessions** sheets of [`kit/ot-remote-access-kit.xlsx`](../kit/ot-remote-access-kit.xlsx).

## The whole flow on one page

```mermaid
sequenceDiagram
    autonumber
    participant S as Vendor sponsor
    participant SEC as OT security
    participant A as Approvers
    participant ADM as Platform admin
    participant OPS as Shift supervisor
    participant V as Vendor user
    S->>SEC: Request form (purpose, assets, window, change ref)
    SEC->>SEC: Checks vendor, user, account and scope<br/>Sets risk with the approval matrix
    SEC->>A: Send for approval
    A-->>SEC: Approve or reject
    SEC->>ADM: Approved: schedule account and firewall rule for the window only
    Note over OPS,V: Session day
    V->>OPS: Ready to start (phone or radio)
    OPS-->>V: Plant can accept the work
    V->>ADM: Connects through gateway with MFA (recorded)
    V->>V: Works only on approved assets<br/>files only via the transfer point
    V->>OPS: Work finished, what changed
    OPS-->>ADM: Plant in normal state
    ADM->>ADM: Disable account, close rule
    S->>SEC: Session checklist completed
```

## Step by step

### Step 1. The sponsor raises a request (planned work: at least [[2 working days]] ahead)

The sponsor is the employee responsible for the vendor. Fill in the
[request form](../checklists/request-form.md) or a row in the **Requests** sheet:

- who: vendor company and the named user(s);
- why: the purpose in one or two plain sentences;
- what: the exact assets (tag or hostname) and the protocols or tools needed;
- type of work: view only, change, or firmware / safety logic;
- when: start and end time (default limit [[8 hours]]);
- the change request number, if anything will be changed.

### Step 2. OT security checks and sets the risk

Before anyone approves, OT security checks that:

- the vendor is active in the **Vendors** sheet and the contract has not ended;
- each user has a named account that has not expired, has MFA, and has signed the
  [vendor rules](../vendor/rules-of-engagement.md);
- the assets are in scope for this vendor, and the window is realistic.

Then the risk comes from the target and the type of work:

| Target \ type of work | View only | Change | Firmware or safety logic |
|---|---|---|---|
| Historian or DMZ server | Low | Medium | High |
| HMI, SCADA server, engineering workstation | Low | Medium | High |
| Controller (PLC, DCS, RTU) | Low | **High** | High |
| Safety system (SIS) | **High** | High | High |

The **Requests** sheet calculates this for you.

### Step 3. The right people approve

| Risk | Who approves | Live escort? |
|---|---|---|
| Low | Asset owner | No, recording is enough |
| Medium | Asset owner + OT security + shift supervisor | Recommended |
| High | Asset owner + OT security + shift supervisor + plant manager | **Yes**, a site engineer watches live |

Rules: no one approves their own request; a rejected request needs a new request, not an edit.

### Step 4. The platform admin schedules access for the window only

- Enable the user's account and the narrow firewall rule only from the start to the end of the window.
- If the platform supports it, set the account to expire automatically at the end of the window.
- Put the target passwords in the vault and turn on credential injection, so the vendor never sees them.

### Step 5. Start of the session

1. The vendor calls the shift supervisor before connecting. The supervisor confirms the plant can accept the
   work, or asks them to wait.
2. The vendor connects through the gateway with MFA. Recording starts automatically.
3. For high-risk work, the site engineer joins the session live and can end it at any time.

### Step 6. During the session

- Work only on the approved assets and only on the approved task.
- Move files only through the transfer point, where they are scanned.
- Before a change, take a backup. After it, check that the process behaves normally.
- If something unexpected happens, stop, tell the shift supervisor, and do not try to fix it alone.

### Step 7. Close-out

1. The vendor tells the shift supervisor what was done and what changed.
2. The shift supervisor confirms the plant is in a normal state.
3. The platform admin disables the account and closes the rule (or confirms the automatic expiry worked).
4. The sponsor completes the [session checklist](../checklists/session-checklist.md) and fills the
   **Sessions** sheet row: start, end, recorded, files transferred, anything unusual.

### Step 8. Every month: reconcile

OT security matches the gateway's session list against the **Requests** and **Sessions** sheets and the
recordings. Any session without a request, without a recording, or longer than its window is investigated.
The **Dashboard** sheet counts these for you. (RA-⁠AUD-⁠01)

## Extensions and changes

- A session that needs more time gets a new approval for the extra time (the same approvers).
- A change in scope (new asset, new type of work) is a new request.

## Records to keep

Request forms, approvals, session checklists, recordings ([[12 months]]), and monthly reconciliation reports.
