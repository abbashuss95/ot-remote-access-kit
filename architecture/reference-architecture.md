# Reference architecture for OT remote access

[Arabic version](reference-architecture.ar.md) · Supports RA-⁠ARC-⁠01 to RA-⁠ARC-⁠06, RA-⁠IAM-⁠02, RA-⁠IAM-⁠05, RA-⁠SES-⁠01, RA-⁠SES-⁠03, RA-⁠FILE-⁠01

The idea fits in one sentence: **every remote user goes through one door in the OT DMZ, proves who they are
twice, is recorded, and from there reaches only the systems they were approved for, only during their window.**

![Reference architecture](../docs/images/architecture.png)

## The same picture as a Mermaid diagram

```mermaid
flowchart TB
    subgraph EXT["Outside: internet or vendor network"]
        V["Vendor user<br/>named account + MFA"]
    end
    subgraph ENT["Enterprise IT (Level 4-5)"]
        EMP["Employee engineer"]
    end
    FW1{{"Firewall: IT / OT DMZ"}}
    subgraph DMZ["OT DMZ (Level 3.5)"]
        direction TB
        GW["Remote access gateway<br/>MFA · approval · time window · recording"]
        JH["Hardened jump host<br/>allowlisted tools only"]
        VAULT["Password vault<br/>injects passwords"]
        FT["File transfer point<br/>scan + log"]
        GW --> JH
        VAULT -.-> JH
        FT -.-> JH
    end
    FW2{{"Firewall: OT DMZ / OT<br/>approved host + port, only in the window"}}
    subgraph OT["OT network (Level 0-3)"]
        direction LR
        EWS["Engineering workstation / HMI"] --> PLC["Controllers: PLC, DCS, RTU"]
        SIS["Safety system (SIS)<br/>kept separate"]
    end
    SIEM[("SIEM / SOC<br/>logs and alerts")]
    V -->|encrypted| FW1
    EMP --> FW1
    FW1 --> GW
    JH --> FW2
    FW2 --> EWS
    DMZ -.->|logs| SIEM
```

## Each part and why it is there

| Part | What it does | Requirement |
|---|---|---|
| Remote access gateway | The single front door. Checks MFA, enforces the approved window, records the session, lets an escort watch and end it. | RA-⁠ARC-⁠01, RA-⁠REQ-⁠04, RA-⁠SES-⁠01, RA-⁠SES-⁠02 |
| MFA / identity provider | Second factor for every session. Ideally separate from the corporate domain so an IT compromise does not unlock OT. | RA-⁠IAM-⁠02 |
| Firewalls on both sides of the DMZ | Nothing passes from outside straight into OT. The inner firewall only opens the approved host and port, only during the session. | RA-⁠ARC-⁠01, RA-⁠ARC-⁠04 |
| Jump host | The only machine that talks to OT. Patched, allowlisted tools, no email or browsing, not dual-homed. | RA-⁠ARC-⁠03 |
| Password vault | Holds OT passwords and types them into the session, so vendors never learn them. | RA-⁠IAM-⁠05 |
| File transfer point | The only way files move in or out. Scans and logs every file. | RA-⁠FILE-⁠01 |
| Log collector and SIEM | Keeps the evidence and raises alerts: access outside a window, new paths, failed logins. | RA-⁠SES-⁠03 |

## Four ways to build it

Pick the one that fits your size and budget. All four can meet the kit's requirements; they differ in how
much is automatic.

| Option | What it is | Good for | Watch out for |
|---|---|---|---|
| A. OT secure remote access platform | A product built for OT remote access: approval workflow, time windows, recording, credential injection in one place. | Many sites and vendors, Level 1 and 2 facilities. | Cost; make sure the gateway sits in your DMZ and you control it, not only the vendor's cloud. |
| B. Privileged access management + jump host | An IT privileged access product in front of a hardened jump host in the OT DMZ. | Organizations that already run such a product in IT. | Keep OT accounts and vault separate from IT; approval windows may need a ticketing integration. |
| C. VPN to the DMZ + jump host, done carefully | VPN with MFA that lands only in the DMZ, a hardened jump host with session recording software, manual approvals in the Excel kit. | Small sites, a first step. | Manual steps get skipped: the monthly reconciliation (RA-⁠AUD-⁠01) matters most here. Never let the VPN land inside OT. |
| D. No inbound access: escorted screen sharing | A site engineer runs the session and shares a view; the vendor never gets a connection of their own. | Rare or very high-risk work, or while A to C is being built. | Slower, and the engineer must be able to follow what the vendor asks. |

## Patterns to remove

These are the paths that appear again and again in OT incidents and assessments. Search for them when you build
the inventory (RA-⁠GOV-⁠02).

| Found | Why it is dangerous | Replace with |
|---|---|---|
| Remote desktop tool (TeamViewer, AnyDesk, VNC) installed on an HMI or engineering workstation | A direct way in that bypasses the firewall, often with a weak or shared password | The gateway and jump host |
| Always-on vendor VPN that lands inside OT | Anyone with the vendor's credentials reaches the plant at any time | Access off by default, window-limited, landing in the DMZ |
| Cellular router or modem in a cabinet | Invisible to the firewall and to network monitoring | Remove, or route through the gateway with approval |
| Shared "vendor" account | No one knows who did what | Named accounts |
| Product with built-in cloud remote support turned on | The vendor's cloud becomes a path into your plant | Disabled unless approved (RA-⁠VEN-⁠04) |
| Connection that was "temporary" a year ago | Forgotten access is the easiest access | Expiry dates and the quarterly review |

## Design review checklist

Use this when a new remote access solution is designed or changed.

| # | Question | ✔ |
|---|---|:-:|
| 1 | Does every remote path end at the gateway in the OT DMZ? | ☐ |
| 2 | Is there any way to reach Levels 0 to 3 from outside without going through the jump host? | ☐ (must be No) |
| 3 | Is MFA enforced before the jump host, for vendors and employees? | ☐ |
| 4 | Is the identity used for OT remote access separate from the corporate domain? | ☐ |
| 5 | Is access off outside approved windows, and does it close by itself? | ☐ |
| 6 | Is every session recorded, with recordings protected from deletion? | ☐ |
| 7 | Can an escort watch live and end a session? | ☐ |
| 8 | Are OT passwords injected from a vault rather than given to users? | ☐ |
| 9 | Are files forced through a scanning transfer point? | ☐ |
| 10 | Do all components send logs to the SIEM, with the alerts from RA-⁠SES-⁠03? | ☐ |
| 11 | Can all remote access be cut in minutes (kill switch), and has it been tested? | ☐ |
