"""Build the Excel workbook: kit/ot-remote-access-kit.xlsx (blank) and
examples/example-water-utility.xlsx (filled with fictional data).

    python3 scripts/build_kit.py
"""
from __future__ import annotations

import datetime as dt

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

from kitdata import ROOT, levels_for, load_catalog, load_requirements, reverse_map, otcc_sort_key
import example_data as EX

NAVY = "1F3A5F"
INPUT = PatternFill("solid", fgColor="FFF7D6")     # yellow: you type here
CALC = PatternFill("solid", fgColor="EEF1F5")      # grey: calculated
HEAD = PatternFill("solid", fgColor=NAVY)
RED = PatternFill("solid", fgColor="F8D7DA")
AMBER = PatternFill("solid", fgColor="FFE8B3")
GREEN = PatternFill("solid", fgColor="D4EDDA")
WHITE_B = Font(bold=True, color="FFFFFF")
BOLD = Font(bold=True)
THIN = Side(style="thin", color="C9D1DB")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)

TARGETS = ["Historian / DMZ server", "HMI / SCADA server / EWS", "Controller (PLC, DCS, RTU)", "Safety system (SIS)"]
WORK = ["View only", "Change", "Firmware or safety logic"]
YESNO = ["Yes", "No"]
YESNONA = ["Yes", "No", "N/A"]
ROLES = ["View only", "Engineering"]
REQ_STATUS = ["Requested", "Approved", "Rejected", "Done", "Cancelled"]
AUDIT_STATUS = ["Implemented", "Partial", "Not implemented", "Not applicable", "Not assessed"]

ROWS = 200  # input rows prepared in each register


def header(ws, row: int, labels: list[tuple[str, str]], widths: list[int]):
    for i, ((en, ar), w) in enumerate(zip(labels, widths), start=1):
        c = ws.cell(row=row, column=i, value=f"{en}\n{ar}")
        c.fill, c.font, c.alignment, c.border = HEAD, WHITE_B, CENTER, BOX
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[row].height = 48
    ws.freeze_panes = ws.cell(row=row + 1, column=2)


def title(ws, en: str, ar: str, note_en: str, note_ar: str):
    ws["A1"] = en
    ws["A1"].font = Font(bold=True, size=14, color=NAVY)
    ws["A2"] = ar
    ws["A2"].font = Font(bold=True, size=13, color=NAVY)
    ws["A2"].alignment = Alignment(horizontal="left", readingOrder=2)
    ws["A3"].alignment = Alignment(horizontal="left")
    ws["A3"] = f"{note_en}   |   {note_ar}"
    ws["A3"].font = Font(italic=True, color="555555")


def style_rows(ws, first: int, last: int, ncols: int, calc_cols: set[int]):
    for r in range(first, last + 1):
        for c in range(1, ncols + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = BOX
            cell.alignment = WRAP
            cell.fill = CALC if c in calc_cols else INPUT


def dv_list(ws, items: list[str] | str, rng: str):
    formula = items if isinstance(items, str) else '"' + ",".join(items) + '"'
    dv = DataValidation(type="list", formula1=formula, allow_blank=True, showErrorMessage=True,
                        errorTitle="Pick from the list", error="Please choose a value from the drop-down list.")
    ws.add_data_validation(dv)
    dv.add(rng)


def date_cols(ws, cols: list[str], first: int, last: int, fmt="yyyy-mm-dd"):
    for col in cols:
        for r in range(first, last + 1):
            ws[f"{col}{r}"].number_format = fmt


def flag_rules(ws, rng: str, col: str, first: int):
    """Colour a status cell: green for OK, red for problems."""
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'${col}{first}="OK"'], fill=GREEN))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'AND(${col}{first}<>"",${col}{first}<>"OK")'], fill=RED))


# --------------------------------------------------------------------------- sheets

