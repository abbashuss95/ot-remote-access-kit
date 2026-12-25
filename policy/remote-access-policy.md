# OT Remote Access Policy (template)

> **How to use this template:** replace every `[[...]]` placeholder, delete what does not apply,
> and record any requirement you cannot meet as an exception (section 8). The `RA-...` codes link each
> statement to the [requirement catalogue](../mapping/requirements.md) and to NCA OTCC controls.
> [Arabic version](remote-access-policy.ar.md) · [Word version](../kit/remote-access-policy-en.docx)

| Field | Value |
|---|---|
| **Organization** | [[Organization name]] |
| **Policy owner** | [[Role, e.g. Head of OT Cybersecurity]] |
| **Approved by** | [[Name, role]] |
| **Version / date** | [[1.0]] / [[YYYY-MM-DD]] |
| **Next review** | [[YYYY-MM-DD]] (at least every 12 months) |
| **Classification** | [[Internal]] |

## 1. Purpose

Remote access lets vendors, contractors and our own engineers support industrial control systems without
travelling to site. It is also one of the most common ways attackers reach OT. This policy sets the
minimum rules so that remote access to [[Organization]]'s OT environment is **off by default, approved
per session, strongly authenticated, recorded, and closed when the work ends**.

## 2. Scope

This policy applies to:

- every connection into the OT environment (Purdue Levels 0 to 3 and the OT DMZ) from any network outside
  it, including the corporate network, the internet, vendor networks and cellular networks;
- every person who uses such a connection: vendors, contractors, system integrators and employees;
- every tool that provides it: remote access gateways, jump hosts, VPNs, remote desktop software,
  vendor remote support features, modems and cellular routers;
- vendor laptops and removable media brought on site and connected to OT.

Facilities: [[list sites, or "all sites operated by the Organization"]].

## 3. Definitions

| Term | Meaning in this policy |
|---|---|
| Remote access | Any interactive or file-transfer connection into OT from outside the OT environment. |
| Remote access gateway | The single approved entry point, located in the OT DMZ, that enforces MFA, approval and recording. |
| Jump host | A hardened, dedicated system in the OT DMZ from which approved targets are reached. |
| Session | One period of remote access under one approved request. |
| Asset owner | The person accountable for an OT system and the process it controls. |
| Vendor sponsor | The employee who requests and is responsible for a vendor's access. |
| Break-glass | Emergency access used when the normal approval cannot wait (section 7). |

## 4. Policy statements

### 4.1 Governance and scope

1. Remote access to OT is allowed only through the methods described in this policy. (RA-⁠GOV-⁠01)
2. OT cybersecurity keeps an inventory of every remote access path. Any path that is not in the inventory,
   such as an unapproved modem, cellular router or remote desktop tool, is removed or disabled. (RA-⁠GOV-⁠02)
3. Each vendor or use case is risk-assessed before remote access is granted, and the assessment is
   repeated when the scope changes. (RA-⁠GOV-⁠03)
4. Roles are assigned in an approved RACI. No one approves their own request. (RA-⁠GOV-⁠04)

### 4.2 Request and approval

5. Remote access is disabled by default and enabled only for an approved request that states the purpose,
   the exact assets, the time window and the change reference. (RA-⁠REQ-⁠01)
6. Approvals follow the approval matrix in the [request procedure](../procedures/request-and-approval.md):
   view-only work needs the asset owner; changes also need OT security and the operations shift supervisor;
   safety systems and firmware also need the plant manager. (RA-⁠REQ-⁠02)
7. The operations shift supervisor confirms before the session that the plant can accept the work, and is
   told when it ends. (RA-⁠REQ-⁠03)
8. Access is limited to the approved window, [[8 hours]] or less by default, and closes automatically.
   Extensions need a new approval. (RA-⁠REQ-⁠04)

### 4.3 Identity and authentication

9. Every user has a personal named account. Shared or generic accounts are not allowed. (RA-⁠IAM-⁠01)
10. Multi-factor authentication is required at the gateway for every session. (RA-⁠IAM-⁠02)
11. Vendor accounts end no later than the contract, are disabled when no longer needed, and are reviewed
    after incidents, role changes and architecture changes. (RA-⁠IAM-⁠03)
12. Users can reach only the assets and protocols approved for their work. View-only and engineering
    access are separate roles. (RA-⁠IAM-⁠04)
13. OT asset passwords are kept in a password vault and, where supported, injected into the session.
    Default passwords are changed. (RA-⁠IAM-⁠05)
14. Accounts lock after [[5]] failed logins and idle sessions lock or end after [[15]] minutes. (RA-⁠IAM-⁠06)

### 4.4 Architecture and network path

15. All remote access goes: remote user, gateway in the OT DMZ, jump host, approved target. No direct
    connection from outside reaches Levels 0 to 3. (RA-⁠ARC-⁠01)
16. No OT remote access or login service is exposed directly to the internet. (RA-⁠ARC-⁠02)
17. Jump hosts are dedicated, hardened and patched, run only approved applications, and have no email or
    web browsing. (RA-⁠ARC-⁠03)
