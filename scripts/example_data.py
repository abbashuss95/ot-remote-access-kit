"""Fictional example: a Level 2 water utility. Every name, company, asset and number is invented.

It is deliberately imperfect, so the example shows what the checks catch.
"""
import datetime as dt

D = dt.datetime


def d(y, m, day):
    return dt.datetime(y, m, day)


ORG = "Example Water Utility (fictional)"
ASOF = d(2026, 12, 20)
LEVEL = 2

# Vendor ID, Company, Systems supported, Contract end, Security annex?, Last assessment, Sponsor
VENDORS = [
    ["V01", "Example PLC Integrator Co.", "PLCs at pumping stations PS-01 to PS-05", d(2027, 6, 30), "Yes", d(2026, 3, 10), "Eng. Huda"],
    ["V02", "Example SCADA Vendor Ltd.", "SCADA servers and HMIs", d(2027, 12, 31), "Yes", d(2025, 9, 1), "Eng. Yousef"],
    ["V03", "Example Analyzer Services", "Chlorine and turbidity analyzers", d(2026, 11, 30), "Yes", d(2026, 1, 15), "Eng. Yousef"],
    ["V04", "Example Historian Support", "Historian in the OT DMZ", d(2027, 3, 31), "No", d(2026, 5, 20), "Eng. Yousef"],
]

# Account, Person, Vendor ID, (company: calculated), Role, Allowed assets, MFA?, Rules signed, End date, Last used, Enabled now?
ACCOUNTS = [
    ["v01.khalid", "Khalid R.", "V01", None, "Engineering", "PS-03 PLC, PS-04 PLC, EWS-02", "Yes", d(2026, 2, 1), d(2027, 6, 30), d(2026, 12, 19), "No"],
    ["v01.maria", "Maria T.", "V01", None, "View only", "EWS-02", "Yes", d(2026, 2, 1), d(2027, 6, 30), d(2026, 6, 2), "No"],
    ["v01.omar", "Omar A.", "V01", None, "Engineering", "PS-01 PLC to PS-05 PLC", "Yes", None, d(2027, 6, 30), d(2026, 12, 17), "No"],
    ["v02.faisal", "Faisal M.", "V02", None, "Engineering", "SCADA-01, HMI-01 to HMI-04", "Yes", d(2025, 10, 12), d(2027, 12, 31), d(2026, 12, 18), "No"],
    ["v02.support", "Support team (shared)", "V02", None, "Engineering", "SCADA-01", "Yes", d(2025, 10, 12), d(2027, 12, 31), d(2026, 11, 3), "No"],
    ["v03.john", "John D.", "V03", None, "View only", "AN-01 to AN-06", "Yes", d(2025, 12, 1), d(2026, 11, 30), d(2026, 12, 16), "Yes"],
    ["v04.sara", "Sara K.", "V04", None, "View only", "HIST-01", "No", d(2026, 4, 5), d(2027, 3, 31), d(2026, 12, 1), "No"],
]