def sheet_start(wb, org: str, asof, level: int, example: bool):
    ws = wb.active
    ws.title = "Start"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 4
    ws.column_dimensions["B"].width = 54
    ws.column_dimensions["C"].width = 46
    ws.column_dimensions["D"].width = 58
    ws["B1"] = "OT Remote Access Kit"
    ws["B1"].font = Font(bold=True, size=18, color=NAVY)
    ws["B2"] = "حزمة الوصول عن بعد إلى بيئة OT"
    ws["B2"].font = Font(bold=True, size=16, color=NAVY)
    ws["B2"].alignment = Alignment(horizontal="left", readingOrder=2)
    ws["B3"] = ("EXAMPLE with fictional data. Do not use for a real site." if example else
                "Registers, approval matrix, session log and audit checklist for vendor remote access to OT.")
    ws["B3"].font = Font(italic=True, color="B00020" if example else "555555")

    ws["B5"], ws["C5"] = "Settings / الإعدادات", ""
    ws["B5"].font = Font(bold=True, size=12, color=NAVY)
    settings = [
        ("Organization / الجهة", org, None),
        ("As-of date / تاريخ القياس", asof, "yyyy-mm-dd"),
        ("OTCC facility level (1, 2 or 3) / مستوى المنشأة", level, None),
        ("Max window, hours / أقصى مدة للنافذة بالساعات", 8, None),
        ("Dormant after, days / الحساب خامل بعد (أيام)", 90, None),
        ("Vendor review every, days / مراجعة المورّد كل (أيام)", 365, None),
    ]
    for i, (label, value, fmt) in enumerate(settings, start=6):
        ws[f"B{i}"] = label
        ws[f"B{i}"].font = BOLD
        c = ws[f"C{i}"]
        c.value = value
        c.fill, c.border = INPUT, BOX
        if fmt:
            c.number_format = fmt
    dv_list(ws, ["1", "2", "3"], "C8")
    names = {"AsOf": "$C$7", "Level": "$C$8", "MaxHours": "$C$9", "DormantDays": "$C$10", "ReviewDays": "$C$11"}
    for n, ref in names.items():
        wb.defined_names[n] = DefinedName(n, attr_text=f"Start!{ref}")
    ws["D7"] = "Keep =TODAY() for live use. The example uses a fixed date so its results stay the same."
    ws["D7"].font = Font(italic=True, color="555555")
    ws["D7"].alignment = WRAP

    ws["B13"] = "How to use it, step by step"
    ws["D13"] = "طريقة الاستخدام خطوة بخطوة"
    ws["D13"].alignment = Alignment(horizontal="right", readingOrder=2)
    for c in ("B13", "D13"):
        ws[c].font = Font(bold=True, size=12, color=NAVY)
    steps = [
        ("1. Fill the settings above (yellow cells).", "1. عبّئ الإعدادات أعلاه (الخانات الصفراء)."),
        ("2. Vendors: one row per vendor company.", "2. ورقة Vendors: صف لكل شركة مورّدة."),
        ("3. Accounts: one row per named vendor user.", "3. ورقة Accounts: صف لكل مستخدم مسمّى من المورّد."),
        ("4. Requests: one row per session request. Risk and approvers fill in by themselves.",
         "4. ورقة Requests: صف لكل طلب جلسة، والخطر والمعتمِدون يُحسبون تلقائيًا."),
        ("5. Sessions: one row per session that actually happened (from the gateway log).",
         "5. ورقة Sessions: صف لكل جلسة حدثت فعلًا (من سجل البوابة)."),
        ("6. Audit: once a year, set a status for each requirement.", "6. ورقة Audit: مرة في السنة، اختر حالة لكل متطلب."),
        ("7. Dashboard: see compliance and the problems to fix.", "7. ورقة Dashboard: شاهد نسبة الالتزام والمشاكل المطلوب حلها."),
    ]
    for i, (en, ar) in enumerate(steps, start=14):
        ws[f"B{i}"] = en
        ws.merge_cells(f"B{i}:C{i}")
        ws[f"D{i}"] = ar
        ws[f"D{i}"].alignment = Alignment(horizontal="right", wrap_text=True, readingOrder=2)
        ws[f"B{i}"].alignment = WRAP
    ws["B22"] = "Colours / الألوان"
    ws["B22"].font = Font(bold=True, color=NAVY)
    legend = [(INPUT, "You type here / تكتب هنا"), (CALC, "Calculated, do not type / محسوب، لا تكتب"),
              (GREEN, "OK / سليم"), (RED, "Needs action / يحتاج إجراء")]
    for i, (fill, text) in enumerate(legend, start=23):
        ws[f"B{i}"].fill = fill
        ws[f"B{i}"].border = BOX
        ws[f"C{i}"] = text
    ws["B28"] = ("Unofficial. Not affiliated with the NCA. OTCC IDs from NCA OTCC-1:2022; requirement wording written "
                 "for this kit. github.com/abbashuss95/ot-remote-access-kit · CC BY 4.0")
    ws.merge_cells("B28:D28")
    ws["B28"].font = Font(italic=True, size=9, color="555555")
    ws["B28"].alignment = WRAP
    ws.row_dimensions[28].height = 30


def sheet_lists(wb):
    ws = wb.create_sheet("Lists")
    cols = {"A": ("Targets", TARGETS), "B": ("Work", WORK), "C": ("Audit status", AUDIT_STATUS)}
    for col, (name, items) in cols.items():
        ws[f"{col}1"] = name
        ws[f"{col}1"].font = BOLD
        for i, v in enumerate(items, start=2):
            ws[f"{col}{i}"] = v
        ws.column_dimensions[col].width = 30
    ws.sheet_state = "hidden"


