"""Build hw06/testcases/23120409_HW06_TestCases.xlsx from the audited Markdown tables.

Run from the repo root (re-run whenever an audited file changes):

    python hw06/testcases/scripts/build_excel.py

Sources (read only):
  - hw06/testcases/audited/FR01_audited.md, FR09_audited.md, FR17_audited.md
    (section "## 1." = official test table, section "## 5." = EXT tests)
  - hw06/report/Bug_Report.md (bug summary table)
  - hw06/report/23120409_HW06_Report.md (section "## 8." = execution summary, used as cross-check)

The Summary numbers are computed from the audited tables, then compared with report section 8.
If anything differs, the script prints the differences and exits with code 1 without writing the workbook.
Requires: openpyxl.
"""
import re
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HW06 = Path(__file__).resolve().parents[2]
AUDITED = HW06 / "testcases" / "audited"
BUG_REPORT = HW06 / "report" / "Bug_Report.md"
MAIN_REPORT = HW06 / "report" / "23120409_HW06_Report.md"
OUT = HW06 / "testcases" / "23120409_HW06_TestCases.xlsx"

STUDENT_ID = "23120409"
SUT_COMMIT = "85af3ba"
FRS = [("FR-01", "FR01"), ("FR-09", "FR09"), ("FR-17", "FR17")]
TC_HEADER = ["ID", "ID tạm", "Nhóm kỹ thuật", "Tiêu đề", "Tiền điều kiện",
             "Request (method, endpoint, header, body)", "Kết quả mong đợi (status, body/schema)",
             "Nguồn yêu cầu", "Nguồn gốc", "Nhãn audit", "Lý do audit", "Kết quả chạy", "Bug ID"]

GREEN = PatternFill("solid", fgColor="C6EFCE")
RED = PatternFill("solid", fgColor="FFC7CE")
YELLOW = PatternFill("solid", fgColor="FFEB9C")
HEADER_FILL = PatternFill("solid", fgColor="D9E1F2")
BOLD = Font(bold=True)
WRAP_TOP = Alignment(wrap_text=True, vertical="top")


# ---------- Markdown helpers ----------
def split_row(line):
    """Split one Markdown table row into cells; '\\|' is a literal pipe."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells, cur, i = [], "", 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur += "|"
            i += 2
            continue
        if s[i] == "|":
            cells.append(cur.strip())
            cur = ""
            i += 1
            continue
        cur += s[i]
        i += 1
    cells.append(cur.strip())
    return cells


def clean(text):
    """Markdown cell -> plain text: <br> to newline, drop ` and **, links become 'text (url)'."""
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)
    text = text.replace("**", "").replace("`", "")
    return text.strip()


def read_sections(path):
    """Return {section_prefix: [rows]} for table rows, keyed by the '## N.' heading they sit under."""
    out, sec = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            m = re.match(r"## (\d+)\.", line)
            sec = m.group(1) if m else None
        elif line.startswith("|") and sec:
            out.setdefault(sec, []).append(split_row(line))
    return out


def tc_rows(path):
    secs = read_sections(path)
    rows = []
    for sec in ("1", "5"):
        for cells in secs.get(sec, []):
            if cells and re.match(r"TC-FR\d\d-", cells[0]):
                if len(cells) != len(TC_HEADER):
                    sys.exit(f"{path.name}: {cells[0]} has {len(cells)} cells, expected {len(TC_HEADER)}")
                rows.append(cells)
    return rows


# ---------- Classification ----------
def result_kind(result):
    r = result.strip()
    if r.startswith("Pass — test quan sát"):
        return "pass_obs"
    if r.startswith("Pass — không kết luận"):
        return "pass_nc"
    if r.startswith("Pass"):
        return "pass"
    if r.startswith("Fail — tiền điều kiện không đạt"):
        return "fail_pre"
    if r.startswith("Fail — không kết luận"):
        return "fail_nc"
    if r.startswith("Fail"):
        return "fail"
    return "not_run"


def result_fill(kind):
    return {"pass": GREEN, "fail": RED}.get(kind, YELLOW if kind != "not_run" else None)


def label_fill(label):
    return {"VALID": GREEN, "INCOMPLETE": YELLOW, "INVALID": RED}.get(label.strip())


