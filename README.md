<h1 align="center">ot-remote-access-kit</h1>

<p align="center">
  <b>Control vendor remote access to your OT systems: a ready policy, request form, session checklist, vendor rules,
  reference architecture and an Excel workbook that checks it all. Arabic and English, mapped to NCA OTCC.</b><br>
  Nothing to install · no coding · built for beginners and GRC teams
</p>

<p align="center">
  <a href="https://github.com/abbashuss95/ot-remote-access-kit/actions/workflows/check.yml"><img alt="check" src="https://github.com/abbashuss95/ot-remote-access-kit/actions/workflows/check.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="Content: CC BY 4.0" src="https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey"></a>
  <a href="LICENSE-CODE"><img alt="Scripts: MIT" src="https://img.shields.io/badge/scripts-MIT-green"></a>
  <img alt="OTCC-1:2022" src="https://img.shields.io/badge/NCA-OTCC--1%3A2022-006C35">
  <img alt="IEC 62443" src="https://img.shields.io/badge/IEC-62443-1F3A5F">
  <img alt="No install" src="https://img.shields.io/badge/install-none-brightgreen">
</p>

<p align="center"><a href="README.ar.md">العربية</a> · English</p>

---

## Try it in 2 minutes (no install, no coding)

**If you run the process (OT security, GRC):**

1. Download [`kit/ot-remote-access-kit.xlsx`](kit/ot-remote-access-kit.xlsx) (on that page, click the download icon).
   It opens in Excel, LibreOffice or Google Sheets.
2. On the **Start** sheet, type your organization and pick your OTCC facility level (1, 2 or 3).
3. Fill **Vendors** and **Accounts**. Each row checks itself: expired but still enabled, no MFA, shared account, dormant.
4. Log each request in **Requests**. The risk, the people who must approve, and whether someone must watch live are
   worked out for you.
5. Open **Dashboard** to see what needs fixing.

**If you need the documents:** open the Word templates in [`kit/`](kit/), replace the `[[...]]` placeholders, and
approve them. Printable PDFs of every page are in [`print/`](print/).

**If you just want to see a finished example:** open
[`examples/example-water-utility.xlsx`](examples/example-water-utility.xlsx), or read the
[example walkthrough](examples/README.md) right here on GitHub.

### See it

<p align="center">
  <img src="docs/images/excel-dashboard.png" width="100%" alt="Dashboard sheet: compliance by area and a list of things to fix, from the example water utility">
</p>
<p align="center"><i>Dashboard of the fictional example: 60% compliance, and 14 automatic checks that point at what to fix.</i></p>

<p align="center">
  <img src="docs/images/excel-requests.png" width="100%" alt="Requests sheet: each request gets a risk level, the approvers it needs and an automatic check">
</p>
<p align="center"><i>Requests sheet: type the target and the type of work, and the risk, approvers and checks fill in.</i></p>

> [!IMPORTANT]
> **Unofficial.** Not affiliated with or endorsed by the NCA, IEC or Saudi Aramco. OTCC control IDs are the
> NCA's; every requirement and title in this kit is written for it, not copied. The official Arabic OTCC document is
> binding. Using this kit helps you prepare; it is not an audit result or proof of compliance.

## What is this, in plain words?

Vendors and contractors need to reach PLCs, HMIs and SCADA servers to support them. Remote access saves a trip to
site, but it is also one of the most common ways attackers get into industrial networks: a forgotten VPN, a shared
password, a remote desktop tool left on an HMI, a cellular modem in a cabinet.

Saudi organizations that run OT have to control this under the NCA's **OTCC**, mainly controls **2-⁠2-⁠1-⁠7**
(restrict, assess, MFA, monitor), **2-⁠4-⁠1-⁠9 and 2-⁠4-⁠1-⁠10** (jump host in a DMZ, connect only when needed, MFA,
session recording), **2-⁠11-⁠1-⁠6** (monitor remote sessions) and **4-1** (third parties).

The question every site asks is *"what exactly do we have to put in place, and how do we run it every day?"*.
This kit is the answer, ready to adapt:

- the **rules** (a policy template and one-page vendor rules);
- the **process** (request, approval matrix, session checklist, emergency access, kill switch);
- the **design** (a reference architecture, four ways to build it, and patterns to remove);
- the **evidence** (a workbook that keeps the registers and checks them, and an audit checklist mapped to OTCC
  and IEC 62443).

## What's in the box