def sheet_vendors(wb, rows):
    ws = wb.create_sheet("Vendors")
    title(ws, "Vendor register", "سجل المورّدين", "One row per vendor company", "صف لكل شركة")
    labels = [("Vendor ID", "رمز المورّد"), ("Company", "الشركة"), ("Systems supported", "الأنظمة التي يدعمها"),
              ("Contract end", "نهاية العقد"), ("Security annex?", "ملحق أمني؟"),
              ("Last assessment", "آخر تقييم"), ("Sponsor", "الراعي الداخلي"), ("Status", "الحالة")]
    header(ws, 5, labels, [11, 28, 30, 13, 14, 13, 20, 24])
    f, l = 6, 5 + ROWS
    style_rows(ws, f, l, 8, {8})
    dv_list(ws, YESNO, f"E{f}:E{l}")
    date_cols(ws, ["D", "F"], f, l)
    for r in range(f, l + 1):
        ws[f"H{r}"] = (f'=IF(A{r}="","",IF(AND(D{r}<>"",D{r}<AsOf),"Contract ended",IF(E{r}<>"Yes","No security annex",'
                       f'IF(F{r}="","Not assessed",IF(AsOf-F{r}>ReviewDays,"Review due","OK")))))')
    flag_rules(ws, f"H{f}:H{l}", "H", f)
    for i, row in enumerate(rows, start=f):
        for j, v in enumerate(row, start=1):
            ws.cell(row=i, column=j, value=v)


def sheet_accounts(wb, rows):
    ws = wb.create_sheet("Accounts")
    title(ws, "Remote access accounts", "حسابات الوصول عن بعد", "One row per named person. No shared accounts.",
          "صف لكل شخص. بدون حسابات مشتركة.")
    labels = [("Account", "الحساب"), ("Person", "الشخص"), ("Vendor ID", "رمز المورّد"), ("Vendor company", "الشركة"),
              ("Role", "الدور"), ("Allowed assets", "الأصول المسموحة"), ("MFA enrolled?", "مسجّل في MFA؟"),
              ("Rules signed on", "توقيع القواعد"), ("Account ends", "انتهاء الحساب"),
              ("Last used", "آخر استخدام"), ("Enabled now?", "مفعّل الآن؟"), ("Status", "الحالة")]
    header(ws, 5, labels, [16, 20, 11, 24, 13, 28, 14, 14, 14, 13, 13, 24])
    f, l = 6, 5 + ROWS
    style_rows(ws, f, l, 12, {4, 12})
    dv_list(ws, ROLES, f"E{f}:E{l}")
    dv_list(ws, YESNO, f"G{f}:G{l}")
    dv_list(ws, YESNO, f"K{f}:K{l}")
    date_cols(ws, ["H", "I", "J"], f, l)
    for r in range(f, l + 1):
        ws[f"D{r}"] = f'=IF(C{r}="","",IFERROR(VLOOKUP(C{r},Vendors!$A$6:$B${5 + ROWS},2,FALSE),"Unknown vendor"))'
        ws[f"L{r}"] = (f'=IF(A{r}="","",IF(OR(ISNUMBER(SEARCH("shared",B{r})),ISNUMBER(SEARCH("shared",A{r}))),"Shared account",'
                       f'IF(AND(K{r}="Yes",I{r}<>"",I{r}<AsOf),"Expired but enabled",IF(I{r}="","No end date",'
                       f'IF(G{r}<>"Yes","No MFA",IF(H{r}="","Rules not signed",'
                       f'IF(AND(I{r}>=AsOf,OR(J{r}="",AsOf-J{r}>DormantDays)),"Dormant","OK")))))))')
    flag_rules(ws, f"L{f}:L{l}", "L", f)
    for i, row in enumerate(rows, start=f):
        for j, v in enumerate(row, start=1):
            if j == 4:
                continue  # calculated
            ws.cell(row=i, column=j, value=v)