# ---------- Sources ----------
def read_bugs():
    rows = []
    for line in BUG_REPORT.read_text(encoding="utf-8").splitlines():
        if line.startswith("| BUG-FR"):
            c = split_row(line)
            link = re.search(r"\((https?://[^)]+)\)", c[7])
            rows.append({"id": c[0], "name": clean(c[1]), "api": clean(c[2]), "type": clean(c[3]),
                         "severity": clean(c[4]), "tc": clean(c[5]), "missed": clean(c[6]),
                         "issue": clean(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", c[7])),
                         "url": link.group(1) if link else ""})
    return rows


def read_section8():
    """Parse report section 8: {API: (ai, ext, run, pass, fail, bug, report_path)}."""
    secs = read_sections(MAIN_REPORT)
    out = {}
    for c in secs.get("8", []):
        api = clean(c[0])
        if api in ("API", "---") or set(api) <= {"-"}:
            continue
        num = lambda s: int(re.match(r"\d+", clean(s)).group(0))
        out[api] = (num(c[1]), num(c[2]), num(c[3]), num(c[4]), num(c[5]), num(c[6]), clean(c[7]))
    return out


# ---------- Build ----------
def compute():
    bugs = read_bugs()
    stats, tables = {}, {}
    for fr, key in FRS:
        rows = tc_rows(AUDITED / f"{key}_audited.md")
        tables[fr] = rows
        ai = [r for r in rows if "-EXT-" not in r[0]]
        ext = [r for r in rows if "-EXT-" in r[0]]
        kinds = [result_kind(r[11]) for r in rows]
        labels = [r[9].strip() for r in ai]
        stats[fr] = {
            "ai": len(ai), "ext": len(ext),
            "run": sum(k != "not_run" for k in kinds),
            "pass": sum(k.startswith("pass") for k in kinds),
            "pass_obs": kinds.count("pass_obs"), "pass_nc": kinds.count("pass_nc"),
            "fail": sum(k.startswith("fail") for k in kinds),
            "fail_pre": kinds.count("fail_pre"), "fail_nc": kinds.count("fail_nc"),
            "bug": sum(b["id"].startswith(f"BUG-{key}-") for b in bugs),
            "VALID": labels.count("VALID"), "INVALID": labels.count("INVALID"),
            "INCOMPLETE": labels.count("INCOMPLETE"),
            "unlabeled": len(labels) - labels.count("VALID") - labels.count("INVALID") - labels.count("INCOMPLETE"),
        }
    total = {k: sum(s[k] for s in stats.values()) for k in stats["FR-01"]}
    return stats, total, tables, bugs


def cross_check(stats, total, sec8):
    diffs = []
    fields = ["ai", "ext", "run", "pass", "fail", "bug"]
    for api, s in list(stats.items()) + [("Tổng", total)]:
        ref = sec8.get(api)
        if ref is None:
            diffs.append(f"{api}: không có dòng trong báo cáo mục 8")
            continue
        for i, f in enumerate(fields):
            if s[f] != ref[i]:
                diffs.append(f"{api} {f}: tính từ audited = {s[f]}, báo cáo mục 8 = {ref[i]}")
    for api, s in stats.items():
        if s["unlabeled"]:
            diffs.append(f"{api}: {s['unlabeled']} test AI chưa có nhãn audit")
    return diffs


def style_header(ws, row, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = BOLD
        cell.fill = HEADER_FILL
        cell.alignment = WRAP_TOP


def write_table(ws, start_row, header, rows):
    for j, h in enumerate(header, 1):
        ws.cell(row=start_row, column=j, value=h)
    style_header(ws, start_row, len(header))
    for i, r in enumerate(rows, start_row + 1):
        for j, v in enumerate(r, 1):
            ws.cell(row=i, column=j, value=v).alignment = WRAP_TOP
    return start_row + len(rows) + 1


def pct(n, d):
    return f"{n / d * 100:.1f} %" if d else "—"


def build(stats, total, tables, bugs, sec8):
    wb = Workbook()

    # ---- Summary ----
    ws = wb.active
    ws.title = "Summary"
    ws["A1"] = "HW06 — API Testing: Test summary"
    ws["A1"].font = Font(bold=True, size=14)
    info = [("MSSV", STUDENT_ID), ("SUT commit", SUT_COMMIT),
            ("Nguồn", "hw06/testcases/audited/FR0x_audited.md, hw06/report/Bug_Report.md; đối chiếu báo cáo chính mục 8")]
    for fr, _ in FRS:
        path = sec8[fr][6]
        m = re.search(r"(\d{4})(\d{2})(\d{2})-(\d{2})(\d{2})(\d{2})", path)
        when = f"{m.group(1)}-{m.group(2)}-{m.group(3)} {m.group(4)}:{m.group(5)}:{m.group(6)}" if m else ""
        info.append((f"Newman report {fr}", f"hw06/{path} (chạy {when})"))
    r = 3
    for k, v in info:
        ws.cell(row=r, column=1, value=k).font = BOLD
        ws.cell(row=r, column=2, value=v)
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="Kết quả theo API").font = BOLD
    head = ["API", "TC AI sinh", "TC bổ sung (EXT)", "Đã chạy", "Pass", "Trong đó: test quan sát",
            "Trong đó: Pass không kết luận", "Fail", "Trong đó: tiền điều kiện không đạt",
            "Trong đó: Fail không kết luận", "Bug mới"]
    body = []
    for api, s in list(stats.items()) + [("Tổng", total)]:
        body.append([api, s["ai"], s["ext"], s["run"], s["pass"], s["pass_obs"], s["pass_nc"],
                     s["fail"], s["fail_pre"], s["fail_nc"], s["bug"]])
    end = write_table(ws, r + 1, head, body)
    for c in range(1, len(head) + 1):
        ws.cell(row=end - 1, column=c).font = BOLD

    r = end + 1
    ws.cell(row=r, column=1, value="Nhãn audit (test AI sinh)").font = BOLD
    head2 = ["API", "Tổng TC AI", "VALID", "Tỉ lệ VALID", "INVALID", "Tỉ lệ INVALID", "INCOMPLETE", "Tỉ lệ INCOMPLETE"]
    body2 = []
    for api, s in list(stats.items()) + [("Tổng", total)]:
        body2.append([api, s["ai"], s["VALID"], pct(s["VALID"], s["ai"]), s["INVALID"],
                      pct(s["INVALID"], s["ai"]), s["INCOMPLETE"], pct(s["INCOMPLETE"], s["ai"])])
    end = write_table(ws, r + 1, head2, body2)
    for c in range(1, len(head2) + 1):
        ws.cell(row=end - 1, column=c).font = BOLD
    ws.cell(row=end + 1, column=1,
            value="Số liệu tính từ bảng audited và đã khớp với báo cáo chính mục 8 khi sinh file.").font = Font(italic=True)
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 70
    for c in range(3, 12):
        ws.column_dimensions[get_column_letter(c)].width = 16

    # ---- One sheet per FR ----
    widths = [16, 10, 12, 30, 40, 50, 45, 28, 9, 12, 40, 35, 18]
    for fr, _ in FRS:
        ws = wb.create_sheet(fr)
        rows = [[clean(v) for v in row] for row in tables[fr]]
        write_table(ws, 1, TC_HEADER, rows)
        for i, row in enumerate(tables[fr], 2):
            f = result_fill(result_kind(row[11]))
            if f:
                ws.cell(row=i, column=12).fill = f
            f = label_fill(row[9])
            if f:
                ws.cell(row=i, column=10).fill = f
        for j, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(j)].width = w
        ws.freeze_panes = "B2"
        ws.auto_filter.ref = f"A1:{get_column_letter(len(TC_HEADER))}{len(rows) + 1}"

    # ---- Bugs ----
    ws = wb.create_sheet("Bugs")
    head3 = ["Bug ID", "Tên bug", "Endpoint", "Loại", "Severity", "Test phát hiện", "AI bỏ sót?", "GitHub issue"]
    body3 = [[b["id"], b["name"], b["api"], b["type"], b["severity"], b["tc"], b["missed"], b["url"] or b["issue"]]
             for b in bugs]
    write_table(ws, 1, head3, body3)
    for i, b in enumerate(bugs, 2):
        if b["url"]:
            cell = ws.cell(row=i, column=8)
            cell.hyperlink = b["url"]
            cell.font = Font(color="0563C1", underline="single")
    for j, w in enumerate([16, 45, 35, 25, 10, 40, 11, 50], 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = f"A1:H{len(bugs) + 1}"

    wb.save(OUT)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    stats, total, tables, bugs = compute()
    sec8 = read_section8()
    diffs = cross_check(stats, total, sec8)
    if diffs:
        print("LỆCH với báo cáo mục 8 — không ghi file:")
        for d in diffs:
            print("  -", d)
        sys.exit(1)
    build(stats, total, tables, bugs, sec8)
    print(f"Đã ghi {OUT}")
    for fr, _ in FRS:
        s = stats[fr]
        print(f"  {fr}: {len(tables[fr])} test ({s['ai']} AI + {s['ext']} EXT); "
              f"Pass {s['pass']} (quan sát {s['pass_obs']}, không kết luận {s['pass_nc']}); "
              f"Fail {s['fail']} (tiền điều kiện {s['fail_pre']}, không kết luận {s['fail_nc']}); bug {s['bug']}; "
              f"VALID {s['VALID']}, INVALID {s['INVALID']}, INCOMPLETE {s['INCOMPLETE']}")
    print(f"  Tổng: AI {total['ai']}, EXT {total['ext']}, chạy {total['run']}, Pass {total['pass']}, "
          f"Fail {total['fail']}, bug {total['bug']}; Bugs sheet {len(bugs)} dòng")
    print("Đối chiếu báo cáo mục 8: khớp")


if __name__ == "__main__":
    main()