# Request ID, Raised, Sponsor, Vendor, Account, Purpose, Assets, Target type, Type of work, Start, End, Change ref,
# Emergency?, Asset owner, OT security, Shift supervisor, Plant manager, Status
REQUESTS = [
    ["RA-2026-041", d(2026, 12, 8), "Eng. Huda", "V01", "v01.khalid", "Update pump sequence logic at PS-03", "PS-03 PLC",
     "Controller (PLC, DCS, RTU)", "Change", D(2026, 12, 14, 8, 0), D(2026, 12, 14, 12, 0), "CR-2026-118", "No",
     "A. Saleh", "N. Fahad", "M. Qasim", "T. Hamad", "Done"],
    ["RA-2026-042", d(2026, 12, 10), "Eng. Yousef", "V02", "v02.faisal", "Check alarm display problem on HMI-02", "HMI-02",
     "HMI / SCADA server / EWS", "View only", D(2026, 12, 11, 9, 0), D(2026, 12, 11, 11, 0), None, "No",
     "B. Nasser", None, None, None, "Done"],
    ["RA-2026-043", d(2026, 12, 12), "Eng. Yousef", "V02", "v02.faisal", "Install SCADA server security patch", "SCADA-01",
     "HMI / SCADA server / EWS", "Change", D(2026, 12, 18, 7, 0), D(2026, 12, 18, 17, 0), "CR-2026-121", "No",
     "B. Nasser", "N. Fahad", "M. Qasim", None, "Done"],
    ["RA-2026-044", d(2026, 12, 15), "Eng. Huda", "V01", "v01.omar", "Firmware upgrade on PS-01 PLC", "PS-01 PLC",
     "Controller (PLC, DCS, RTU)", "Firmware or safety logic", D(2026, 12, 17, 8, 0), D(2026, 12, 17, 14, 0), "CR-2026-124", "No",
     "A. Saleh", "N. Fahad", "M. Qasim", None, "Done"],
    ["RA-2026-045", d(2026, 12, 19), "Eng. Huda", "V01", "v01.khalid", "Emergency: PS-04 pumps tripping, diagnose only", "PS-04 PLC",
     "Controller (PLC, DCS, RTU)", "View only", D(2026, 12, 19, 22, 30), D(2026, 12, 20, 1, 30), None, "Yes",
     None, None, "M. Qasim", None, "Done"],
    ["RA-2026-046", d(2026, 12, 20), "Eng. Yousef", "V04", "v04.sara", "Change historian report template", "HIST-01",
     "Historian / DMZ server", "Change", D(2026, 12, 23, 10, 0), D(2026, 12, 23, 12, 0), "CR-2026-127", "No",
     "B. Nasser", None, None, None, "Requested"],
]

# Request ID, Account, Start, End, MFA?, Recorded?, Escort, Files, Scanned clean?, Unusual, Disabled after?, Checklist?
SESSIONS = [
    ["RA-2026-041", "v01.khalid", D(2026, 12, 14, 8, 5), D(2026, 12, 14, 11, 40), "Yes", "Yes", "Eng. Huda",
     "PS03_logic_v14 (in)", "Yes", None, "Yes", "Yes"],
    ["RA-2026-042", "v02.faisal", D(2026, 12, 11, 9, 10), D(2026, 12, 11, 10, 20), "Yes", "Yes", None,
     None, "N/A", None, "Yes", "Yes"],
    ["RA-2026-043", "v02.faisal", D(2026, 12, 18, 7, 2), D(2026, 12, 18, 16, 45), "Yes", "No", "Eng. Yousef",
     "Security patch (in)", "Yes", "Recording service stopped after server reboot", "Yes", "Yes"],
    ["RA-2026-044", "v01.omar", D(2026, 12, 17, 8, 0), D(2026, 12, 17, 14, 40), "Yes", "Yes", "Eng. Huda",
     "Firmware 2.8 (in)", "Yes", None, "Yes", "No"],
    ["RA-2026-045", "v01.khalid", D(2026, 12, 19, 22, 41), D(2026, 12, 20, 1, 10), "Yes", "Yes", "M. Qasim",
     None, "N/A", None, "No", "Yes"],
    [None, "v03.john", D(2026, 12, 16, 13, 0), D(2026, 12, 16, 13, 25), "Yes", "Yes", None,
     None, "N/A", "Found in the gateway log, no request on file", "Yes", "No"],
]