def sheet_requests(wb, rows):
    ws = wb.create_sheet("Requests")
    title(ws, "Request register and approval matrix", "سجل الطلبات ومصفوفة الموافقات",
          "Risk, approvers and checks are calculated", "الخطر والمعتمِدون والفحص تُحسب تلقائيًا")
    labels = [("Request ID", "رقم الطلب"), ("Raised on", "تاريخ الطلب"), ("Sponsor", "الراعي"), ("Vendor ID", "رمز المورّد"),
              ("Account(s)", "الحساب"), ("Purpose", "الغرض"), ("Assets", "الأصول"), ("Target type", "نوع الهدف"),
              ("Type of work", "نوع العمل"), ("Window start", "بداية النافذة"), ("Window end", "نهاية النافذة"),
              ("Change ref", "رقم التغيير"), ("Emergency?", "طارئ؟"),
              ("Hours", "الساعات"), ("Risk", "الخطر"), ("Approvers needed", "المعتمِدون المطلوبون"), ("Live escort?", "مرافقة مباشرة؟"),
              ("Asset owner", "مالك الأصل"), ("OT security", "أمن OT"), ("Shift supervisor", "مشرف الوردية"),
              ("Plant manager", "مدير المصنع"), ("Status", "الحالة"), ("Check", "الفحص")]
    widths = [13, 12, 16, 10, 16, 30, 22, 22, 18, 16, 16, 12, 12, 8, 9, 34, 11, 14, 14, 14, 14, 12, 30]
    header(ws, 5, labels, widths)
    f, l = 6, 5 + ROWS
    calc = {14, 15, 16, 17, 23}
    style_rows(ws, f, l, 23, calc)
    dv_list(ws, f"Lists!$A$2:$A${1 + len(TARGETS)}", f"H{f}:H{l}")
    dv_list(ws, f"Lists!$B$2:$B${1 + len(WORK)}", f"I{f}:I{l}")
    dv_list(ws, YESNO, f"M{f}:M{l}")
    dv_list(ws, REQ_STATUS, f"V{f}:V{l}")
    date_cols(ws, ["B"], f, l)
    date_cols(ws, ["J", "K"], f, l, "yyyy-mm-dd hh:mm")
    for r in range(f, l + 1):
        ws[f"N{r}"] = f'=IF(OR(J{r}="",K{r}=""),"",ROUND((K{r}-J{r})*24,1))'
        ws[f"N{r}"].number_format = "0.0"
        ws[f"O{r}"] = (f'=IF(OR(H{r}="",I{r}=""),"",IF(OR(H{r}="Safety system (SIS)",I{r}="Firmware or safety logic"),"High",'
                       f'IF(I{r}="Change",IF(H{r}="Controller (PLC, DCS, RTU)","High","Medium"),"Low")))')
        ws[f"P{r}"] = (f'=IF(O{r}="","",IF(O{r}="Low","Asset owner",IF(O{r}="Medium","Asset owner + OT security + Shift supervisor",'
                       f'"Asset owner + OT security + Shift supervisor + Plant manager")))')
        ws[f"Q{r}"] = f'=IF(O{r}="","",IF(OR(O{r}="High",M{r}="Yes"),"Yes","No"))'
        missing = (f'IF(R{r}="","asset owner ","")&IF(AND(O{r}<>"Low",S{r}=""),"OT security ","")&'
                   f'IF(AND(O{r}<>"Low",T{r}=""),"shift supervisor ","")&IF(AND(O{r}="High",U{r}=""),"plant manager ","")')
        problems = (f'IF(AND(N{r}<>"",N{r}>MaxHours),"Window over "&MaxHours&" h; ","")&'
                    f'IF(AND(M{r}<>"Yes",V{r}<>"Rejected",V{r}<>"Cancelled",V{r}<>"Requested",{missing}<>""),"Missing approval: "&TRIM({missing})&"; ","")&'
                    f'IF(AND(M{r}="Yes",{missing}<>""),"Emergency: complete approvals within 24 h; ","")&'
                    f'IF(AND(L{r}="",I{r}<>"View only",I{r}<>""),"No change ref; ","")')
        ws[f"W{r}"] = f'=IF(A{r}="","",IF({problems}="","OK",LEFT({problems},LEN({problems})-2)))'
    for col in ("O",):
        ws.conditional_formatting.add(f"{col}{f}:{col}{l}", FormulaRule(formula=[f'${col}{f}="High"'], fill=RED))
        ws.conditional_formatting.add(f"{col}{f}:{col}{l}", FormulaRule(formula=[f'${col}{f}="Medium"'], fill=AMBER))
        ws.conditional_formatting.add(f"{col}{f}:{col}{l}", FormulaRule(formula=[f'${col}{f}="Low"'], fill=GREEN))
    flag_rules(ws, f"W{f}:W{l}", "W", f)
    input_cols = [c for c in range(1, 24) if c not in calc]
    for i, row in enumerate(rows, start=f):
        for col, v in zip(input_cols, row):
            ws.cell(row=i, column=col, value=v)