| You want to | Use | Arabic | Word / PDF |
|---|---|---|---|
| Set the rules | [Remote access policy](policy/remote-access-policy.md) | [عربي](policy/remote-access-policy.ar.md) | [EN](kit/remote-access-policy-en.docx) · [AR](kit/remote-access-policy-ar.docx) · [PDF](print/) |
| Run each session | [Request and approval procedure](procedures/request-and-approval.md) | [عربي](procedures/request-and-approval.ar.md) | [EN](kit/request-and-approval-procedure-en.docx) · [AR](kit/request-and-approval-procedure-ar.docx) |
| Ask for access | [Request form](checklists/request-form.md) | [عربي](checklists/request-form.ar.md) | [EN](kit/request-form-en.docx) · [AR](kit/request-form-ar.docx) |
| Check before, during, after | [Session checklist](checklists/session-checklist.md) | [عربي](checklists/session-checklist.ar.md) | [EN](kit/session-checklist-en.docx) · [AR](kit/session-checklist-ar.docx) |
| Brief the vendor | [Vendor rules (one page, to sign)](vendor/rules-of-engagement.md) | [عربي](vendor/rules-of-engagement.ar.md) | [EN](kit/vendor-rules-en.docx) · [AR](kit/vendor-rules-ar.docx) |
| Handle an emergency | [Break-glass and kill switch](procedures/emergency-access.md) | [عربي](procedures/emergency-access.ar.md) | [EN](kit/emergency-access-procedure-en.docx) · [AR](kit/emergency-access-procedure-ar.docx) |
| Design the solution | [Reference architecture](architecture/reference-architecture.md) | [عربي](architecture/reference-architecture.ar.md) | [EN](kit/reference-architecture-en.docx) · [AR](kit/reference-architecture-ar.docx) |
| Audit the programme | [Audit checklist](checklists/audit-checklist.md) | [عربي](checklists/audit-checklist.ar.md) | [EN](kit/audit-checklist-en.docx) · [AR](kit/audit-checklist-ar.docx) |
| Show OTCC coverage | [Requirements and mapping](mapping/requirements.md) | [عربي](mapping/requirements.ar.md) | [CSV](mapping/requirements.csv) |
| Keep the registers | [`ot-remote-access-kit.xlsx`](kit/ot-remote-access-kit.xlsx): Vendors, Accounts, Requests, Sessions, Audit, Exceptions, Dashboard | sheet headers in both | |

## How it works

Every document points to the same **36 requirements** (`RA-⁠GOV-⁠01` to `RA-⁠AUD-⁠03`), and each requirement is mapped to
OTCC controls and IEC 62443 references. So the policy, the checklists, the workbook and the audit all speak the same
language.

```mermaid
flowchart TB
    P["1 · Policy and vendor rules<br/>approved once"] --> O["2 · Onboard vendor<br/>contract terms, named accounts,<br/>MFA, rules signed"]
    O --> R["3 · Request<br/>purpose, assets, window"]
    R --> A{"4 · Risk from<br/>target + type of work"}
    A -->|Low| A1["Asset owner"]
    A -->|Medium| A2["+ OT security<br/>+ shift supervisor"]
    A -->|High| A3["+ plant manager<br/>+ live escort"]
    A1 --> S["5 · Session<br/>gateway, MFA, recorded,<br/>files via transfer point"]
    A2 --> S
    A3 --> S
    S --> C["6 · Close-out<br/>account off, plant normal,<br/>checklist done"]
    C --> M["7 · Monthly<br/>sessions vs requests<br/>vs recordings"]
    M --> Y["8 · Yearly audit<br/>36 requirements,<br/>compliance %"]
    Y -.->|"fix gaps, update"| P
```

### The architecture in one picture

One door in the OT DMZ, two factors, a recording, and only the approved target, only during the window.
[Full explanation, four ways to build it and patterns to remove](architecture/reference-architecture.md).

<p align="center"><img src="docs/images/architecture.png" width="70%" alt="Reference architecture: vendor, firewall, gateway and jump host in the OT DMZ, inner firewall, OT network, SIEM"></p>

### One session, step by step

<p align="center"><img src="docs/images/request-flow.png" width="100%" alt="Sequence of a remote session from request to close-out"></p>

The [procedure](procedures/request-and-approval.md) explains each step in plain words.

## Step by step: putting it in place in 30 days