I, P, N, NA = "Implemented", "Partial", "Not implemented", "Not applicable"
AUDIT = {
    "RA-GOV-01": {"status": I, "note": "Policy v1.2 approved 2026-04", "owner": "OT Security"},
    "RA-GOV-02": {"status": P, "note": "Inventory exists; two cellular routers at reservoirs not yet removed", "owner": "OT Security", "due": d(2027, 2, 28)},
    "RA-GOV-03": {"status": P, "note": "Risk assessment done for V01 and V02 only", "owner": "OT Security", "due": d(2027, 3, 31)},
    "RA-GOV-04": {"status": I, "note": "RACI in policy annex", "owner": "OT Security"},
    "RA-REQ-01": {"status": I, "note": "Request register in this workbook", "owner": "OT Security"},
    "RA-REQ-02": {"status": P, "note": "One high-risk request approved without the plant manager (RA-2026-044)", "owner": "OT Security", "due": d(2027, 1, 31)},
    "RA-REQ-03": {"status": I, "note": "Shift log entries", "owner": "Operations"},
    "RA-REQ-04": {"status": P, "note": "Gateway schedules accounts, but one 10-hour window was approved", "owner": "Platform admin"},
    "RA-IAM-01": {"status": P, "note": "Shared account v02.support still exists", "owner": "Platform admin", "due": d(2027, 1, 15)},
    "RA-IAM-02": {"status": P, "note": "MFA on gateway; v04.sara not enrolled", "owner": "Platform admin", "due": d(2027, 1, 15)},
    "RA-IAM-03": {"status": N, "note": "v03.john enabled after contract end", "owner": "Platform admin", "due": d(2026, 12, 31)},
    "RA-IAM-04": {"status": I, "note": "Roles View only / Engineering on gateway", "owner": "Platform admin"},
    "RA-IAM-05": {"status": P, "note": "Vault in place; PLC software cannot use injection (exception EX-02)", "owner": "OT Security"},
    "RA-IAM-06": {"status": I, "note": "Lockout 5 tries, idle 15 min", "owner": "Platform admin"},
    "RA-ARC-01": {"status": I, "note": "Architecture diagram rev C", "owner": "OT Security"},
    "RA-ARC-02": {"status": I, "note": "External scan 2026-11 clean", "owner": "IT Security"},
    "RA-ARC-03": {"status": P, "note": "Jump host patched; allowlisting not yet enforced", "owner": "OT Engineering", "due": d(2027, 3, 31)},
    "RA-ARC-04": {"status": I, "note": "Rules scheduled by the gateway", "owner": "Network team"},
    "RA-ARC-05": {"status": P, "note": "One legacy link on old TLS (exception EX-01)", "owner": "OT Engineering"},
    "RA-ARC-06": {"status": I, "note": "Scanning station at the main gate", "owner": "Site security"},
    "RA-SES-01": {"status": P, "note": "Recording gap on 2026-12-18 after reboot", "owner": "Platform admin", "due": d(2027, 1, 15)},
    "RA-SES-02": {"status": I, "note": "Escort named in session log", "owner": "OT Engineering"},
    "RA-SES-03": {"status": N, "note": "Gateway logs not yet sent to SIEM", "owner": "SOC", "due": d(2027, 4, 30)},
    "RA-SES-04": {"status": P, "note": "Emergency session left account enabled (RA-2026-045)", "owner": "Platform admin"},
    "RA-FILE-01": {"status": I, "note": "Transfer point with two scan engines", "owner": "OT Security"},
    "RA-FILE-02": {"status": I, "note": "CR numbers on all change sessions", "owner": "OT Engineering"},
    "RA-FILE-03": {"status": "Not assessed"},
    "RA-VEN-01": {"status": P, "note": "V04 contract has no security annex", "owner": "Procurement", "due": d(2027, 3, 31)},
    "RA-VEN-02": {"status": P, "note": "v01.omar has not signed", "owner": "Sponsors"},
    "RA-VEN-03": {"status": N, "note": "V02 review overdue", "owner": "OT Security", "due": d(2027, 2, 28)},
    "RA-VEN-04": {"status": N, "note": "Analyzer cloud connector still enabled", "owner": "OT Engineering", "due": d(2027, 2, 28)},
    "RA-EMG-01": {"status": I, "note": "Procedure approved; one emergency in December", "owner": "Operations"},
    "RA-EMG-02": {"status": N, "note": "Kill switch documented, never tested", "owner": "OT Security", "due": d(2027, 1, 31)},
    "RA-AUD-01": {"status": I, "note": "This workbook, monthly", "owner": "OT Security"},
    "RA-AUD-02": {"status": N, "note": "First quarterly review planned January 2027", "owner": "OT Security", "due": d(2027, 1, 31)},
    "RA-AUD-03": {"status": "Not assessed"},
}

EXCEPTIONS = [
    ["EX-01", "RA-ARC-05", "Analyzer gateway supports only an old TLS version", "Weaker encryption on one internal link",
     "Reachable only from the jump host; replacement in the 2027 budget", "OT Security Manager", d(2027, 6, 30)],
    ["EX-02", "RA-IAM-05", "PLC engineering software cannot use vault password injection", "Vendor could learn PLC project password",
     "Password changed after each session", "OT Security Manager", d(2026, 10, 31)],
]