def sheet_sessions(wb, rows):
    ws = wb.create_sheet("Sessions")
    title(ws, "Session log", "سجل الجلسات", "One row per session that happened (from the gateway)",
          "صف لكل جلسة حدثت فعلًا (من البوابة)")
    labels = [("Request ID", "رقم الطلب"), ("Account", "الحساب"), ("Actual start", "البداية الفعلية"),
              ("Actual end", "النهاية الفعلية"), ("MFA used?", "MFA؟"), ("Recorded?", "مسجلة؟"),
              ("Escort", "المرافق"), ("Files transferred", "الملفات المنقولة"), ("Files clean?", "ملفات سليمة؟"),
              ("Anything unusual", "أي شيء غير طبيعي"), ("Disabled after?", "عُطّل بعدها؟"),
              ("Checklist done?", "القائمة؟"), ("Hours", "الساعات"), ("Check", "الفحص")]
    header(ws, 5, labels, [13, 16, 16, 16, 11, 12, 14, 24, 12, 28, 13, 13, 8, 40])
    f, l = 6, 5 + ROWS
    style_rows(ws, f, l, 14, {13, 14})
    for col in ("E", "F", "K", "L"):
        dv_list(ws, YESNO, f"{col}{f}:{col}{l}")
    dv_list(ws, YESNONA, f"I{f}:I{l}")
    date_cols(ws, ["C", "D"], f, l, "yyyy-mm-dd hh:mm")
    rq = f"Requests!$A$6:$A${5 + ROWS}"
    for r in range(f, l + 1):
        ws[f"M{r}"] = f'=IF(OR(C{r}="",D{r}=""),"",ROUND((D{r}-C{r})*24,1))'
        ws[f"M{r}"].number_format = "0.0"
        ws_start = f"INDEX(Requests!$J$6:$J${5 + ROWS},MATCH(A{r},{rq},0))"
        ws_end = f"INDEX(Requests!$K$6:$K${5 + ROWS},MATCH(A{r},{rq},0))"
        has_req = f'AND(A{r}<>"",COUNTIF({rq},A{r})>0)'
        problems = (f'IF(NOT({has_req}),"No approved request; ","")&'
                    f'IF(AND({has_req},C{r}<>"",D{r}<>""),IF(OR(C{r}<{ws_start},D{r}>{ws_end}),"Outside window; ",""),"")&'
                    f'IF(E{r}<>"Yes","No MFA; ","")&IF(F{r}<>"Yes","Not recorded; ","")&'
                    f'IF(I{r}="No","File not clean; ","")&IF(K{r}<>"Yes","Account left enabled; ","")&'
                    f'IF(L{r}<>"Yes","Checklist missing; ","")')
        ws[f"N{r}"] = f'=IF(AND(A{r}="",B{r}=""),"",IF({problems}="","OK",LEFT({problems},LEN({problems})-2)))'
    flag_rules(ws, f"N{f}:N{l}", "N", f)
    for i, row in enumerate(rows, start=f):
        for j, v in enumerate(row, start=1):
            ws.cell(row=i, column=j, value=v)


def sheet_audit(wb, areas, reqs, catalog, statuses: dict):
    ws = wb.create_sheet("Audit")
    title(ws, "Audit checklist", "قائمة التدقيق", "Choose a status for each requirement", "اختر حالة لكل متطلب")
    labels = [("ID", "الرمز"), ("Area", "المجال"), ("Requirement", "المتطلب"), ("Requirement (Arabic)", "المتطلب بالعربي"),
              ("Evidence to show", "الدليل المطلوب"), ("OTCC", "ضوابط OTCC"), ("OTCC levels", "المستويات"),
              ("Applies to my level?", "ينطبق عليّ؟"), ("IEC 62443", "مراجع IEC"), ("Status", "الحالة"),
              ("Score", "النقاط"), ("Where is the evidence / notes", "مكان الدليل / ملاحظات"), ("Owner", "المسؤول"),
              ("Target date", "التاريخ المستهدف")]
    header(ws, 5, labels, [11, 18, 48, 48, 30, 16, 10, 11, 20, 16, 7, 32, 14, 12])
    f = 6
    l = f + len(reqs) - 1
    style_rows(ws, f, l, 14, {1, 2, 3, 4, 5, 6, 7, 8, 9, 11})
    dv_list(ws, f"Lists!$C$2:$C${1 + len(AUDIT_STATUS)}", f"J{f}:J{l}")
    date_cols(ws, ["N"], f, l)
    for i, r in enumerate(reqs, start=f):
        lv = levels_for(r, catalog)
        ws.cell(row=i, column=1, value=r["id"])
        ws.cell(row=i, column=2, value=areas[r["area"]]["en"])
        ws.cell(row=i, column=3, value=f'{r["title_en"]}: {" ".join(r["text_en"].split())}')
        c = ws.cell(row=i, column=4, value=f'{r["title_ar"]}: {" ".join(r["text_ar"].split())}')
        c.alignment = Alignment(wrap_text=True, vertical="top", horizontal="right", readingOrder=2)
        ws.cell(row=i, column=5, value=" ".join(r["evidence_en"].split()))
        ws.cell(row=i, column=6, value=", ".join(r["otcc"]))
        ws.cell(row=i, column=7, value=";".join(f"L{x}" for x in lv))
        ws.cell(row=i, column=8, value=f'=IF(ISNUMBER(SEARCH("L"&Level,G{i})),"Yes","Recommended")')
        ws.cell(row=i, column=9, value="; ".join(r["iec"]))
        st = statuses.get(r["id"], {})
        ws.cell(row=i, column=10, value=st.get("status", "Not assessed"))
        ws.cell(row=i, column=11, value=f'=IF(J{i}="Implemented",1,IF(J{i}="Partial",0.5,IF(J{i}="Not applicable","",0)))')
        ws.cell(row=i, column=12, value=st.get("note"))
        ws.cell(row=i, column=13, value=st.get("owner"))
        ws.cell(row=i, column=14, value=st.get("due"))
        ws.row_dimensions[i].height = 80
    rng = f"J{f}:J{l}"
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'$J{f}="Implemented"'], fill=GREEN))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'$J{f}="Partial"'], fill=AMBER))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'$J{f}="Not implemented"'], fill=RED))
    return f, l


