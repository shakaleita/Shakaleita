#!/usr/bin/env python3
"""DS9 DataClean — offline CSV quality and spreadsheet-risk audit."""
import argparse
import csv
import hashlib
import html
import io
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import unittest

VERSION = "1.0.0"
MAX_BYTES = 32 * 1024 * 1024
MAX_ROWS = 100_000
MAX_COLUMNS = 256
MAX_FIELD = 65_536
SAMPLES = 20
DELIMITERS = {"comma": ",", "semicolon": ";", "tab": "\t", "pipe": "|"}

def formula_like(value):
    # Conservative signal, not an assertion that a formula is malicious.
    # Negative numeric values may legitimately be flagged.
    stripped = value.lstrip(" \t\r\n\u00a0\ufeff")
    return value.startswith(("\t", "\r", "\n")) or stripped.startswith(("=", "+", "-", "@", "\uff1d", "\uff0b", "\uff0d", "\uff20"))

def blank(value):
    return not value.strip()

def append_sample(samples, number):
    if len(samples) < SAMPLES:
        samples.append(number)

def parse(raw, delimiter=","):
    if len(raw) > MAX_BYTES:
        raise ValueError("Input exceeds 32 MiB; split the file before auditing.")
    if delimiter not in DELIMITERS.values():
        raise ValueError("Unsupported delimiter.")
    text = raw.decode("utf-8-sig", errors="strict")
    if "\x00" in text:
        raise ValueError("NUL byte found. Select a UTF-8 CSV text file.")
    old = csv.field_size_limit(MAX_FIELD)
    try:
        reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
        header = next(reader, None)
        if not header or len(header) > MAX_COLUMNS:
            raise ValueError("A header with 1–256 columns is required.")
        width = len(header)
        normalized = [h.strip().casefold() for h in header]
        counts = {}
        for h in normalized:
            counts[h] = counts.get(h, 0) + 1
        blank_headers = [i+1 for i,h in enumerate(normalized) if not h]
        duplicate_headers = [i+1 for i,h in enumerate(normalized) if h and counts[h] > 1]
        header_formula = [i+1 for i,h in enumerate(header) if formula_like(h)]
        columns = [{"column":i+1,"blank_cells":0,"formula_like_cells":0} for i in range(width)]
        seen = set()
        samples = {k:[] for k in ("ragged_records","duplicate_records","blank_records","formula_like_records")}
        totals = {k:0 for k in samples}
        data_rows = 0
        valid_rows = 0
        formula_cells_all = len(header_formula)
        for row in reader:
            data_rows += 1
            if data_rows > MAX_ROWS:
                raise ValueError("Input exceeds 100,000 data records; split the file.")
            # Record number includes the header; multiline quoted values remain one record.
            record = data_rows + 1
            flags = [formula_like(value) for value in row]
            formula_cells_all += sum(flags)
            if any(flags):
                totals["formula_like_records"] += 1
                append_sample(samples["formula_like_records"],record)
            if not row or all(blank(value) for value in row):
                totals["blank_records"] += 1
                append_sample(samples["blank_records"],record)
            if len(row) != width:
                totals["ragged_records"] += 1
                append_sample(samples["ragged_records"],record)
                continue
            valid_rows += 1
            for i,value in enumerate(row):
                columns[i]["blank_cells"] += int(blank(value))
                columns[i]["formula_like_cells"] += int(flags[i])
            # Exact record equality, with unambiguous JSON serialization.
            # Digests are internal only and never exported.
            key = hashlib.sha256(json.dumps(row,ensure_ascii=True,separators=(",",":")).encode("ascii")).digest()
            if key in seen:
                totals["duplicate_records"] += 1
                append_sample(samples["duplicate_records"],record)
            else:
                seen.add(key)
        findings = bool(blank_headers or duplicate_headers or header_formula or any(totals.values()) or any(c["blank_cells"] for c in columns))
        status = "NO_DATA" if data_rows == 0 else "REVIEW" if findings else "NO_FINDINGS"
        return {
            "schema":"ds9-dataclean/v1","version":VERSION,"status":status,
            "data_records":data_rows,"well_shaped_records":valid_rows,"columns":width,
            "blank_header_columns":blank_headers,"duplicate_header_columns":duplicate_headers,
            "formula_like_header_columns":header_formula,"formula_like_cells_including_header":formula_cells_all,
            "record_findings":totals,"sample_record_numbers":samples,"column_profiles":columns,
            "scope":"Structural CSV findings only. Formula-like values may be legitimate. No cell values, headers, file paths or digests exported."
        }
    except csv.Error as exc:
        raise ValueError("CSV parsing stopped: malformed quoting or field too large.") from exc
    finally:
        csv.field_size_limit(old)