| Week | Do this | Kit pages |
|---|---|---|
| 1 · Find | List every remote path, including modems, cellular routers and remote desktop tools. Fill **Vendors** and **Accounts**. Disable shared, expired and unknown accounts at once. | [Patterns to remove](architecture/reference-architecture.md#patterns-to-remove), workbook |
| 2 · Decide | Adapt and approve the policy, the approval matrix and the vendor rules. Send the vendor rules to every vendor user to sign. | [Policy](policy/remote-access-policy.md), [vendor rules](vendor/rules-of-engagement.md) |
| 3 · Build | Route all access through one gateway and jump host in the OT DMZ, with MFA and recording, off by default. Pick one of the [four options](architecture/reference-architecture.md#four-ways-to-build-it). | [Architecture](architecture/reference-architecture.md), [design review checklist](architecture/reference-architecture.md#design-review-checklist) |
| 4 · Run | Use the request form and session checklist for every session. At the end of the month, reconcile sessions against requests and recordings, and fill the **Audit** sheet for your baseline. | [Procedure](procedures/request-and-approval.md), [audit checklist](checklists/audit-checklist.md) |

Then keep going: monthly reconciliation, quarterly account review, yearly audit and kill-switch test.

## Example results (fictional data)

The kit ships with a filled workbook for a fictional Level 2 water utility with four vendors, seven accounts, six
requests and six sessions. It is deliberately imperfect, so you can see what the checks catch. Open
[`examples/example-water-utility.xlsx`](examples/example-water-utility.xlsx) or read the
[walkthrough](examples/README.md).

<!-- example-results:start -->
| Area | Requirements | Implemented | Partial | Not impl. | Not assessed | Compliance |
|---|---:|---:|---:|---:|---:|---:|
| Governance and scope | 4 | 2 | 2 | 0 | 0 | 75% |
| Request and approval | 4 | 2 | 2 | 0 | 0 | 75% |
| Identity and authentication | 6 | 2 | 3 | 1 | 0 | 58% |
| Architecture and network path | 6 | 4 | 2 | 0 | 0 | 83% |
| Session control and monitoring | 4 | 1 | 2 | 1 | 0 | 50% |
| Files, changes and data | 3 | 2 | 0 | 0 | 1 | 67% |
| Vendor management | 4 | 0 | 2 | 2 | 0 | 25% |
| Emergency access | 2 | 1 | 0 | 1 | 0 | 50% |
| Review and audit | 3 | 1 | 0 | 1 | 1 | 33% |
| **All** | **36** | **15** | **13** | **6** | **2** | **60%** |
<!-- example-results:end -->

What the automatic checks found in the example:

| Sheet | Finding | Why it matters |
|---|---|---|
| Accounts | `v03.john` is still enabled after the analyzer contract ended | Forgotten access is the easiest access |
| Accounts | `v02.support` is a shared account | No one can tell who did what |
| Accounts | `v04.sara` has no MFA, `v01.omar` never signed the vendor rules, `v01.maria` is dormant | Each one weakens a control the auditor will test |
| Requests | `RA-2026-044`, a PLC firmware upgrade, was approved without the plant manager | High-risk work needs dual approval |
| Requests | `RA-2026-043` asked for a 10-hour window | The policy limit is 8 hours |
| Sessions | A session by `v03.john` has no request at all | Found only by matching the gateway log with the register |
| Sessions | `RA-2026-043` was not recorded; `RA-2026-044` ran 40 minutes past its window; after `RA-2026-045` the account was left enabled | Exactly what the monthly reconciliation is for |

<p align="center">
  <img src="docs/images/excel-sessions.png" width="49%" alt="Sessions sheet with automatic checks">
  <img src="docs/images/excel-accounts.png" width="49%" alt="Accounts sheet with automatic status">
</p>
<p align="center">
  <img src="docs/images/excel-audit.png" width="80%" alt="Audit sheet: each requirement with OTCC controls and a status">
</p>

And the documents, as they print:

<p align="center">
  <img src="docs/images/doc-policy-en.png" width="32%" alt="Policy template, first page, English">
  <img src="docs/images/doc-policy-ar.png" width="32%" alt="قالب السياسة، الصفحة الأولى، بالعربي">
  <img src="docs/images/doc-vendor-rules-en.png" width="32%" alt="Vendor rules, one page">
</p>

## OTCC coverage at a glance

The kit's 36 requirements map to 46 OTCC controls. The most important ones for remote access:

| OTCC | In short (paraphrase) | Covered by |
|---|---|---|
| 2-⁠2-⁠1-⁠7 | Restrict, risk-assess, protect with MFA and monitor remote access | RA-⁠GOV-⁠03, RA-⁠REQ-⁠01, RA-⁠REQ-⁠02, RA-⁠IAM-⁠01, RA-⁠IAM-⁠02, RA-⁠IAM-⁠04, RA-⁠EMG-⁠01 |
| 2-⁠4-⁠1-⁠9 | Route corporate-to-OT access through a hardened jump host in a DMZ | RA-⁠ARC-⁠01, RA-⁠ARC-⁠03 |
| 2-⁠4-⁠1-⁠10 | Connect DMZ remote access only when needed, with MFA and session recording | RA-⁠REQ-⁠01, RA-⁠REQ-⁠04, RA-⁠IAM-⁠02, RA-⁠ARC-⁠04, RA-⁠SES-⁠01, RA-⁠SES-⁠04, RA-⁠EMG-⁠02 |
| 2-⁠4-⁠1-⁠7 | Do not expose remote access services on external-facing hosts | RA-⁠ARC-⁠02 |
| 2-⁠11-⁠1-⁠6 | Monitor all remote access sessions | RA-⁠SES-⁠02, RA-⁠SES-⁠03, RA-⁠AUD-⁠01 |
| 2-⁠2-⁠1-⁠11 | Revoke access as soon as it is no longer needed | RA-⁠REQ-⁠04, RA-⁠IAM-⁠03, RA-⁠SES-⁠04, RA-⁠AUD-⁠02 |
| 4-⁠1-⁠1-⁠1, 4-⁠1-⁠1-⁠2 | Security requirements in procurement and with third parties | RA-⁠VEN-⁠01, RA-⁠VEN-⁠02, RA-⁠VEN-⁠04, RA-⁠FILE-⁠03 |

Full two-way table, with facility levels and IEC 62443 references: [mapping/requirements.md](mapping/requirements.md).
The OTCC IDs, levels and paraphrased titles come from [otcc-mapping](https://github.com/abbashuss95/otcc-mapping).

## Frequently asked questions

**Do I need to buy a product?** No. The kit describes what any solution must do, and option C in the
[architecture](architecture/reference-architecture.md#four-ways-to-build-it) uses tools most sites already have. A
dedicated product automates more of it.

**Which requirements apply to my facility level?** In the **Audit** sheet, the column *Applies to my level?* says
*Yes* when at least one mapped OTCC control applies at the level you chose on **Start**, and *Recommended* otherwise.

**Can I change the 8 hours, 90 days and other numbers?** Yes. They are on the **Start** sheet and in `[[...]]` in the
policy. Choose values from your risk assessment and write down why.

**Does it work in Google Sheets?** Yes: upload the file to Google Drive and open it with Google Sheets. Drop-downs,
checks and the dashboard work there too.

**Excel shows "Protected View" or "Enable Editing".** That is normal for files from the internet. Click
**Enable Editing** to use the drop-downs.

**We supply Saudi Aramco. Does this cover SACS-210?** Not as such. This kit follows NCA OTCC and IEC 62443. Read
SACS-210 in your own licensed copy for any extra or different requirements; this kit does not reproduce it.

**Is the IEC 62443 mapping official?** No. It is this kit's reading of IEC 62443-⁠3-⁠3 (system requirements such as
SR 1.13 and SR 2.6) and 62443-⁠2-⁠4 (service provider functional areas). The NCA's own annex mapping is in
[otcc-mapping](https://github.com/abbashuss95/otcc-mapping). Check against your licensed copy of the standard.

## Repository layout

```text
kit/            Excel workbook (blank) and Word templates, English and Arabic
print/          the same pages as PDFs, ready to print
examples/       filled workbook for a fictional water utility, and its walkthrough
policy/ procedures/ checklists/ vendor/ architecture/   readable pages, English (.md) and Arabic (.ar.md)
mapping/        36 requirements mapped to OTCC and IEC 62443 (Markdown and CSV)
data/           requirements.yaml (single source) and the OTCC catalog
scripts/        build and check scripts (only needed to change the kit)
docs/images/    diagrams and pictures of the real outputs
```

## Changing the kit (maintainers)

Everyday users never need this. To change a requirement, edit `data/requirements.yaml` and rebuild:

```bash
pip install pyyaml openpyxl python-docx pillow pytest   # plus pandoc and LibreOffice
python3 scripts/build_docs.py            # mapping and audit checklist pages
python3 scripts/build_kit.py             # Excel workbooks
python3 scripts/recalc.py kit/ot-remote-access-kit.xlsx examples/example-water-utility.xlsx
python3 scripts/build_print.py           # Word templates and PDFs
python3 scripts/check.py && pytest -q    # the same checks CI runs
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the details, including how the diagrams and pictures are made.

## License and credits

- Content (policy, procedures, checklists, requirements, workbook): [CC BY 4.0](LICENSE). Attribution:
  "ot-remote-access-kit by Abbas Alhamed, CC BY 4.0".
- Scripts: [MIT](LICENSE-CODE).
- OTCC-1:2022 and its control identifiers are published by the National Cybersecurity Authority of Saudi Arabia.
  IEC 62443 identifiers belong to IEC/ISA. SACS-210 belongs to Saudi Aramco. None of their text is reproduced here.