def sheet_exceptions(wb, rows):
    ws = wb.create_sheet("Exceptions")
    title(ws, "Exception register", "سجل الاستثناءات", "Requirements you cannot meet yet (RA-GOV-03)",
          "متطلبات لا تستطيع تطبيقها حاليًا (RA-GOV-03)")
    labels = [("Exception ID", "رقم الاستثناء"), ("Requirement ID", "رمز المتطلب"), ("Reason", "السبب"), ("Risk", "الخطر"),
              ("Compensating measure", "الإجراء البديل"), ("Approved by", "اعتمده"), ("End date", "تاريخ الانتهاء"),
              ("Status", "الحالة")]
    header(ws, 5, labels, [13, 14, 36, 28, 36, 18, 12, 14])
    f, l = 6, 5 + 50
    style_rows(ws, f, l, 8, {8})
    date_cols(ws, ["G"], f, l)
    for r in range(f, l + 1):
        ws[f"H{r}"] = f'=IF(A{r}="","",IF(G{r}="","No end date",IF(G{r}<AsOf,"Expired","OK")))'
    flag_rules(ws, f"H{f}:H{l}", "H", f)
    for i, row in enumerate(rows, start=f):
        for j, v in enumerate(row, start=1):
            ws.cell(row=i, column=j, value=v)