def signature(s):
    return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)

def read_file(path):
    p = Path(path).absolute()
    before = p.lstat()
    if not stat.S_ISREG(before.st_mode) or getattr(before,"st_file_attributes",0)&0x400:
        raise ValueError("Choose an ordinary CSV file, not a link or special file.")
    if before.st_size > MAX_BYTES:
        raise ValueError("Input exceeds 32 MiB.")
    with p.open("rb") as stream:
        first = os.fstat(stream.fileno())
        if not stat.S_ISREG(first.st_mode) or first.st_size != before.st_size:
            raise ValueError("Input changed before reading.")
        raw = stream.read(MAX_BYTES+1)
        last = os.fstat(stream.fileno())
    if signature(first)!=signature(last) or signature(before)!=signature(p.lstat()) or len(raw)!=before.st_size:
        raise ValueError("Input changed while reading.")
    return raw

def audit(path, delimiter=","):
    return parse(read_file(path), delimiter)

def save_report(path, data):
    p=Path(path).absolute()
    fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,"O_BINARY",0),0o600)
    with os.fdopen(fd,"wb") as out:
        out.write(data)
        out.flush()
        os.fsync(out.fileno())

def render(report, lang="en"):
    ar=lang=="ar"
    esc=lambda x:html.escape(str(x),quote=True)
    tr=lambda en,a:a if ar else en
    status_names={"NO_DATA":tr("No data records","لا توجد سجلات بيانات"),"REVIEW":tr("Review recommended","توجد ملاحظات تستدعي المراجعة"),"NO_FINDINGS":tr("No configured findings","لا توجد ملاحظات ضمن نطاق الفحص")}
    metrics=[
        (tr("Data records","سجلات البيانات"),report["data_records"]),
        (tr("Columns","الأعمدة"),report["columns"]),
        (tr("Ragged records","سجلات غير متسقة"),report["record_findings"]["ragged_records"]),
        (tr("Repeated records","سجلات مكررة"),report["record_findings"]["duplicate_records"]),
        (tr("Blank records","سجلات فارغة"),report["record_findings"]["blank_records"]),
        (tr("Formula-like cells","خلايا تشبه الصيغ"),report["formula_like_cells_including_header"])
    ]
    cards="".join(f"<div class='card'><small>{esc(label)}</small><strong>{value:,}</strong></div>" for label,value in metrics)
    header_findings=[
        (tr("Blank headers","عناوين فارغة"),report["blank_header_columns"]),
        (tr("Repeated headers (trimmed, case-insensitive)","عناوين مكررة بعد توحيد حالة الأحرف والمسافات"),report["duplicate_header_columns"]),
        (tr("Formula-like headers","عناوين تشبه الصيغ"),report["formula_like_header_columns"])
    ]
    header_rows="".join(f"<li>{esc(label)}: {esc(', '.join(map(str,nums)) or tr('None','لا يوجد'))}</li>" for label,nums in header_findings)
    finding_labels={"ragged_records":tr("Ragged records","سجلات غير متسقة"),"duplicate_records":tr("Repeated records","سجلات مكررة"),"blank_records":tr("Blank records","سجلات فارغة"),"formula_like_records":tr("Formula-like records","سجلات تحتوي على ما يشبه الصيغ")}
    samples="".join(f"<li>{esc(finding_labels[key])}: {esc(', '.join(map(str,nums)) or tr('None','لا يوجد'))}</li>" for key,nums in report["sample_record_numbers"].items())
    rows="".join(f"<tr><td>{col['column']}</td><td>{col['blank_cells']}</td><td>{col['formula_like_cells']}</td></tr>" for col in report["column_profiles"])
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if ar else 'ltr'}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>DS9 DataClean</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#edf2f6;color:#15283c;font:16px/1.6 system-ui,sans-serif}}header{{background:#11263c;color:white;padding:36px max(24px,calc((100vw - 1000px)/2))}}header h1{{font-size:clamp(24px,5vw,44px);margin:8px 0}}main{{max-width:1048px;margin:auto;padding:24px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}}.card,section{{background:white;border:1px solid #ccd9e5;border-radius:10px;padding:18px}}.card strong{{display:block;font-size:26px}}section{{margin:18px 0}}table{{border-collapse:collapse;width:100%}}th,td{{text-align:start;border-bottom:1px solid #dce5ed;padding:10px}}.note{{border-inline-start:4px solid #22758b;padding:14px;background:#dcecf2}}@media print{{body{{background:white}}header{{background:white;color:black}}}}
</style></head><body><header><small>DIGITAL SOLUTION 9 / DATACLEAN</small><h1>{esc(status_names[report["status"]])}</h1><p>{tr("Offline CSV quality audit","فحص جودة ملفات CSV محلياً")}</p></header><main>
<div class="grid">{cards}</div><section><h2>{tr("Header findings","ملاحظات عناوين الأعمدة")}</h2><ul>{header_rows}</ul></section>
<section><h2>{tr("Example record numbers","أرقام سجلات للمراجعة")}</h2><p>{tr("Up to 20 per finding; header is record 1. Quoted multiline records count once.","حتى 20 مثالاً لكل نوع؛ العنوان هو السجل الأول، والقيمة المقتبسة متعددة الأسطر تُحسب سجلاً واحداً.")}</p><ul>{samples}</ul></section>
<section><h2>{tr("Column profiles — well-shaped records only","ملخص الأعمدة — السجلات المتسقة فقط")}</h2><table><thead><tr><th>{tr("Column","العمود")}</th><th>{tr("Blank cells","خلايا فارغة")}</th><th>{tr("Formula-like cells","خلايا تشبه الصيغ")}</th></tr></thead><tbody>{rows}</tbody></table></section>
<p class="note">{tr("Review findings before editing. Formula-like cells may be legitimate; this is not malware detection. No cell values, header names or file paths are exported. The source file is unchanged.","راجع الملاحظات قبل التعديل. قد تكون القيم التي تشبه الصيغ مشروعة؛ هذه الأداة لا تكشف البرمجيات الخبيثة. لا يتضمن التقرير قيم الخلايا أو أسماء الأعمدة أو مسارات الملفات، ولا تعدّل الأداة الملف الأصلي.")}</p></main></body></html>"""

def demo():
    return parse(b"id,amount,note\n1,20,ok\n1,20,ok\n2,,=DEMO\n3,99\n")

def gui(lang="en"):
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
    import threading
    import queue
    ar=lang=="ar"
    tr=lambda en,a:a if ar else en
    anchor="e" if ar else "w"
    root=tk.Tk()
    root.title("DS9 DataClean | "+tr("CSV quality audit","فحص جودة البيانات"))
    root.geometry("850x680")
    root.minsize(580,520)
    box=ttk.Frame(root,padding=22)
    box.pack(fill="both",expand=True)
    ttk.Label(box,text=tr("Know your data before importing it.","اكتشف مشكلات بياناتك قبل استيرادها."),font=("TkDefaultFont",20,"bold"),wraplength=760).pack(anchor=anchor)
    ttk.Label(box,text=tr("Local CSV checks. No uploads and no source edits.","فحص محلي لملفات CSV دون رفع البيانات أو تعديل الملف."),wraplength=760).pack(anchor=anchor,pady=(4,18))
    selected=tk.StringVar()
    delim=tk.StringVar(value=tr("Comma","فاصلة"))
    choices={tr("Comma","فاصلة"):",",tr("Semicolon","فاصلة منقوطة"):";",tr("Tab","جدولة"):"\t",tr("Pipe","خط عمودي"):"|"}
    ttk.Label(box,text=tr("CSV file","ملف CSV")).pack(anchor=anchor)
    row=ttk.Frame(box);row.pack(fill="x",pady=(4,12))
    entry=ttk.Entry(row,textvariable=selected);entry.pack(side="left",fill="x",expand=True)
    def browse():
        path=filedialog.askopenfilename(parent=root,filetypes=[("CSV","*.csv"),(tr("All files","جميع الملفات"),"*")])
        if path:selected.set(path)
    picker=ttk.Button(row,text=tr("Browse","استعراض"),command=browse);picker.pack(side="left",padx=8)
    ttk.Label(box,text=tr("Delimiter","الفاصل")).pack(anchor=anchor)
    combo=ttk.Combobox(box,textvariable=delim,values=list(choices),state="readonly");combo.pack(anchor=anchor,pady=(4,12))
    status=tk.StringVar(value=tr("Select a CSV or try the fictional demo.","اختر ملف CSV أو جرّب المثال الاصطناعي."))
    ttk.Label(box,textvariable=status,wraplength=760).pack(anchor=anchor,pady=(4,8))
    meter=ttk.Progressbar(box,mode="indeterminate");meter.pack(fill="x",pady=(0,8))
    output=tk.Text(box,wrap="word",height=12,state="disabled");output.pack(fill="both",expand=True)
    result=None
    events=queue.Queue()
    def show(value):
        output.configure(state="normal");output.delete("1.0","end");output.insert("1.0",value)
        if ar:output.tag_configure("rtl",justify="right");output.tag_add("rtl","1.0","end")
        output.configure(state="disabled")
    def run(sample=False):
        nonlocal result
        path=selected.get().strip()
        if not sample and not path:
            messagebox.showwarning("DataClean",tr("Select a CSV file.","اختر ملف CSV."),parent=root);return
        delimiter=choices[delim.get()]
        result=None
        for w in (entry,picker,combo,start,example,export):w.configure(state="disabled")
        meter.start(12);status.set(tr("Auditing locally…","جارٍ الفحص محلياً…"));show("")
        def worker():
            try:events.put((demo() if sample else audit(path,delimiter),None))
            except Exception as exc:events.put((None,str(exc)))
        threading.Thread(target=worker,daemon=True).start()
    def poll():
        nonlocal result
        try:
            report,error=events.get_nowait()
            meter.stop()
            for w in (entry,picker,start,example):w.configure(state="normal")
            combo.configure(state="readonly")
            if error:status.set(tr("Audit stopped.","توقف الفحص."));show(error)
            else:
                result=report
                states={"NO_DATA":tr("No data records","لا توجد سجلات بيانات"),"REVIEW":tr("Review recommended","توجد ملاحظات"),"NO_FINDINGS":tr("No configured findings","لا توجد ملاحظات ضمن نطاق الفحص")}
                status.set(states[report["status"]])
                f=report["record_findings"]
                lines=[f"{tr('Records','السجلات')}: {report['data_records']:,}",
                       f"{tr('Columns','الأعمدة')}: {report['columns']:,}",
                       f"{tr('Inconsistent records','السجلات غير المتسقة')}: {f['ragged_records']:,}",
                       f"{tr('Repeated records','السجلات المكررة')}: {f['duplicate_records']:,}",
                       f"{tr('Blank records','السجلات الفارغة')}: {f['blank_records']:,}",
                       f"{tr('Formula-like cells','الخلايا التي تشبه الصيغ')}: {report['formula_like_cells_including_header']:,}",
                       f"{tr('Blank cells in well-shaped records','الخلايا الفارغة في السجلات المتسقة')}: {sum(x['blank_cells'] for x in report['column_profiles']):,}",
                       tr("Export a report for column profiles and example record numbers.","صدّر التقرير لعرض إحصاءات الأعمدة وأرقام السجلات.")]
                show("\n".join(lines));export.configure(state="normal")
        except queue.Empty:pass
        root.after(100,poll)
    def save():
        if result is None:return
        dest=filedialog.asksaveasfilename(parent=root,defaultextension=".html",filetypes=[("HTML","*.html"),("JSON","*.json")])
        if not dest:return
        try:
            suffix=Path(dest).suffix.lower()
            if suffix not in (".html",".json"):raise ValueError("Choose an HTML or JSON extension.")
            data=render(result,lang).encode("utf-8") if suffix==".html" else (json.dumps(result,ensure_ascii=True,indent=2)+"\n").encode("utf-8")
            save_report(dest,data)
            messagebox.showinfo("DataClean",tr("Report saved. Keep business statistics private.","تم حفظ التقرير. احتفظ بإحصاءات العمل في مكان خاص."),parent=root)
        except (ValueError,OSError) as exc:messagebox.showerror("DataClean",str(exc),parent=root)
    buttons=ttk.Frame(box);buttons.pack(fill="x",pady=(12,0))
    start=ttk.Button(buttons,text=tr("Audit CSV","فحص الملف"),command=run);start.pack(side="left")
    example=ttk.Button(buttons,text=tr("Try demo","جرّب المثال"),command=lambda:run(True));example.pack(side="left",padx=8)
    export=ttk.Button(buttons,text=tr("Export report","تصدير التقرير"),command=save,state="disabled");export.pack(side="left")
    ttk.Label(box,text=tr("Findings need review. This is not malware detection or automated data repair.","تحتاج الملاحظات إلى مراجعة. الأداة لا تكشف البرمجيات الخبيثة ولا تصلح البيانات آلياً."),wraplength=760).pack(anchor=anchor,pady=(12,0))
    root.after(100,poll);root.mainloop()
    return 0

class Checks(unittest.TestCase):
    def test_clean(self):
        r=parse(b"id,name\n1,A\n2,B\n")
        self.assertEqual(r["status"],"NO_FINDINGS")
    def test_demo(self):
        r=demo()
        self.assertEqual(r["status"],"REVIEW")
        self.assertEqual(r["record_findings"],{"ragged_records":1,"duplicate_records":1,"blank_records":0,"formula_like_records":1})
        self.assertEqual(r["column_profiles"][1]["blank_cells"],1)
    def test_headers(self):
        r=parse(b" Name ,name,,=SUM\n1,2,3,4\n")
        self.assertEqual(r["duplicate_header_columns"],[1,2])
        self.assertEqual(r["blank_header_columns"],[3])
        self.assertEqual(r["formula_like_header_columns"],[4])
    def test_multiline(self):
        r=parse(b'id,note\n1,"line one\nline two"\n1,"line one\nline two"\n')
        self.assertEqual(r["data_records"],2)
        self.assertEqual(r["sample_record_numbers"]["duplicate_records"],[3])
    def test_bom_semicolon(self):
        self.assertEqual(parse("\ufeffid;name\n1;\u0639\u0631\u0628\u064a\n".encode("utf-8"),";")["status"],"NO_FINDINGS")
    def test_ragged_formula(self):
        r=parse(b"id,name\n1,2,=X\n")
        self.assertEqual(r["formula_like_cells_including_header"],1)
        self.assertEqual(r["well_shaped_records"],0)
    def test_formula_markers(self):
        self.assertTrue(all(formula_like(s) for s in [" =X","+1","-1","@X","\tX","\uff1dX"]))
        self.assertFalse(formula_like("abc"))
    def test_blank(self):
        r=parse(b"a,b\n , \n")
        self.assertEqual(r["record_findings"]["blank_records"],1)
    def test_empty(self):
        self.assertEqual(parse(b"a,b\n")["status"],"NO_DATA")
        with self.assertRaises(ValueError):parse(b"")
    def test_malformed(self):
        with self.assertRaises(ValueError):parse(b'a,b\n1,"unclosed')
    def test_invalid_utf8(self):
        with self.assertRaises(UnicodeError):parse(b"a\n\xff")
    def test_bounds(self):
        with self.assertRaises(ValueError):parse(("a,"*MAX_COLUMNS+"a\n").encode())
        with self.assertRaises(ValueError):parse(b"a\n"+b"x"*(MAX_FIELD+1))
    def test_privacy_and_languages(self):
        r=parse(b"privateheader\nsecretvalue\n")
        for lang in ("en","ar"):
            page=render(r,lang)
            self.assertNotIn("secretvalue",page)
            self.assertNotIn("privateheader",page)
            self.assertIn('lang="'+lang+'"',page)
            self.assertIn("Content-Security-Policy",page)
        self.assertNotIn("secretvalue",json.dumps(r))
        self.assertNotIn("privateheader",json.dumps(r))
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as root:
            p=Path(root)/"report"
            save_report(p,b"original")
            with self.assertRaises(FileExistsError):save_report(p,b"changed")
            self.assertEqual(p.read_bytes(),b"original")
    def test_source_unchanged(self):
        with tempfile.TemporaryDirectory() as root:
            p=Path(root)/"source.csv"
            p.write_bytes(b"a,b\n1,2\n")
            original=p.read_bytes()
            audit(p)
            self.assertEqual(p.read_bytes(),original)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version",action="version",version=VERSION)
    subs=p.add_subparsers(dest="command",required=True)
    a=subs.add_parser("audit");a.add_argument("csv_file");a.add_argument("--delimiter",choices=DELIMITERS,default="comma")
    d=subs.add_parser("demo")
    for sub in (a,d):
        sub.add_argument("--json",dest="json_path")
        sub.add_argument("--html",dest="html_path")
        sub.add_argument("--lang",choices=["en","ar"],default="en")
    g=subs.add_parser("gui");g.add_argument("--lang",choices=["en","ar"],default="en")
    subs.add_parser("self-test")
    args=p.parse_args()
    try:
        if args.command=="self-test":
            return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Checks)).wasSuccessful() else 2
        if args.command=="gui":return gui(args.lang)
        report=demo() if args.command=="demo" else audit(args.csv_file,DELIMITERS[args.delimiter])
        data=(json.dumps(report,ensure_ascii=True,indent=2)+"\n").encode("utf-8")
        if args.json_path:save_report(args.json_path,data)
        if args.html_path:save_report(args.html_path,render(report,args.lang).encode("utf-8"))
        print(data.decode("ascii"))
        return 0 if args.command=="demo" or report["status"]=="NO_FINDINGS" else 1
    except (OSError,ValueError,UnicodeError,ImportError) as exc:
        print("Audit stopped: "+str(exc),file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