18. Firewall rules for remote access are limited to the approved source, destination and port, and are
    active only during approved sessions. (RA-⁠ARC-⁠04)
19. Remote sessions are encrypted in line with the National Cryptographic Standard. (RA-⁠ARC-⁠05)
20. Vendor laptops and removable media connect to OT on site only after approval and scanning. (RA-⁠ARC-⁠06)

### 4.5 Session control and monitoring

21. Every session is recorded and recordings are kept for [[12 months]], protected from change. (RA-⁠SES-⁠01)
22. High-risk sessions are watched live by a site engineer who can end them at once. (RA-⁠SES-⁠02)
23. Gateway, jump host and firewall logs go to the central log system, with alerts for access outside a
    window, new remote paths and repeated failed logins. (RA-⁠SES-⁠03)
24. At the end of each session the account is disabled, the path is closed, changes are recorded and
    operations confirms normal state. (RA-⁠SES-⁠04)

### 4.6 Files, changes and data

25. Files are transferred only through the controlled transfer point, where they are scanned and logged.
    (RA-⁠FILE-⁠01)
26. Program, configuration and firmware changes made remotely follow change management, with a backup
    before and a check after. (RA-⁠FILE-⁠02)
27. Vendors do not take OT data out of the environment without approval. (RA-⁠FILE-⁠03)

### 4.7 Vendor management

28. Vendor contracts include the security terms listed in the [vendor rules](../vendor/rules-of-engagement.md).
    (RA-⁠VEN-⁠01)
29. Each vendor user acknowledges the vendor rules before first access. (RA-⁠VEN-⁠02)
30. Vendors with remote access are assessed before onboarding and reviewed at least every [[12 months]].
    (RA-⁠VEN-⁠03)
31. Built-in vendor remote support features, cloud connectors and modems are disabled unless approved and
    routed through the gateway. (RA-⁠VEN-⁠04)

### 4.8 Review and audit

32. Sessions are reconciled monthly against requests and recordings. (RA-⁠AUD-⁠01)
33. Vendor accounts are reviewed every quarter; accounts unused for [[90 days]] are disabled. (RA-⁠AUD-⁠02)
34. The remote access programme is reviewed every year with the kit's audit checklist. (RA-⁠AUD-⁠03)

## 5. Roles and responsibilities

| Role | Responsibilities |
|---|---|
| Policy owner | Maintains this policy, approves exceptions, reports to management. |
| Asset owner | Approves access to their systems, decides what the vendor may do. |
| OT cybersecurity | Runs the gateway and approvals process, reviews high-risk requests, monitors and audits. |
| Operations shift supervisor | Confirms plant readiness, is told when work starts and ends, can stop a session. |
| Platform administrator | Enables and disables accounts and rules, keeps the platform patched. |
| Vendor sponsor | Raises requests, makes sure the vendor follows the rules, escorts when needed. |
| Vendor user | Follows the vendor rules and works only within the approved scope. |

## 6. Approval matrix (summary)

| Type of work | Asset owner | OT security | Shift supervisor | Plant manager |
|---|:-:|:-:|:-:|:-:|
| View only (read data, troubleshoot without changes) | ✔ | | | |
| Change (configuration, program, patch) | ✔ | ✔ | ✔ | |
| Safety system (SIS) or firmware | ✔ | ✔ | ✔ | ✔ |
| Emergency (break-glass) | phone approval by [[on-call role]], paperwork within 24 hours | | | |

## 7. Emergency access

When a process upset or safety issue cannot wait for normal approval, the
[emergency access procedure](../procedures/emergency-access.md) applies. MFA and recording are never skipped.
(RA-⁠EMG-⁠01) OT cybersecurity can cut all remote access quickly during an incident, and this is tested
every year. (RA-⁠EMG-⁠02)

## 8. Exceptions

A requirement that cannot be met is recorded in the exception register with the reason, the risk, a
compensating measure, the approver and an end date of no more than [[12 months]]. Exceptions are reviewed
when they expire.

## 9. Compliance

Breaches of this policy are handled through [[disciplinary / contract]] processes. Unauthorized remote
access is treated as a cybersecurity incident.

## 10. References

- NCA Operational Technology Cybersecurity Controls (OTCC-1:2022), especially 2-⁠2-⁠1-⁠7, 2-⁠4-⁠1-⁠9, 2-⁠4-⁠1-⁠10,
  2-⁠11-⁠1-⁠6 and 4-1. Control mapping: [mapping/requirements.md](../mapping/requirements.md).
- IEC 62443-⁠3-⁠3 (system requirements, e.g. SR 1.13, SR 2.6, SR 5.2) and IEC 62443-⁠2-⁠4 (service provider
  requirements, remote access functional area).
- Saudi Aramco suppliers: also check SACS-210 in your own licensed copy. This kit does not reproduce it.

*Template from [ot-remote-access-kit](https://github.com/abbashuss95/ot-remote-access-kit), CC BY 4.0.
Unofficial: not affiliated with or endorsed by the NCA, IEC or Saudi Aramco.*