def sheet_dashboard(wb, areas, audit_first, audit_last):
    ws = wb.create_sheet("Dashboard", 1)
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 34
    for col in "CDEFGHI":
        ws.column_dimensions[col].width = 13
    ws["B1"] = "Dashboard / لوحة النتائج"
    ws["B1"].font = Font(bold=True, size=16, color=NAVY)
    ws["B2"] = '="Organization: "&Start!C6&"   ·   As of "&TEXT(AsOf,"yyyy-mm-dd")&"   ·   OTCC level "&Level'
    ws["B2"].font = Font(color="555555")

    a = f"Audit!$B${audit_first}:$B${audit_last}"
    s = f"Audit!$J${audit_first}:$J${audit_last}"
    ws["B4"] = "Audit compliance / نسبة الالتزام"
    ws["B4"].font = Font(bold=True, size=12, color=NAVY)
    ws["B5"] = "Overall / الإجمالي"
    ws["B5"].font = BOLD
    ws["C5"] = (f'=IFERROR((COUNTIF({s},"Implemented")+0.5*COUNTIF({s},"Partial"))/'
                f'(COUNTA({s})-COUNTIF({s},"Not applicable")),0)')
    ws["C5"].number_format = "0%"
    ws["C5"].font = Font(bold=True, size=16, color=NAVY)

    hdr = ["Area", "Total", "Implemented", "Partial", "Not impl.", "N/A", "Not assessed", "Compliance"]
    for j, h in enumerate(hdr, start=2):
        c = ws.cell(row=7, column=j, value=h)
        c.fill, c.font, c.alignment, c.border = HEAD, WHITE_B, CENTER, BOX
    ws.column_dimensions["B"].width = 44
    ws.column_dimensions["J"].width = 30
    c = ws.cell(row=7, column=10, value="المجال")
    c.fill, c.font, c.alignment, c.border = HEAD, WHITE_B, CENTER, BOX
    r = 8
    for akey, aname in areas.items():
        ws.cell(row=r, column=2, value=aname["en"])
        ar_cell = ws.cell(row=r, column=10, value=aname["ar"])
        ar_cell.border, ar_cell.alignment = BOX, Alignment(horizontal="right", readingOrder=2)
        name = aname["en"]
        ws.cell(row=r, column=3, value=f'=COUNTIF({a},"{name}")')
        for j, stv in zip(range(4, 9), ["Implemented", "Partial", "Not implemented", "Not applicable", "Not assessed"]):
            ws.cell(row=r, column=j, value=f'=COUNTIFS({a},"{name}",{s},"{stv}")')
        ws.cell(row=r, column=9, value=f"=IFERROR((D{r}+0.5*E{r})/(C{r}-G{r}),0)").number_format = "0%"
        for j in range(2, 10):
            ws.cell(row=r, column=j).border = BOX
        r += 1
    last_area = r - 1
    ws.cell(row=r, column=2, value="All / الكل").font = BOLD
    for j in range(3, 9):
        col = get_column_letter(j)
        ws.cell(row=r, column=j, value=f"=SUM({col}8:{col}{last_area})").font = BOLD
    ws.cell(row=r, column=9, value=f"=IFERROR((D{r}+0.5*E{r})/(C{r}-G{r}),0)").number_format = "0%"
    for j in range(2, 10):
        ws.cell(row=r, column=j).border = BOX
    total_row = r
    ws.conditional_formatting.add(f"I8:I{total_row}", FormulaRule(formula=["I8>=0.8"], fill=GREEN))
    ws.conditional_formatting.add(f"I8:I{total_row}", FormulaRule(formula=["AND(I8>=0.5,I8<0.8)"], fill=AMBER))
    ws.conditional_formatting.add(f"I8:I{total_row}", FormulaRule(formula=["I8<0.5"], fill=RED))

    chart = BarChart()
    chart.type = "bar"
    chart.title = "Compliance by area"
    chart.y_axis.title = None
    chart.y_axis.scaling.min = 0
    chart.y_axis.scaling.max = 1
    chart.y_axis.number_format = "0%"
    chart.y_axis.majorGridlines = None
    chart.legend = None
    chart.x_axis.scaling.orientation = "maxMin"  # first area at the top
    chart.x_axis.delete = False
    chart.y_axis.delete = False
    data = Reference(ws, min_col=9, min_row=8, max_row=last_area)
    cats = Reference(ws, min_col=2, min_row=8, max_row=last_area)
    chart.add_data(data, titles_from_data=False)
    chart.set_categories(cats)
    chart.height, chart.width = 8.5, 16
    chart.series[0].graphicalProperties.solidFill = NAVY
    ws.add_chart(chart, "L4")

    r = total_row + 2
    ws.cell(row=r, column=2, value="Things to fix now / أشياء تحتاج إجراء الآن").font = Font(bold=True, size=12, color=NAVY)
    r += 1
    for j, h in enumerate(["Check / الفحص", "Count / العدد", "Where / أين"], start=2):
        c = ws.cell(row=r, column=j, value=h)
        c.fill, c.font, c.alignment, c.border = HEAD, WHITE_B, CENTER, BOX
    R = ROWS + 5
    checks = [
        ("Accounts expired but still enabled", f'=COUNTIF(Accounts!$L$6:$L${R},"Expired but enabled")', "Accounts"),
        ("Shared accounts", f'=COUNTIF(Accounts!$L$6:$L${R},"Shared account")', "Accounts"),
        ("Accounts without MFA", f'=COUNTIF(Accounts!$L$6:$L${R},"No MFA")', "Accounts"),
        ("Accounts without an end date", f'=COUNTIF(Accounts!$L$6:$L${R},"No end date")', "Accounts"),
        ("Users who have not signed the vendor rules", f'=COUNTIF(Accounts!$L$6:$L${R},"Rules not signed")', "Accounts"),
        ("Dormant accounts", f'=COUNTIF(Accounts!$L$6:$L${R},"Dormant")', "Accounts"),
        ("Vendors with problems (contract, annex, review)", f'=COUNTIFS(Vendors!$H$6:$H${R},"<>OK",Vendors!$A$6:$A${R},"<>")', "Vendors"),
        ("High-risk requests", f'=COUNTIF(Requests!$O$6:$O${R},"High")', "Requests"),
        ("Requests with problems", f'=COUNTIFS(Requests!$W$6:$W${R},"<>OK",Requests!$A$6:$A${R},"<>")', "Requests"),
        ("Sessions without an approved request", f'=COUNTIF(Sessions!$N$6:$N${R},"*No approved request*")', "Sessions"),
        ("Sessions outside their window", f'=COUNTIF(Sessions!$N$6:$N${R},"*Outside window*")', "Sessions"),
        ("Sessions not recorded", f'=COUNTIF(Sessions!$N$6:$N${R},"*Not recorded*")', "Sessions"),
        ("Sessions where the account was left enabled", f'=COUNTIF(Sessions!$N$6:$N${R},"*Account left enabled*")', "Sessions"),
        ("Exceptions expired or without end date", f'=COUNTIFS(Exceptions!$H$6:$H$55,"<>OK",Exceptions!$A$6:$A$55,"<>")', "Exceptions"),
    ]
    first_check = r + 1
    for label, formula, where in checks:
        r += 1
        ws.cell(row=r, column=2, value=label).border = BOX
        c = ws.cell(row=r, column=3, value=formula)
        c.border, c.alignment = BOX, CENTER
        ws.cell(row=r, column=4, value=where).border = BOX
    ws.conditional_formatting.add(f"C{first_check}:C{r}", FormulaRule(formula=[f"C{first_check}>0"], fill=RED))
    ws.conditional_formatting.add(f"C{first_check}:C{r}", FormulaRule(formula=[f"C{first_check}=0"], fill=GREEN))
    return {"overall": "C5", "total_row": total_row, "checks": (first_check, r)}


def sheet_mapping(wb, reqs, catalog):
    ws = wb.create_sheet("OTCC map")
    title(ws, "OTCC controls covered by this kit", "ضوابط OTCC التي تغطيها الحزمة",
          "Titles are paraphrases, not the official NCA text", "العناوين ملخصات وليست النص الرسمي")
    labels = [("OTCC control", "ضابط OTCC"), ("Title (paraphrase)", "العنوان (ملخص)"), ("Levels", "المستويات"),
              ("Subdomain", "المكوّن الفرعي"), ("Kit requirements", "متطلبات الحزمة")]
    header(ws, 5, labels, [13, 60, 12, 40, 40])
    rev = reverse_map(reqs)
    for i, cid in enumerate(sorted(rev, key=otcc_sort_key), start=6):
        c = catalog[cid]
        for j, v in enumerate([cid, c["title"], ", ".join(f"L{x}" for x in c["level_list"]),
                               f'{c["subdomain"]} / {c["subdomain_ar"]}', ", ".join(rev[cid])], start=1):
            cell = ws.cell(row=i, column=j, value=v)
            cell.border, cell.alignment = BOX, WRAP


def set_print_areas(wb, example: bool):
    for ws in wb.worksheets:
        if ws.title in ("Start", "Dashboard", "OTCC map", "Lists"):
            continue
        last_col = get_column_letter(ws.max_column)
        if ws.title == "Audit":
            last = ws.max_row
        else:
            used = [r for r in range(6, ws.max_row + 1) if ws.cell(row=r, column=1).value or ws.cell(row=r, column=2).value]
            last = max(used) + 3 if example and used else 25
        ws.print_area = f"A1:{last_col}{last}"
        ws.print_title_rows = "5:5"


def build(example: bool, path):
    catalog = load_catalog()
    areas, reqs = load_requirements()
    wb = Workbook()
    if example:
        sheet_start(wb, EX.ORG, EX.ASOF, EX.LEVEL, True)
    else:
        sheet_start(wb, "[[Organization name]]", "=TODAY()", 2, False)
    sheet_vendors(wb, EX.VENDORS if example else [])
    sheet_accounts(wb, EX.ACCOUNTS if example else [])
    sheet_requests(wb, EX.REQUESTS if example else [])
    sheet_sessions(wb, EX.SESSIONS if example else [])
    af, al = sheet_audit(wb, areas, reqs, catalog, EX.AUDIT if example else {})
    sheet_exceptions(wb, EX.EXCEPTIONS if example else [])
    sheet_dashboard(wb, areas, af, al)
    sheet_mapping(wb, reqs, catalog)
    sheet_lists(wb)
    set_print_areas(wb, example)
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = NAVY if ws.title in ("Start", "Dashboard") else "8FA3BF"
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.calculation.fullCalcOnLoad = True
    wb.properties.creator = "ot-remote-access-kit"
    wb.properties.title = "OT Remote Access Kit" + (" (example)" if example else "")
    # fixed timestamps so rebuilding gives the same file
    wb.properties.created = wb.properties.modified = dt.datetime(2026, 12, 25)
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    print("wrote", path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)


def main():
    build(False, ROOT / "kit" / "ot-remote-access-kit.xlsx")
    build(True, ROOT / "examples" / "example-water-utility.xlsx")


if __name__ == "__main__":
    main()
